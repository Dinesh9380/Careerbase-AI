from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session
from app.models.models import StudentProfile, AssessmentAttempt, CareerRole

# Real-world Indian tech & analytics job opportunities with verified official career portals
REAL_WORLD_JOBS: List[Dict[str, Any]] = [
    {
        "id": "job-google-swe",
        "title": "Software Engineer, Early Career",
        "company": "Google India",
        "company_short": "G",
        "career_category": "Software Developer",
        "industry": "Information Technology",
        "location": "Bengaluru / Hyderabad",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "0–2 Years",
        "salary_inr": "₹18 – ₹32 LPA",
        "min_lpa": 18,
        "max_lpa": 32,
        "required_skills": [
            {"name": "Data Structures", "min_score": 75},
            {"name": "Algorithms", "min_score": 75},
            {"name": "Python", "min_score": 70},
            {"name": "C++", "min_score": 65},
            {"name": "System Design", "min_score": 65},
        ],
        "portal_name": "Google Careers (Official)",
        "apply_url": "https://www.google.com/about/careers/applications/jobs/results/?q=Software%20Engineer&location=India",
        "highlights": "Core distributed systems, search infrastructure, and cloud developer platforms."
    },
    {
        "id": "job-microsoft-fullstack",
        "title": "Full Stack Software Engineer",
        "company": "Microsoft India",
        "company_short": "M",
        "career_category": "Full Stack Developer",
        "industry": "Software & Web Services",
        "location": "Hyderabad / Bengaluru / Noida",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "0–3 Years",
        "salary_inr": "₹16 – ₹28 LPA",
        "min_lpa": 16,
        "max_lpa": 28,
        "required_skills": [
            {"name": "React", "min_score": 70},
            {"name": "TypeScript", "min_score": 65},
            {"name": "JavaScript", "min_score": 70},
            {"name": "SQL", "min_score": 65},
            {"name": "Azure", "min_score": 60},
        ],
        "portal_name": "Microsoft Careers (Official)",
        "apply_url": "https://jobs.careers.microsoft.com/global/en/search?q=Software%20Engineer&lc=India",
        "highlights": "Build modern enterprise cloud & productivity experiences on Microsoft 365 and Azure."
    },
    {
        "id": "job-razorpay-fullstack",
        "title": "Backend & Full Stack Developer",
        "company": "Razorpay",
        "company_short": "R",
        "career_category": "Full Stack Developer",
        "industry": "FinTech & Web Services",
        "location": "Bengaluru",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "1–3 Years",
        "salary_inr": "₹14 – ₹24 LPA",
        "min_lpa": 14,
        "max_lpa": 24,
        "required_skills": [
            {"name": "Python", "min_score": 70},
            {"name": "React", "min_score": 70},
            {"name": "PostgreSQL", "min_score": 65},
            {"name": "SQL", "min_score": 70},
            {"name": "System Design", "min_score": 65},
        ],
        "portal_name": "Razorpay Careers (Official)",
        "apply_url": "https://razorpay.com/jobs/",
        "highlights": "High-throughput payment gateways, real-time banking APIs, and merchant dashboards."
    },
    {
        "id": "job-atlassian-sre",
        "title": "DevOps & Site Reliability Engineer",
        "company": "Atlassian India",
        "company_short": "A",
        "career_category": "DevOps Engineer",
        "industry": "DevOps & Infrastructure",
        "location": "Bengaluru / Remote (India)",
        "work_mode": "Remote",
        "employment_type": "Full-Time",
        "experience": "1–4 Years",
        "salary_inr": "₹18 – ₹30 LPA",
        "min_lpa": 18,
        "max_lpa": 30,
        "required_skills": [
            {"name": "Docker", "min_score": 75},
            {"name": "Kubernetes", "min_score": 70},
            {"name": "AWS", "min_score": 70},
            {"name": "CI/CD Pipelines", "min_score": 70},
            {"name": "Linux / Bash", "min_score": 70},
        ],
        "portal_name": "Atlassian Careers (Official)",
        "apply_url": "https://www.atlassian.com/company/careers/all-jobs?location=India",
        "highlights": "Multi-region Kubernetes reliability, Terraform automation, and developer productivity."
    },
    {
        "id": "job-swiggy-ds",
        "title": "Data Scientist — Pricing & Personalization",
        "company": "Swiggy",
        "company_short": "S",
        "career_category": "Data Scientist",
        "industry": "Data & Analytics",
        "location": "Bengaluru",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "0–3 Years",
        "salary_inr": "₹14 – ₹24 LPA",
        "min_lpa": 14,
        "max_lpa": 24,
        "required_skills": [
            {"name": "Python", "min_score": 75},
            {"name": "Machine Learning", "min_score": 75},
            {"name": "SQL", "min_score": 70},
            {"name": "Pandas", "min_score": 70},
            {"name": "Statistics & Probability", "min_score": 70},
        ],
        "portal_name": "Swiggy Careers (Official)",
        "apply_url": "https://careers.swiggy.com/",
        "highlights": "Demand forecasting, ETA modeling, and hyperlocal recommendation ML pipelines."
    },
    {
        "id": "job-amazon-de",
        "title": "Data Engineer",
        "company": "Amazon India",
        "company_short": "A",
        "career_category": "Data Engineer",
        "industry": "Data Infrastructure",
        "location": "Hyderabad / Bengaluru / Chennai",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "1–3 Years",
        "salary_inr": "₹15 – ₹26 LPA",
        "min_lpa": 15,
        "max_lpa": 26,
        "required_skills": [
            {"name": "SQL", "min_score": 80},
            {"name": "Python", "min_score": 75},
            {"name": "Apache Spark", "min_score": 70},
            {"name": "ETL Pipelines", "min_score": 70},
            {"name": "AWS", "min_score": 70},
        ],
        "portal_name": "Amazon Jobs (Official)",
        "apply_url": "https://www.amazon.jobs/en/search?base_query=Data%20Engineer&loc_query=India",
        "highlights": "Petabyte-scale AWS Redshift, Glue, and Spark streaming pipelines for retail analytics."
    },
    {
        "id": "job-nvidia-ml",
        "title": "Machine Learning & Deep Learning Engineer",
        "company": "NVIDIA India",
        "company_short": "N",
        "career_category": "Machine Learning Engineer",
        "industry": "Artificial Intelligence",
        "location": "Pune / Bengaluru / Hyderabad",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "0–3 Years",
        "salary_inr": "₹18 – ₹34 LPA",
        "min_lpa": 18,
        "max_lpa": 34,
        "required_skills": [
            {"name": "Python", "min_score": 80},
            {"name": "Machine Learning", "min_score": 80},
            {"name": "Deep Learning", "min_score": 75},
            {"name": "PyTorch", "min_score": 70},
            {"name": "C++", "min_score": 65},
        ],
        "portal_name": "NVIDIA Careers (Official)",
        "apply_url": "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite?q=Machine%20Learning",
        "highlights": "GPU-accelerated inference optimization, TensorRT pipelines, and neural architectures."
    },
    {
        "id": "job-adobe-ai",
        "title": "Generative AI & NLP Engineer",
        "company": "Adobe India",
        "company_short": "A",
        "career_category": "AI Engineer",
        "industry": "Artificial Intelligence",
        "location": "Noida / Bengaluru",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "1–4 Years",
        "salary_inr": "₹18 – ₹32 LPA",
        "min_lpa": 18,
        "max_lpa": 32,
        "required_skills": [
            {"name": "Python", "min_score": 80},
            {"name": "Generative AI & LLMs", "min_score": 75},
            {"name": "NLP", "min_score": 75},
            {"name": "Deep Learning", "min_score": 75},
            {"name": "Machine Learning", "min_score": 75},
        ],
        "portal_name": "Adobe Careers (Official)",
        "apply_url": "https://careers.adobe.com/us/en/search-results?keywords=AI%20India",
        "highlights": "Enterprise RAG workflows, multimodal foundation models, and document intelligence."
    },
    {
        "id": "job-flipkart-bigdata",
        "title": "Big Data Platform Engineer",
        "company": "Flipkart",
        "company_short": "F",
        "career_category": "Big Data Engineer",
        "industry": "Enterprise Big Data",
        "location": "Bengaluru",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "1–4 Years",
        "salary_inr": "₹16 – ₹28 LPA",
        "min_lpa": 16,
        "max_lpa": 28,
        "required_skills": [
            {"name": "PySpark", "min_score": 75},
            {"name": "Apache Spark", "min_score": 75},
            {"name": "Apache Kafka", "min_score": 70},
            {"name": "Java", "min_score": 70},
            {"name": "SQL", "min_score": 75},
        ],
        "portal_name": "Flipkart Careers (Official)",
        "apply_url": "https://www.flipkartcareers.com/#!/joblist",
        "highlights": "Real-time clickstream ingestion and distributed e-commerce telemetry at scale."
    },
    {
        "id": "job-phonepe-cloud",
        "title": "Cloud & Infrastructure Engineer",
        "company": "PhonePe",
        "company_short": "P",
        "career_category": "Cloud Engineer",
        "industry": "Cloud Computing",
        "location": "Bengaluru / Pune",
        "work_mode": "On-site",
        "employment_type": "Full-Time",
        "experience": "1–3 Years",
        "salary_inr": "₹14 – ₹25 LPA",
        "min_lpa": 14,
        "max_lpa": 25,
        "required_skills": [
            {"name": "AWS", "min_score": 75},
            {"name": "Linux / Bash", "min_score": 75},
            {"name": "Docker", "min_score": 70},
            {"name": "Terraform", "min_score": 65},
            {"name": "System Design", "min_score": 70},
        ],
        "portal_name": "PhonePe Careers (Official)",
        "apply_url": "https://www.phonepe.com/careers/",
        "highlights": "High-availability UPI payments cloud architecture with automated disaster recovery."
    },
    {
        "id": "job-zoho-sde",
        "title": "Member Technical Staff (Software Developer)",
        "company": "Zoho Corporation",
        "company_short": "Z",
        "career_category": "Software Developer",
        "industry": "Information Technology",
        "location": "Chennai",
        "work_mode": "On-site",
        "employment_type": "Full-Time",
        "experience": "0–2 Years",
        "salary_inr": "₹8 – ₹15 LPA",
        "min_lpa": 8,
        "max_lpa": 15,
        "required_skills": [
            {"name": "Java", "min_score": 70},
            {"name": "Data Structures", "min_score": 70},
            {"name": "Algorithms", "min_score": 70},
            {"name": "SQL", "min_score": 65},
            {"name": "HTML/CSS", "min_score": 60},
        ],
        "portal_name": "Zoho Careers (Official)",
        "apply_url": "https://www.zoho.com/careers/",
        "highlights": "Product engineering across Zoho's global SaaS suite built cleanly from Chennai."
    },
    {
        "id": "job-postman-api",
        "title": "Full Stack API Platform Engineer",
        "company": "Postman",
        "company_short": "P",
        "career_category": "Full Stack Developer",
        "industry": "Software & Web Services",
        "location": "Bengaluru / Remote (India)",
        "work_mode": "Remote",
        "employment_type": "Full-Time",
        "experience": "1–3 Years",
        "salary_inr": "₹16 – ₹28 LPA",
        "min_lpa": 16,
        "max_lpa": 28,
        "required_skills": [
            {"name": "JavaScript", "min_score": 75},
            {"name": "Node.js", "min_score": 75},
            {"name": "React", "min_score": 70},
            {"name": "FastAPI", "min_score": 65},
            {"name": "System Design", "min_score": 70},
        ],
        "portal_name": "Postman Careers (Official)",
        "apply_url": "https://www.postman.com/company/careers/open-positions/",
        "highlights": "Build developer tooling used by 30M+ engineers worldwide."
    },
    {
        "id": "job-freshworks-da",
        "title": "Product & Business Data Analyst",
        "company": "Freshworks",
        "company_short": "F",
        "career_category": "Data Analyst",
        "industry": "Business Intelligence & Analytics",
        "location": "Chennai / Bengaluru",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "0–2 Years",
        "salary_inr": "₹8 – ₹14 LPA",
        "min_lpa": 8,
        "max_lpa": 14,
        "required_skills": [
            {"name": "SQL", "min_score": 75},
            {"name": "Data Analysis", "min_score": 70},
            {"name": "Power BI", "min_score": 65},
            {"name": "Pandas", "min_score": 65},
            {"name": "Data Visualization", "min_score": 65},
        ],
        "portal_name": "Freshworks Careers (Official)",
        "apply_url": "https://www.freshworks.com/company/careers/",
        "highlights": "SaaS cohort metrics, funnel conversion analytics, and executive BI dashboards."
    },
    {
        "id": "job-tcs-cyber",
        "title": "Cybersecurity & SOC Analyst",
        "company": "Tata Consultancy Services (TCS)",
        "company_short": "T",
        "career_category": "Cybersecurity Analyst",
        "industry": "Cybersecurity",
        "location": "Pune / Mumbai / Hyderabad",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "0–3 Years",
        "salary_inr": "₹7 – ₹14 LPA",
        "min_lpa": 7,
        "max_lpa": 14,
        "required_skills": [
            {"name": "Cybersecurity Fundamentals", "min_score": 70},
            {"name": "Network Security", "min_score": 70},
            {"name": "OWASP Top 10", "min_score": 65},
            {"name": "SIEM & Incident Response", "min_score": 65},
            {"name": "Linux / Bash", "min_score": 60},
        ],
        "portal_name": "TCS iBegin Careers (Official)",
        "apply_url": "https://www.tcs.com/careers/india",
        "highlights": "Enterprise threat monitoring, vulnerability triage, and SOC incident response."
    },
    {
        "id": "job-infosys-sec",
        "title": "Application Security Engineer",
        "company": "Infosys",
        "company_short": "I",
        "career_category": "Security Engineer",
        "industry": "Cybersecurity & Cryptography",
        "location": "Bengaluru / Pune",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "1–4 Years",
        "salary_inr": "₹10 – ₹18 LPA",
        "min_lpa": 10,
        "max_lpa": 18,
        "required_skills": [
            {"name": "Penetration Testing", "min_score": 70},
            {"name": "OWASP Top 10", "min_score": 75},
            {"name": "Cryptography", "min_score": 70},
            {"name": "Python", "min_score": 65},
            {"name": "Network Security", "min_score": 70},
        ],
        "portal_name": "Infosys Careers (Official)",
        "apply_url": "https://www.infosys.com/careers/apply.html",
        "highlights": "DevSecOps pipelines, automated SAST/DAST gates, and cryptographic reviews."
    },
    {
        "id": "job-cred-web3",
        "title": "Blockchain & Smart Contract Developer",
        "company": "CRED / Web3 Systems",
        "company_short": "C",
        "career_category": "Blockchain Developer",
        "industry": "Web3 & Decentralized Technologies",
        "location": "Bengaluru / Remote (India)",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "1–3 Years",
        "salary_inr": "₹14 – ₹26 LPA",
        "min_lpa": 14,
        "max_lpa": 26,
        "required_skills": [
            {"name": "Blockchain Fundamentals", "min_score": 75},
            {"name": "Solidity", "min_score": 75},
            {"name": "Smart Contracts", "min_score": 75},
            {"name": "Web3 & Ethers.js", "min_score": 70},
            {"name": "Cryptography", "min_score": 70},
        ],
        "portal_name": "CRED Careers (Official)",
        "apply_url": "https://careers.cred.club/",
        "highlights": "Verifiable credential anchors, Solidity contract audits, and decentralized identity."
    },
    {
        "id": "job-zerodha-dba",
        "title": "Database & Systems Infrastructure Engineer",
        "company": "Zerodha",
        "company_short": "Z",
        "career_category": "Database Administrator",
        "industry": "Enterprise Database Systems",
        "location": "Bengaluru",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "1–4 Years",
        "salary_inr": "₹12 – ₹22 LPA",
        "min_lpa": 12,
        "max_lpa": 22,
        "required_skills": [
            {"name": "PostgreSQL", "min_score": 80},
            {"name": "SQL", "min_score": 80},
            {"name": "Linux / Bash", "min_score": 75},
            {"name": "Redis", "min_score": 65},
            {"name": "System Design", "min_score": 70},
        ],
        "portal_name": "Zerodha Careers (Official)",
        "apply_url": "https://zerodha.com/careers/",
        "highlights": "Low-latency Postgres clusters powering India's largest retail brokerage."
    },
    {
        "id": "job-ibm-cv",
        "title": "Computer Vision & Document AI Engineer",
        "company": "IBM India",
        "company_short": "I",
        "career_category": "Computer Vision Engineer",
        "industry": "Artificial Intelligence & Robotics",
        "location": "Bengaluru / Gurugram",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "1–3 Years",
        "salary_inr": "₹12 – ₹22 LPA",
        "min_lpa": 12,
        "max_lpa": 22,
        "required_skills": [
            {"name": "Python", "min_score": 75},
            {"name": "Computer Vision", "min_score": 75},
            {"name": "Deep Learning", "min_score": 70},
            {"name": "PyTorch", "min_score": 70},
            {"name": "NumPy", "min_score": 70},
        ],
        "portal_name": "IBM Careers India (Official)",
        "apply_url": "https://www.ibm.com/in-en/careers/search",
        "highlights": "Visual inspection, OCR automation, and multimodal enterprise vision models."
    },
    {
        "id": "job-deloitte-ba",
        "title": "Technology & Business Analyst",
        "company": "Deloitte India",
        "company_short": "D",
        "career_category": "Business Analyst",
        "industry": "Management & Technology Consulting",
        "location": "Hyderabad / Gurugram / Mumbai",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "0–2 Years",
        "salary_inr": "₹8 – ₹14 LPA",
        "min_lpa": 8,
        "max_lpa": 14,
        "required_skills": [
            {"name": "SQL", "min_score": 70},
            {"name": "Data Analysis", "min_score": 70},
            {"name": "Communication", "min_score": 75},
            {"name": "Problem Solving", "min_score": 75},
            {"name": "Power BI", "min_score": 65},
        ],
        "portal_name": "Deloitte India Careers (Official)",
        "apply_url": "https://www2.deloitte.com/in/en/careers/students.html",
        "highlights": "Client analytics transformation, KPI modeling, and product strategy."
    },
    {
        "id": "job-flipkart-qa",
        "title": "QA Automation & SDET Engineer",
        "company": "Flipkart",
        "company_short": "F",
        "career_category": "QA Automation Engineer",
        "industry": "Quality Assurance & Testing",
        "location": "Bengaluru",
        "work_mode": "Hybrid",
        "employment_type": "Full-Time",
        "experience": "0–3 Years",
        "salary_inr": "₹9 – ₹16 LPA",
        "min_lpa": 9,
        "max_lpa": 16,
        "required_skills": [
            {"name": "Python", "min_score": 70},
            {"name": "Java", "min_score": 65},
            {"name": "JavaScript", "min_score": 65},
            {"name": "CI/CD Pipelines", "min_score": 65},
            {"name": "SQL", "min_score": 65},
        ],
        "portal_name": "Flipkart Careers (Official)",
        "apply_url": "https://www.flipkartcareers.com/#!/joblist",
        "highlights": "End-to-end API contract testing, UI automation suites, and CI quality gates."
    },
]


# Official career search link generator for any of the 20 career roles
CAREER_OFFICIAL_PORTALS: Dict[str, List[Dict[str, str]]] = {
    "Full Stack Developer": [
        {"company": "Microsoft India", "portal": "Microsoft Careers", "url": "https://jobs.careers.microsoft.com/global/en/search?q=Full%20Stack&lc=India"},
        {"company": "Razorpay", "portal": "Razorpay Jobs", "url": "https://razorpay.com/jobs/"},
        {"company": "LinkedIn India", "portal": "LinkedIn Jobs", "url": "https://www.linkedin.com/jobs/search/?keywords=Full%20Stack%20Developer&location=India"},
    ],
    "Data Scientist": [
        {"company": "Swiggy", "portal": "Swiggy Careers", "url": "https://careers.swiggy.com/"},
        {"company": "Google India", "portal": "Google Careers", "url": "https://www.google.com/about/careers/applications/jobs/results/?q=Data%20Scientist&location=India"},
        {"company": "Naukri", "portal": "Naukri Official", "url": "https://www.naukri.com/data-scientist-jobs"},
    ],
    "Machine Learning Engineer": [
        {"company": "NVIDIA India", "portal": "NVIDIA Careers", "url": "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite?q=Machine%20Learning"},
        {"company": "Amazon India", "portal": "Amazon Jobs", "url": "https://www.amazon.jobs/en/search?base_query=Machine%20Learning&loc_query=India"},
    ],
    "AI Engineer": [
        {"company": "Adobe India", "portal": "Adobe Careers", "url": "https://careers.adobe.com/us/en/search-results?keywords=AI"},
        {"company": "Google India", "portal": "Google Careers", "url": "https://www.google.com/about/careers/applications/jobs/results/?q=AI%20Engineer&location=India"},
    ],
}


def get_official_apply_links(career_title: str) -> List[Dict[str, str]]:
    """Returns official application portals for any career role."""
    if career_title in CAREER_OFFICIAL_PORTALS:
        return CAREER_OFFICIAL_PORTALS[career_title]
    encoded = career_title.replace(" ", "%20")
    slug = career_title.lower().replace(" ", "-")
    return [
        {
            "company": "LinkedIn India",
            "portal": f"Apply for {career_title} on LinkedIn",
            "url": f"https://www.linkedin.com/jobs/search/?keywords={encoded}&location=India"
        },
        {
            "company": "Naukri India",
            "portal": f"Apply for {career_title} on Naukri",
            "url": f"https://www.naukri.com/{slug}-jobs"
        },
        {
            "company": "Google Careers",
            "portal": "Search on Google Careers",
            "url": f"https://www.google.com/about/careers/applications/jobs/results/?q={encoded}&location=India"
        },
    ]


class JobMatchingService:
    def _collect_student_skills(self, db: Session, profile: StudentProfile) -> Dict[str, float]:
        """Collects student's verified skills from profile + latest assessments."""
        skills_map: Dict[str, float] = {}
        for ss in profile.skills:
            if ss.skill:
                skills_map[ss.skill.name.lower().strip()] = max(
                    skills_map.get(ss.skill.name.lower().strip(), 0.0),
                    float(ss.proficiency_score or 0.0)
                )

        attempts = db.query(AssessmentAttempt).filter(
            AssessmentAttempt.profile_id == profile.id,
            AssessmentAttempt.status == "completed"
        ).all()
        for att in attempts:
            if att.skill_scores:
                for sk_name, sk_val in att.skill_scores.items():
                    k = sk_name.lower().strip()
                    skills_map[k] = max(skills_map.get(k, 0.0), float(sk_val or 0.0))

        return skills_map

    def derive_job_preferences(self, db: Session, profile: StudentProfile) -> Dict[str, Any]:
        """Automatically infers optimal job preferences directly from the student's verified skills."""
        skills_map = self._collect_student_skills(db, profile)
        if not skills_map:
            return {
                "has_data": False,
                "top_skills": [],
                "recommended_roles": [],
                "suggested_industries": [],
                "target_ctc_inr": None,
                "preferred_location": profile.preferred_location or profile.location or None,
                "preferred_work_mode": profile.job_preference or None,
                "desired_job_role": profile.desired_job_role or None,
                "recommended_hubs": ["Bengaluru", "Hyderabad", "Pune", "Remote (India)"]
            }

        scored_jobs = self.get_recommended_jobs(db, profile)["jobs"]

        top_skills = sorted(
            [{"skill_name": k.title(), "score": round(v, 1)} for k, v in skills_map.items()],
            key=lambda x: x["score"],
            reverse=True
        )[:6]

        top_jobs = scored_jobs[:4]
        recommended_roles = []
        seen_roles = set()
        for j in top_jobs:
            cat = j["career_category"]
            if cat not in seen_roles:
                seen_roles.add(cat)
                recommended_roles.append(cat)

        suggested_industries = []
        for j in top_jobs:
            if j["industry"] not in suggested_industries:
                suggested_industries.append(j["industry"])

        if top_jobs:
            avg_min = round(sum(j["min_lpa"] for j in top_jobs) / len(top_jobs))
            avg_max = round(sum(j["max_lpa"] for j in top_jobs) / len(top_jobs))
            target_ctc = f"₹{avg_min} – ₹{avg_max} LPA"
        else:
            target_ctc = None

        return {
            "has_data": True,
            "top_skills": top_skills,
            "recommended_roles": recommended_roles[:3],
            "suggested_industries": suggested_industries[:3],
            "target_ctc_inr": target_ctc,
            "preferred_location": profile.preferred_location or profile.location or "Bengaluru / Hybrid",
            "preferred_work_mode": profile.job_preference or "Hybrid",
            "desired_job_role": profile.desired_job_role or (recommended_roles[0] if recommended_roles else None),
            "recommended_hubs": ["Bengaluru", "Hyderabad", "Pune", "Remote (India)"]
        }

    def get_recommended_jobs(
        self,
        db: Session,
        profile: StudentProfile,
        search: Optional[str] = None,
        location: Optional[str] = None,
        work_mode: Optional[str] = None,
        min_match: float = 0.0
    ) -> Dict[str, Any]:
        """Scores and ranks real-world job opportunities based on the student's verified skills & preferences."""
        skills_map = self._collect_student_skills(db, profile)
        if not skills_map:
            return {
                "has_data": False,
                "total": 0,
                "student_skill_count": 0,
                "jobs": []
            }
        pref_loc = (profile.preferred_location or profile.location or "").lower()
        pref_role = (profile.desired_job_role or "").lower()
        pref_mode = (profile.job_preference or "").lower()
        pref_industry = (profile.preferred_industry or "").lower()

        ranked_jobs = []
        for job in REAL_WORLD_JOBS:
            req_skills = job["required_skills"]
            matched_skills = []
            missing_skills = []
            skill_ratio_sum = 0.0

            for req in req_skills:
                r_name = req["name"]
                r_min = float(req["min_score"])
                stu_score = skills_map.get(r_name.lower(), 0.0)

                # Partial credit when student has related skills or foundational score
                if stu_score >= r_min:
                    matched_skills.append({"name": r_name, "student_score": round(stu_score, 1), "required": int(r_min)})
                    skill_ratio_sum += 1.0
                elif stu_score >= r_min * 0.6:
                    matched_skills.append({"name": r_name, "student_score": round(stu_score, 1), "required": int(r_min)})
                    skill_ratio_sum += (stu_score / r_min)
                else:
                    missing_skills.append({"name": r_name, "student_score": round(stu_score, 1), "required": int(r_min)})
                    skill_ratio_sum += (stu_score / r_min) * 0.5

            base_skill_pct = (skill_ratio_sum / max(len(req_skills), 1)) * 100.0

            # Preference alignment boost (up to +10%)
            pref_reasons = []
            pref_bonus = 0.0
            if pref_role and (pref_role in job["title"].lower() or pref_role in job["career_category"].lower()):
                pref_bonus += 5.0
                pref_reasons.append(f"Matches your target role ({profile.desired_job_role})")
            if pref_loc and any(loc_part.strip() in job["location"].lower() for loc_part in pref_loc.split(",") if loc_part.strip()):
                pref_bonus += 3.0
                pref_reasons.append(f"Matches preferred location ({job['location']})")
            if pref_mode and pref_mode in job["work_mode"].lower():
                pref_bonus += 2.0
                pref_reasons.append(f"Matches {job['work_mode']} preference")
            if pref_industry and pref_industry in job["industry"].lower():
                pref_bonus += 2.0

            final_match = round(min(99.0, max(18.0, base_skill_pct + pref_bonus)), 1)
            fit_label = "Strong Match" if final_match >= 75 else ("Good Match" if final_match >= 55 else "Skill Building")

            # Filtering
            if search:
                q = search.lower().strip()
                searchable = f"{job['title']} {job['company']} {job['career_category']} {job['location']} {' '.join(r['name'] for r in req_skills)}".lower()
                if q not in searchable:
                    continue
            if location and location != "All" and location.lower() not in job["location"].lower():
                continue
            if work_mode and work_mode != "All" and work_mode.lower() != job["work_mode"].lower():
                continue
            if final_match < min_match:
                continue

            ranked_jobs.append({
                **job,
                "match_score": final_match,
                "fit_label": fit_label,
                "matched_skills": matched_skills,
                "missing_skills": missing_skills,
                "preference_reasons": pref_reasons,
            })

        ranked_jobs.sort(key=lambda j: j["match_score"], reverse=True)

        return {
            "has_data": True,
            "total": len(ranked_jobs),
            "student_skill_count": len(skills_map),
            "jobs": ranked_jobs
        }


job_matching_service = JobMatchingService()
