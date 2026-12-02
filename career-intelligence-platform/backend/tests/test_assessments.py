def test_assessment_flow(client):
    # Login as demo student
    login_res = client.post("/api/auth/login", json={
        "email": "student@demo.com",
        "password": "Demo@123456"
    })
    assert login_res.status_code == 200
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 1. List active assessments
    list_res = client.get("/api/assessments", headers=headers)
    assert list_res.status_code == 200
    assessments = list_res.json()
    assert len(assessments) > 0
    ass_id = assessments[0]["id"]

    # 2. Start assessment
    start_res = client.post(f"/api/assessments/{ass_id}/start", headers=headers)
    assert start_res.status_code == 200
    start_data = start_res.json()
    assert "attempt_id" in start_data
    attempt_id = start_data["attempt_id"]
    questions = start_data["questions"]
    assert len(questions) > 0

    # 3. Submit answers
    answers = []
    for q in questions:
        # Pick the first option
        opt_id = q["options"][0]["id"] if q["options"] else 1
        answers.append({"question_id": q["id"], "selected_options": [opt_id]})

    submit_res = client.post(f"/api/assessments/{attempt_id}/submit", json={
        "time_spent_seconds": 120,
        "answers": answers
    }, headers=headers)
    assert submit_res.status_code == 200
    result = submit_res.json()
    assert "percentage" in result
    assert "status" in result
    assert result["status"] == "completed"


def test_assessment_proctoring_admin_only(client):
    # 1. Student starts an assessment and uploads proctoring video+mic
    s_login = client.post("/api/auth/login", json={
        "email": "student@demo.com",
        "password": "Demo@123456"
    }).json()
    s_hdr = {"Authorization": f"Bearer {s_login['access_token']}"}

    assessments = client.get("/api/assessments", headers=s_hdr).json()
    start_data = client.post(f"/api/assessments/{assessments[0]['id']}/start", headers=s_hdr).json()
    attempt_id = start_data["attempt_id"]

    fake_webm = b"\x1a\x45\xdf\xa3proctored-cam-mic-test-bytes"
    up_res = client.post(
        f"/api/assessments/{attempt_id}/proctoring",
        data={
            "camera_active": "true",
            "mic_active": "true",
            "duration_seconds": "45",
            "tab_switch_count": "1",
            "events_json": '[{"type":"PROCTORING_STARTED"}]'
        },
        files={"recording": ("session.webm", fake_webm, "video/webm")},
        headers=s_hdr
    )
    assert up_res.status_code == 200
    assert up_res.json()["status"] == "recorded"

    # 2. Student must NOT be allowed to view proctoring recordings (403)
    s_list = client.get("/api/admin/proctoring", headers=s_hdr)
    assert s_list.status_code == 403

    # 3. Counselor must NOT be allowed to view proctoring recordings (403)
    c_login = client.post("/api/auth/login", json={
        "email": "counselor@demo.com",
        "password": "Demo@123456"
    }).json()
    c_hdr = {"Authorization": f"Bearer {c_login['access_token']}"}
    c_list = client.get("/api/admin/proctoring", headers=c_hdr)
    assert c_list.status_code == 403

    # 4. Administrator CAN list and stream the proctoring recording (200)
    a_login = client.post("/api/auth/login", json={
        "email": "admin@demo.com",
        "password": "Demo@123456"
    }).json()
    a_hdr = {"Authorization": f"Bearer {a_login['access_token']}"}
    a_list = client.get("/api/admin/proctoring", headers=a_hdr)
    assert a_list.status_code == 200
    records = a_list.json()
    matching = [r for r in records if r["attempt_id"] == attempt_id]
    assert len(matching) == 1
    rec = matching[0]
    assert rec["camera_active"] is True
    assert rec["mic_active"] is True
    assert rec["has_recording"] is True

    # Student blocked from media endpoint too
    s_media = client.get(f"/api/admin/proctoring/{rec['id']}/media", headers=s_hdr)
    assert s_media.status_code == 403

    # Admin streams media bytes cleanly
    a_media = client.get(f"/api/admin/proctoring/{rec['id']}/media", headers=a_hdr)
    assert a_media.status_code == 200
    assert a_media.content == fake_webm
