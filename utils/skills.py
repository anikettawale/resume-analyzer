import re

# Har skill ke saath uske alag-alag naam (aliases)
SKILLS = {
    # Programming languages
    "python": ["python"],
    "java": ["java"],
    "c": ["c programming", "c language"],
    "c++": ["c++", "cpp"],
    "c#": ["c#", "csharp"],
    "javascript": ["javascript", "js", "es6"],
    "typescript": ["typescript"],
    "r": ["r programming", "r language"],
    "kotlin": ["kotlin"],
    "php": ["php"],
    "go": ["golang"],
    "bash": ["bash", "shell scripting"],

    # Databases
    "sql": ["sql", "mysql", "postgresql", "sqlite", "t-sql", "pl/sql", "oracle sql"],
    "mongodb": ["mongodb", "mongo db"],
    "nosql": ["nosql"],
    "dbms": ["dbms", "database management"],
    "redis": ["redis"],
    "firebase": ["firebase"],

    # Data analytics & BI
    "power bi": ["power bi", "powerbi"],
    "tableau": ["tableau"],
    "excel": ["excel", "advanced excel", "vlookup", "pivot table", "pivot tables"],
    "google sheets": ["google sheets"],
    "data analysis": ["data analysis", "data analytics", "exploratory data analysis", "eda"],
    "data cleaning": ["data cleaning", "data cleansing", "data wrangling", "data preprocessing"],
    "data visualization": ["data visualization", "data visualisation", "dashboards", "dashboard"],
    "statistics": ["statistics", "statistical", "hypothesis testing"],
    "etl": ["etl", "data pipeline", "data pipelines"],
    "data warehousing": ["data warehouse", "data warehousing"],
    "looker": ["looker", "looker studio", "data studio"],

    # Python data / ML libraries
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "matplotlib": ["matplotlib"],
    "seaborn": ["seaborn"],
    "plotly": ["plotly"],
    "scikit-learn": ["scikit-learn", "sklearn", "scikit learn"],
    "tensorflow": ["tensorflow"],
    "keras": ["keras"],
    "pytorch": ["pytorch"],
    "opencv": ["opencv"],
    "nltk": ["nltk"],
    "spacy": ["spacy"],

    # AI / ML concepts
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "nlp": ["nlp", "natural language processing"],
    "computer vision": ["computer vision"],
    "generative ai": ["generative ai", "gen ai", "genai", "llm", "llms"],
    "prompt engineering": ["prompt engineering"],
    "feature engineering": ["feature engineering"],
    "model deployment": ["model deployment", "mlops"],

    # Web development
    "html": ["html", "html5"],
    "css": ["css", "css3"],
    "react": ["react", "reactjs", "react.js"],
    "angular": ["angular", "angularjs"],
    "vue": ["vue", "vuejs", "vue.js"],
    "node.js": ["node.js", "nodejs", "node js"],
    "express": ["express.js", "expressjs"],
    "next.js": ["next.js", "nextjs"],
    "tailwind": ["tailwind", "tailwind css"],
    "bootstrap": ["bootstrap"],
    "jquery": ["jquery"],
    "vite": ["vite"],

    # Backend frameworks
    "flask": ["flask"],
    "django": ["django"],
    "fastapi": ["fastapi"],
    "streamlit": ["streamlit"],
    "spring boot": ["spring boot", "springboot"],
    "spring": ["spring framework", "spring mvc"],
    "hibernate": ["hibernate", "jpa"],
    ".net": [".net", "dotnet", "asp.net"],

    # APIs & architecture
    "rest api": ["rest api", "rest apis", "restful", "restful api", "api", "apis"],
    "microservices": ["microservices", "microservice"],
    "graphql": ["graphql"],
    "json": ["json"],
    "postman": ["postman"],
    "jwt": ["jwt", "oauth"],

    # CS fundamentals
    "dsa": ["dsa", "data structures", "algorithms"],
    "oop": ["oop", "oops", "object oriented", "object-oriented"],
    "operating systems": ["operating system", "operating systems"],
    "networking": ["networking", "computer networks", "computer networking", "tcp/ip"],
    "system design": ["system design"],
    "design patterns": ["design patterns"],
    "multithreading": ["multithreading", "concurrency"],

    # Tools, cloud, DevOps
    "git": ["git", "github", "gitlab", "version control"],
    "docker": ["docker", "containerization"],
    "kubernetes": ["kubernetes", "k8s"],
    "linux": ["linux", "unix"],
    "aws": ["aws", "amazon web services"],
    "azure": ["azure"],
    "gcp": ["gcp", "google cloud"],
    "cloud": ["cloud computing", "cloud"],
    "ci/cd": ["ci/cd", "cicd", "jenkins", "github actions"],
    "maven": ["maven", "gradle"],
    "jira": ["jira"],
    "vs code": ["vs code", "visual studio code"],
    "eclipse": ["eclipse", "intellij"],

    # Testing
    "testing": ["unit testing", "junit", "pytest", "selenium", "manual testing", "test cases"],

    # Big data
    "hadoop": ["hadoop"],
    "spark": ["spark", "pyspark"],
    "kafka": ["kafka"],
    "airflow": ["airflow"],

    # Soft skills
    "communication": ["communication skills", "communication"],
    "teamwork": ["teamwork", "team player", "collaboration"],
    "problem solving": ["problem solving", "problem-solving", "analytical skills", "analytical thinking"],
    "agile": ["agile", "scrum"],
}


def _has_alias(alias, text):
    # Aisa boundary jo c++, c#, .net, node.js jaise naamon ke saath bhi chale
    pattern = r"(?<![a-z0-9+#])" + re.escape(alias) + r"(?![a-z0-9+#])"
    return re.search(pattern, text) is not None


def extract_skills(text):
    text = text.lower()
    found = []
    for skill, aliases in SKILLS.items():
        if any(_has_alias(alias, text) for alias in aliases):
            found.append(skill)
    return sorted(found)