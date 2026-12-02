import numpy as np
from typing import Tuple, List

try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except (ImportError, OSError):
    pd = None
    PANDAS_AVAILABLE = False

CAREER_ROLES = [
    "Full Stack Developer",
    "Software Developer",
    "Data Scientist",
    "Machine Learning Engineer",
    "AI Engineer",
    "Data Analyst",
    "Data Engineer",
    "Big Data Engineer",
    "Cloud Engineer",
    "DevOps Engineer",
    "Cybersecurity Analyst",
    "Security Engineer",
    "Blockchain Developer",
    "Computer Vision Engineer",
    "NLP Engineer",
    "Database Administrator",
    "Business Analyst",
    "QA Automation Engineer",
    "Research Scientist",
    "Systems Architect"
]

SKILL_COLUMNS = [
    "python", "javascript", "java", "cpp", "sql", "nosql",
    "data_structures", "algorithms", "machine_learning", "deep_learning",
    "nlp", "computer_vision", "data_engineering", "spark_bigdata",
    "cloud_aws", "devops_docker", "cybersecurity", "blockchain_solidity",
    "react_frontend", "fastapi_backend", "system_design", "math_statistics",
    "problem_solving", "communication"
]

FEATURE_COLUMNS = SKILL_COLUMNS + ["cgpa", "project_count", "certification_count"]

# Primary skills emphasized per career
CAREER_PROFILES = {
    "Full Stack Developer": {"react_frontend": 85, "javascript": 85, "fastapi_backend": 80, "sql": 75, "system_design": 70},
    "Software Developer": {"data_structures": 85, "algorithms": 85, "java": 80, "cpp": 75, "system_design": 70},
    "Data Scientist": {"python": 90, "math_statistics": 88, "machine_learning": 85, "sql": 80, "deep_learning": 70},
    "Machine Learning Engineer": {"python": 90, "machine_learning": 90, "deep_learning": 85, "algorithms": 80, "cloud_aws": 70},
    "AI Engineer": {"deep_learning": 90, "python": 90, "nlp": 85, "computer_vision": 85, "machine_learning": 88},
    "Data Analyst": {"sql": 88, "math_statistics": 82, "python": 75, "communication": 85, "nosql": 65},
    "Data Engineer": {"data_engineering": 90, "sql": 88, "spark_bigdata": 85, "python": 80, "cloud_aws": 75},
    "Big Data Engineer": {"spark_bigdata": 92, "data_engineering": 88, "java": 80, "cloud_aws": 80, "sql": 80},
    "Cloud Engineer": {"cloud_aws": 92, "devops_docker": 85, "system_design": 80, "cybersecurity": 70, "python": 70},
    "DevOps Engineer": {"devops_docker": 92, "cloud_aws": 85, "system_design": 80, "fastapi_backend": 70, "cybersecurity": 70},
    "Cybersecurity Analyst": {"cybersecurity": 92, "algorithms": 75, "system_design": 80, "communication": 75, "python": 70},
    "Security Engineer": {"cybersecurity": 94, "system_design": 85, "cpp": 80, "cloud_aws": 78, "algorithms": 80},
    "Blockchain Developer": {"blockchain_solidity": 94, "data_structures": 85, "algorithms": 80, "cybersecurity": 75, "javascript": 70},
    "Computer Vision Engineer": {"computer_vision": 92, "deep_learning": 88, "python": 85, "cpp": 75, "math_statistics": 80},
    "NLP Engineer": {"nlp": 92, "deep_learning": 88, "python": 88, "machine_learning": 82, "math_statistics": 80},
    "Database Administrator": {"sql": 94, "nosql": 88, "system_design": 80, "cloud_aws": 70, "cybersecurity": 70},
    "Business Analyst": {"communication": 90, "sql": 80, "math_statistics": 75, "problem_solving": 88, "python": 60},
    "QA Automation Engineer": {"python": 80, "javascript": 80, "algorithms": 75, "devops_docker": 70, "communication": 75},
    "Research Scientist": {"math_statistics": 92, "algorithms": 90, "machine_learning": 88, "deep_learning": 85, "python": 85},
    "Systems Architect": {"system_design": 95, "cloud_aws": 85, "devops_docker": 85, "data_structures": 85, "cybersecurity": 80}
}


def generate_synthetic_student_arrays(
    n_samples: int = 5000, random_state: int = 42
) -> Tuple[np.ndarray, np.ndarray, List[str]]:
    """Generates realistic synthetic student feature matrix X and career labels y using NumPy."""
    rng = np.random.default_rng(random_state)
    n_skills = len(SKILL_COLUMNS)
    skill_idx = {name: i for i, name in enumerate(SKILL_COLUMNS)}

    X_rows = []
    y_rows = []

    samples_per_role = n_samples // len(CAREER_ROLES)
    remainder = n_samples % len(CAREER_ROLES)

    for i, role in enumerate(CAREER_ROLES):
        count = samples_per_role + (1 if i < remainder else 0)
        profile_core = CAREER_PROFILES.get(role, {})

        # Base distribution for all skills
        skills_mat = np.round(np.clip(rng.normal(loc=45.0, scale=18.0, size=(count, n_skills)), 10.0, 100.0), 1)

        # Boost career-specific core skills
        for core_skill, target_val in profile_core.items():
            c_idx = skill_idx[core_skill]
            boosted = np.round(np.clip(rng.normal(loc=target_val, scale=8.0, size=count), 40.0, 100.0), 1)
            skills_mat[:, c_idx] = np.maximum(skills_mat[:, c_idx], boosted)

        cgpa_col = np.round(np.clip(rng.normal(loc=8.0, scale=0.9, size=(count, 1)), 5.5, 9.9), 2)
        proj_col = np.clip(rng.poisson(lam=2.5, size=(count, 1)), 0, 8).astype(np.float64)
        cert_col = np.clip(rng.poisson(lam=1.8, size=(count, 1)), 0, 6).astype(np.float64)

        block = np.hstack([skills_mat, cgpa_col, proj_col, cert_col])
        X_rows.append(block)
        y_rows.extend([role] * count)

    X = np.vstack(X_rows)
    y = np.array(y_rows)

    # Shuffle deterministically
    perm = rng.permutation(len(y))
    return X[perm], y[perm], FEATURE_COLUMNS


def generate_synthetic_student_dataset(n_samples: int = 5000, random_state: int = 42):
    """Generates synthetic student profiles as a DataFrame (or dict/arrays when pandas is unavailable)."""
    X, y, cols = generate_synthetic_student_arrays(n_samples=n_samples, random_state=random_state)
    if PANDAS_AVAILABLE and pd is not None:
        df = pd.DataFrame(X, columns=cols)
        df["target_career"] = y
        return df
    return {"X": X, "y": y, "feature_names": cols}


if __name__ == "__main__":
    X, y, cols = generate_synthetic_student_arrays(5000)
    print(f"Generated {len(y)} records across {len(set(y))} career roles with {len(cols)} features.")
