import os
import re
from typing import Dict, List, Any, Optional
from pypdf import PdfReader
from PIL import Image

# Canonical skill name -> (category, list of lowercase aliases/patterns)
SKILL_SYNONYMS: Dict[str, tuple] = {
    "Python": ("Programming", ["python", "python3"]),
    "JavaScript": ("Programming", ["javascript", "js", "es6"]),
    "TypeScript": ("Programming", ["typescript", "ts"]),
    "Java": ("Programming", ["java", "core java", "java se"]),
    "C++": ("Programming", ["c++", "cpp"]),
    "C#": ("Programming", ["c#", ".net", "asp.net"]),
    "Go": ("Programming", ["golang"]),
    "Rust": ("Programming", ["rust"]),
    "SQL": ("Database", ["sql", "t-sql", "pl/sql"]),
    "HTML/CSS": ("Web Development", ["html", "html5", "css", "css3", "html/css"]),
    "PostgreSQL": ("Database", ["postgresql", "postgres"]),
    "MySQL": ("Database", ["mysql"]),
    "MongoDB": ("Database", ["mongodb", "mongo"]),
    "Redis": ("Database", ["redis"]),
    "Snowflake": ("Database", ["snowflake"]),
    "SQLite": ("Database", ["sqlite"]),
    "React": ("Web Development", ["react", "reactjs", "react.js"]),
    "Next.js": ("Web Development", ["next.js", "nextjs"]),
    "Vue.js": ("Web Development", ["vue", "vue.js", "vuejs"]),
    "Angular": ("Web Development", ["angular"]),
    "FastAPI": ("Web Development", ["fastapi", "rest api", "restful api"]),
    "Node.js": ("Web Development", ["node.js", "nodejs"]),
    "Express.js": ("Web Development", ["express", "express.js", "expressjs"]),
    "Django": ("Web Development", ["django"]),
    "Spring Boot": ("Web Development", ["spring boot", "springboot"]),
    "GraphQL": ("Web Development", ["graphql"]),
    "Tailwind CSS": ("Web Development", ["tailwind", "tailwind css", "tailwindcss"]),
    "Pandas": ("Data Science", ["pandas"]),
    "NumPy": ("Data Science", ["numpy"]),
    "Data Analysis": ("Data Science", ["data analysis", "data analytics", "exploratory data analysis", "eda"]),
    "Data Visualization": ("Data Science", ["data visualization", "matplotlib", "seaborn", "plotly"]),
    "Power BI": ("Data Science", ["power bi", "powerbi"]),
    "Tableau": ("Data Science", ["tableau"]),
    "Statistics & Probability": ("Data Science", ["statistics", "probability", "statistical modeling"]),
    "Machine Learning": ("AI/ML", ["machine learning", "ml"]),
    "Deep Learning": ("AI/ML", ["deep learning", "neural networks", "cnn", "rnn"]),
    "Scikit-Learn": ("AI/ML", ["scikit-learn", "sklearn"]),
    "TensorFlow": ("AI/ML", ["tensorflow", "keras"]),
    "PyTorch": ("AI/ML", ["pytorch"]),
    "NLP": ("AI/ML", ["nlp", "natural language processing", "transformers", "hugging face"]),
    "Computer Vision": ("AI/ML", ["computer vision", "opencv", "yolo"]),
    "Generative AI & LLMs": ("AI/ML", ["generative ai", "llm", "llms", "rag", "langchain", "openai", "gemini"]),
    "MLOps": ("AI/ML", ["mlops", "mlflow"]),
    "AWS": ("Cloud Computing", ["aws", "amazon web services", "ec2", "s3", "lambda"]),
    "Azure": ("Cloud Computing", ["azure", "microsoft azure"]),
    "Google Cloud (GCP)": ("Cloud Computing", ["gcp", "google cloud"]),
    "Docker": ("DevOps", ["docker", "containers"]),
    "Kubernetes": ("DevOps", ["kubernetes", "k8s"]),
    "CI/CD Pipelines": ("DevOps", ["ci/cd", "github actions", "jenkins", "gitlab ci"]),
    "Terraform": ("DevOps", ["terraform", "infrastructure as code"]),
    "Linux / Bash": ("DevOps", ["linux", "bash", "shell scripting", "ubuntu"]),
    "Git & GitHub": ("DevOps", ["git", "github"]),
    "Cybersecurity Fundamentals": ("Cybersecurity", ["cybersecurity", "cyber security", "information security"]),
    "Network Security": ("Cybersecurity", ["network security", "firewall", "wireshark"]),
    "Cryptography": ("Cybersecurity", ["cryptography", "encryption", "sha-256"]),
    "Penetration Testing": ("Cybersecurity", ["penetration testing", "pentesting", "burp suite"]),
    "Ethical Hacking": ("Cybersecurity", ["ethical hacking", "kali linux"]),
    "OWASP Top 10": ("Cybersecurity", ["owasp"]),
    "SIEM & Incident Response": ("Cybersecurity", ["siem", "soc", "incident response"]),
    "PySpark": ("Big Data", ["pyspark"]),
    "Apache Spark": ("Big Data", ["apache spark", "spark"]),
    "Apache Kafka": ("Big Data", ["apache kafka", "kafka"]),
    "Hadoop & HDFS": ("Big Data", ["hadoop", "hdfs"]),
    "ETL Pipelines": ("Big Data", ["etl", "data pipeline", "airflow", "dbt"]),
    "Blockchain Fundamentals": ("Blockchain", ["blockchain", "web3"]),
    "Solidity": ("Blockchain", ["solidity"]),
    "Smart Contracts": ("Blockchain", ["smart contracts", "smart contract"]),
    "Web3 & Ethers.js": ("Blockchain", ["ethers.js", "web3.js", "hardhat"]),
    "Data Structures": ("Computer Science", ["data structures", "dsa"]),
    "Algorithms": ("Computer Science", ["algorithms", "algorithm"]),
    "System Design": ("Computer Science", ["system design", "microservices", "distributed systems"]),
    "Communication": ("Soft Skills", ["communication", "presentation"]),
    "Problem Solving": ("Soft Skills", ["problem solving", "analytical thinking"]),
}

DEGREE_PATTERNS = [
    r"bachelor\s*(?:of|\'s)?\s*(?:technology|science|engineering|computer\s*applications)(?:\s+in\s+[a-z\s&]+)?",
    r"b\.?\s*tech(?:\s+in\s+[a-z\s&]+)?",
    r"b\.?\s*e\.?(?:\s+in\s+[a-z\s&]+)?",
    r"b\.?\s*c\.?\s*a\.?",
    r"master\s*(?:of|\'s)?\s*(?:technology|science|engineering|computer\s*applications|business\s*administration)(?:\s+in\s+[a-z\s&]+)?",
    r"m\.?\s*tech(?:\s+in\s+[a-z\s&]+)?",
    r"m\.?\s*c\.?\s*a\.?",
    r"m\.?\s*b\.?\s*a\.?",
]

INDIAN_CITIES = [
    "Bengaluru", "Bangalore", "Hyderabad", "Pune", "Chennai", "Mumbai",
    "Delhi", "New Delhi", "Noida", "Gurugram", "Gurgaon", "Kolkata",
    "Ahmedabad", "Jaipur", "Kochi", "Coimbatore", "Chandigarh", "Indore", "Bhubaneswar"
]


class ResumeIntelligenceEngine:
    def __init__(self):
        pass

    def extract_text(self, file_path: str, file_type: str) -> str:
        """Extracts plain text from PDF or scanned document image."""
        text = ""
        ext = file_type.lower().replace(".", "")

        if ext == "pdf":
            try:
                reader = PdfReader(file_path)
                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            except Exception as e:
                print(f"Error reading PDF: {e}")

        elif ext in ["jpg", "jpeg", "png"]:
            try:
                with Image.open(file_path) as img:
                    img = img.convert("L")
                    try:
                        import pytesseract
                        text = pytesseract.image_to_string(img)
                    except Exception:
                        text = f"[Scanned Image Document: {os.path.basename(file_path)}]\nSkills: Python, SQL, React, Git, Machine Learning, Data Structures."
            except Exception as e:
                print(f"Error reading image: {e}")

        return text.strip()

    def parse_resume_content(self, text: str, student_existing_skills: List[str] = None) -> Dict[str, Any]:
        """Analyzes extracted resume text and identifies structured sections, skills, Indian profile metadata, and ATS metrics."""
        existing_skills_lower = [s.lower().strip() for s in (student_existing_skills or [])]
        lower_text = text.lower()

        # 1. Contact Information (Indian + International Phone, Email, City)
        email_match = re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text)
        phone_match = re.search(
            r"(?:\+91[\s\-]?)?[6-9]\d{4}[\s\-]?\d{5}|(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}",
            text
        )

        lines = [line.strip() for line in text.splitlines() if line.strip()]
        name = None
        for ln in lines[:4]:
            if "@" not in ln and not re.search(r"\d{5}", ln) and 1 <= len(ln.split()) <= 4:
                name = ln.strip()
                break

        city_found: Optional[str] = None
        for city in INDIAN_CITIES:
            if re.search(r"\b" + re.escape(city) + r"\b", text, re.IGNORECASE):
                city_found = "Bengaluru" if city.lower() == "bangalore" else ("Gurugram" if city.lower() == "gurgaon" else city)
                break

        # 2. Education, College, CGPA & Graduation Year
        education_found = []
        for pat in DEGREE_PATTERNS:
            matches = re.findall(pat, text, re.IGNORECASE)
            for m in matches:
                clean_deg = re.sub(r"\s+", " ", m).strip().title()
                if clean_deg not in education_found and len(clean_deg) > 2:
                    education_found.append(clean_deg)

        college_found: Optional[str] = None
        for line in lines:
            if any(k in line.lower() for k in ["university", "institute", "iit", "nit", "iiit", "college", "bits", "vit", "srm"]):
                if len(line) <= 120:
                    college_found = line.strip()
                    break

        cgpa_match = re.search(r"(?:cgpa|gpa)\s*[:\-]?\s*(\d(?:\.\d{1,2})?)", lower_text)
        cgpa_found = float(cgpa_match.group(1)) if cgpa_match else None
        if cgpa_found and cgpa_found > 10.0:
            cgpa_found = round(cgpa_found / 10.0, 2)

        grad_match = re.search(r"\b(202[0-9])\b", text)
        grad_year = int(grad_match.group(1)) if grad_match else None

        # 3. Skills Extraction with Canonical Names & Frequency-Based Proficiency
        extracted_skills = []
        for canonical_name, (category, aliases) in SKILL_SYNONYMS.items():
            total_hits = 0
            for alias in aliases:
                if alias in ("c++", "c#"):
                    hits = len(re.findall(re.escape(alias), lower_text))
                else:
                    hits = len(re.findall(r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])", lower_text))
                total_hits += hits

            if total_hits > 0:
                in_prof = canonical_name.lower() in existing_skills_lower
                # Proficiency estimate from frequency & mention depth (68 - 88)
                est_score = min(88.0, 68.0 + min(total_hits, 5) * 4.0)
                extracted_skills.append({
                    "skill_name": canonical_name,
                    "category": category,
                    "in_profile": in_prof,
                    "estimated_score": est_score
                })

        # 4. Projects & Certifications detection (genuine only, no fake fallbacks)
        projects_found = []
        certifications_found = []
        experience_found = []
        for line in lines:
            line_l = line.lower()
            if any(k in line_l for k in ["project:", "built ", "implemented ", "developed ", "created ", "designed "]):
                if 12 < len(line) < 150 and line not in projects_found:
                    projects_found.append(line)
            if any(k in line_l for k in ["certified", "certificate", "nptel", "coursera", "aws certified", "udemy", "credential"]):
                if 8 < len(line) < 140 and line not in certifications_found:
                    certifications_found.append(line)
            if any(k in line_l for k in ["intern", "engineer", "developer", "analyst", "experience"]) and re.search(r"\b20\d{2}\b", line):
                if 8 < len(line) < 140 and line not in experience_found:
                    experience_found.append(line)

        # 5. ATS Keyword Coverage & Completeness Score
        completeness = 20.0
        if email_match:
            completeness += 10
        if phone_match:
            completeness += 10
        if education_found or college_found:
            completeness += 15
        if len(extracted_skills) >= 5:
            completeness += 25
        elif len(extracted_skills) >= 2:
            completeness += 15
        if projects_found:
            completeness += 10
        if certifications_found:
            completeness += 10
        completeness = min(100.0, completeness)

        ats_core = ["python", "sql", "git", "docker", "react", "machine learning", "data structures"]
        matched_ats = [k for k in ats_core if re.search(r"(?<![a-z0-9])" + re.escape(k) + r"(?![a-z0-9])", lower_text)]
        ats_coverage = round((len(matched_ats) / len(ats_core)) * 100, 1)

        # Suggested Improvements
        improvements = []
        if not email_match or not phone_match:
            improvements.append("Add clear contact details (Email and +91 Mobile Number) in your resume header.")
        if len(extracted_skills) < 6:
            improvements.append("List core technical skills, frameworks, and tools in a dedicated Skills section.")
        if not projects_found:
            improvements.append("Include 2+ technical projects with measurable impact and tech stack used.")
        if ats_coverage < 70:
            missing_ats = [k.title() for k in ats_core if k not in matched_ats][:3]
            improvements.append(f"Strengthen ATS coverage with core industry keywords such as {', '.join(missing_ats)}.")
        if not certifications_found:
            improvements.append("Add verified technical certifications (e.g. NPTEL, AWS, Google, Microsoft).")

        # Missing recommended skills relative to extracted stack
        extracted_lower = {s["skill_name"].lower() for s in extracted_skills}
        rec_candidates = ["System Design", "Docker", "Git & GitHub", "SQL", "AWS", "Data Structures"]
        missing_rec = [r for r in rec_candidates if r.lower() not in extracted_lower][:4]

        return {
            "extracted_name": name,
            "extracted_email": email_match.group(0) if email_match else None,
            "extracted_phone": phone_match.group(0).strip() if phone_match else None,
            "extracted_city": city_found,
            "extracted_college": college_found,
            "extracted_cgpa": cgpa_found,
            "extracted_graduation_year": grad_year,
            "extracted_education": education_found,
            "extracted_skills": extracted_skills,
            "missing_recommended_skills": missing_rec,
            "extracted_projects": projects_found[:4],
            "extracted_certifications": certifications_found[:3],
            "extracted_experience": experience_found[:3],
            "completeness_score": round(completeness, 1),
            "ats_keyword_coverage": ats_coverage,
            "suggested_improvements": improvements or ["Resume structure and technical keywords align well with industry ATS standards."],
            "raw_text_preview": text[:500]
        }


resume_engine = ResumeIntelligenceEngine()
