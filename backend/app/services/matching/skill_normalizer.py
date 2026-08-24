import re


SKILL_ALIASES: dict[str, str] = {
    # Python
    "python": "Python",
    "python3": "Python",
    "python 3": "Python",

    # Java
    "java": "Java",
    "java 8": "Java",
    "java 11": "Java",
    "java 17": "Java",

    # JavaScript
    "javascript": "JavaScript",
    "java script": "JavaScript",
    "js": "JavaScript",
    "ecmascript": "JavaScript",

    # TypeScript
    "typescript": "TypeScript",
    "type script": "TypeScript",
    "ts": "TypeScript",

    # SQL
    "sql": "SQL",
    "structured query language": "SQL",

    # PostgreSQL
    "postgresql": "PostgreSQL",
    "postgres": "PostgreSQL",
    "postgre sql": "PostgreSQL",
    "postgre": "PostgreSQL",

    # MySQL
    "mysql": "MySQL",
    "my sql": "MySQL",

    # Microsoft SQL Server
    "sql server": "SQL Server",
    "mssql": "SQL Server",
    "microsoft sql server": "SQL Server",

    # AWS
    "aws": "AWS",
    "amazon web services": "AWS",
    "amazon aws": "AWS",

    # Azure
    "azure": "Azure",
    "microsoft azure": "Azure",

    # GCP
    "gcp": "GCP",
    "google cloud": "GCP",
    "google cloud platform": "GCP",

    # Spark
    "spark": "Spark",
    "apache spark": "Spark",
    "pyspark": "Spark",

    # Hadoop
    "hadoop": "Hadoop",
    "apache hadoop": "Hadoop",

    # Airflow
    "airflow": "Airflow",
    "apache airflow": "Airflow",

    # Kafka
    "kafka": "Kafka",
    "apache kafka": "Kafka",

    # Docker
    "docker": "Docker",
    "docker containers": "Docker",

    # Kubernetes
    "kubernetes": "Kubernetes",
    "k8s": "Kubernetes",

    # Terraform
    "terraform": "Terraform",
    "hashicorp terraform": "Terraform",

    # React
    "react": "React",
    "reactjs": "React",
    "react.js": "React",

    # Node.js
    "node": "Node.js",
    "nodejs": "Node.js",
    "node.js": "Node.js",

    # FastAPI
    "fastapi": "FastAPI",
    "fast api": "FastAPI",

    # Django
    "django": "Django",

    # Flask
    "flask": "Flask",

    # Spring Boot
    "spring boot": "Spring Boot",
    "springboot": "Spring Boot",

    # Git
    "git": "Git",

    # GitHub
    "github": "GitHub",
    "git hub": "GitHub",

    # Jenkins
    "jenkins": "Jenkins",

    # MongoDB
    "mongodb": "MongoDB",
    "mongo db": "MongoDB",
    "mongo": "MongoDB",

    # Redis
    "redis": "Redis",

    # Snowflake
    "snowflake": "Snowflake",

    # Databricks
    "databricks": "Databricks",

    # Hive
    "hive": "Hive",
    "apache hive": "Hive",

    # TensorFlow
    "tensorflow": "TensorFlow",
    "tensor flow": "TensorFlow",

    # PyTorch
    "pytorch": "PyTorch",
    "py torch": "PyTorch",

    # Machine Learning
    "machine learning": "Machine Learning",
    "ml": "Machine Learning",
    
    
        # Natural Language Processing
    "natural language processing": "Natural Language Processing",
    "nlp": "Natural Language Processing",

    # Artificial Intelligence
    "artificial intelligence": "Artificial Intelligence",
    "ai": "Artificial Intelligence",

    # REST
    "rest": "REST",
    "rest api": "REST",
    "restful api": "REST",
    "restful services": "REST",

    # GraphQL
    "graphql": "GraphQL",
    "graph ql": "GraphQL",

    # HTML
    "html": "HTML",
    "html5": "HTML",

    # CSS
    "css": "CSS",
    "css3": "CSS",
}


def clean_skill_name(
    skill: str,
) -> str:
    """
    Clean a skill before normalization.
    """

    skill = skill.strip()

    skill = re.sub(
        r"\s+",
        " ",
        skill,
    )

    return skill


def normalize_skill(
    skill: str,
) -> str:
    """
    Convert a skill alias into a canonical skill name.

    Examples:

    Postgres -> PostgreSQL
    Amazon Web Services -> AWS
    JS -> JavaScript
    PySpark -> Spark
    """

    if not skill:
        return ""

    cleaned_skill = clean_skill_name(
        skill
    )

    lookup_key = cleaned_skill.lower()

    canonical_skill = SKILL_ALIASES.get(
        lookup_key
    )

    if canonical_skill:
        return canonical_skill

    return cleaned_skill


def normalize_skills(
    skills: list[str],
) -> list[str]:
    """
    Normalize a list of skills and remove duplicates.
    """

    normalized_skills: list[str] = []

    seen: set[str] = set()

    for skill in skills:
        normalized_skill = normalize_skill(
            skill
        )

        if not normalized_skill:
            continue

        comparison_key = normalized_skill.lower()

        if comparison_key in seen:
            continue

        seen.add(
            comparison_key
        )

        normalized_skills.append(
            normalized_skill
        )

    return normalized_skills