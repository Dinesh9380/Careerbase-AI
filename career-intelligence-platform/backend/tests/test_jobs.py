import io
import uuid
from reportlab.pdfgen import canvas


def _make_resume_pdf_bytes(lines) -> bytes:
    buf = io.BytesIO()
    c = canvas.Canvas(buf)
    y = 760
    for line in lines:
        c.drawString(50, y, line)
        y -= 18
    c.save()
    return buf.getvalue()


def test_skill_matched_jobs_and_indian_rupees(client):
    # 1. Public jobs preview
    pub_res = client.get("/api/jobs/public")
    assert pub_res.status_code == 200
    pub_jobs = pub_res.json()
    assert len(pub_jobs) > 0
    for j in pub_jobs:
        assert "₹" in j["salary_inr"]
        assert "$" not in j["salary_inr"]
        assert j["apply_url"].startswith("https://")

    # 2. All careers use Indian Rupees (no $)
    careers_res = client.get("/api/careers")
    assert careers_res.status_code == 200
    careers = careers_res.json()
    assert len(careers) >= 20
    for c in careers:
        assert "₹" in c["average_salary"]
        assert "$" not in c["average_salary"]

    # 3. Login as student & fetch skill-matched jobs + preferences
    login_res = client.post("/api/auth/login", json={
        "email": "student@demo.com",
        "password": "Demo@123456"
    })
    assert login_res.status_code == 200
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    jobs_res = client.get("/api/jobs/recommended", headers=headers)
    assert jobs_res.status_code == 200
    payload = jobs_res.json()
    assert payload["total"] > 0
    assert len(payload["preferences"]["recommended_roles"]) > 0
    assert "₹" in payload["preferences"]["target_ctc_inr"]

    top_job = payload["jobs"][0]
    assert "match_score" in top_job
    assert top_job["apply_url"].startswith("https://")
    assert "₹" in top_job["salary_inr"]

    # 4. Sync job preferences directly from skills
    sync_res = client.post("/api/jobs/preferences/sync", headers=headers)
    assert sync_res.status_code == 200
    assert "preferences" in sync_res.json()

    # 5. Career-specific official apply links
    c_jobs = client.get(f"/api/jobs/for-career/{careers[0]['id']}")
    assert c_jobs.status_code == 200
    assert len(c_jobs.json()["official_portals"]) > 0


def test_new_user_empty_until_resume_upload_generates_profile_and_jobs(client):
    unique_email = f"fresh_{uuid.uuid4().hex[:8]}@india.edu"
    reg = client.post("/api/auth/register", json={
        "email": unique_email,
        "password": "Password@123",
        "full_name": "Rohan Kulkarni",
        "role": "student"
    })
    assert reg.status_code == 200
    token = reg.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 1. Before resume upload: dashboard & jobs must be completely empty (0 / [])
    dash_before = client.get("/api/students/me/dashboard", headers=headers).json()
    assert dash_before["has_data"] is False
    assert dash_before["desired_career"] is None
    assert dash_before["metrics"]["overall_skill_score"] == 0.0
    assert dash_before["metrics"]["assessment_score"] == 0.0
    assert dash_before["metrics"]["career_readiness"] == 0.0
    assert dash_before["radar_skills"] == []
    assert dash_before["top_recommendations"] == []
    assert dash_before["critical_gaps"] == []

    jobs_before = client.get("/api/jobs/recommended", headers=headers).json()
    assert jobs_before["has_data"] is False
    assert jobs_before["total"] == 0
    assert jobs_before["jobs"] == []
    assert jobs_before["preferences"]["recommended_roles"] == []

    # 2. Upload a real Full-Stack React/Node/TypeScript/PostgreSQL resume PDF
    pdf_bytes = _make_resume_pdf_bytes([
        "Rohan Kulkarni",
        f"Email: {unique_email} | Phone: +91 98450 12345 | Bengaluru",
        "Education: B.Tech in Computer Science, NIT Surathkal, CGPA: 8.9, 2025",
        "Skills: React, TypeScript, JavaScript, Node.js, PostgreSQL, SQL, System Design, Git",
        "Project: Built a high-throughput payments dashboard using React, TypeScript and PostgreSQL.",
        "Certification: AWS Certified Developer Associate"
    ])

    upload_res = client.post(
        "/api/resume/upload",
        files={"file": ("rohan_resume.pdf", pdf_bytes, "application/pdf")},
        headers=headers
    )
    assert upload_res.status_code == 200
    up_data = upload_res.json()
    assert up_data["auto_synced_skills_count"] >= 5
    assert up_data["generated_target_role"] is not None

    # 3. After resume upload: dashboard, skills, recommendations & jobs should populate automatically!
    dash_after = client.get("/api/students/me/dashboard", headers=headers).json()
    assert dash_after["has_data"] is True
    assert dash_after["has_resume"] is True
    assert dash_after["metrics"]["overall_skill_score"] > 0
    assert len(dash_after["radar_skills"]) >= 5
    assert len(dash_after["top_recommendations"]) > 0

    prof_after = client.get("/api/students/me", headers=headers).json()
    assert prof_after["location"] == "Bengaluru"
    assert "+91" in (prof_after["phone"] or "")
    assert prof_after["academic"] is not None

    jobs_after = client.get("/api/jobs/recommended", headers=headers).json()
    assert jobs_after["has_data"] is True
    assert jobs_after["total"] > 0
    top_3_categories = [j["career_category"] for j in jobs_after["jobs"][:3]]
    assert "Full Stack Developer" in top_3_categories
    assert "₹" in jobs_after["jobs"][0]["salary_inr"]
    assert jobs_after["jobs"][0]["apply_url"].startswith("https://")
