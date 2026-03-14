"""
Role-based technical skills database.
Contains predefined technical requirements for various job roles (excluding soft skills).
"""

ROLE_REQUIREMENTS = {
    'senior data scientist': {
        'description': 'Senior Data Scientist - AI/ML Expert',
        'core_skills': [
            'machine learning', 'python', 'statistics', 'data science',
            'tensorflow', 'pytorch', 'sql'
        ],
        'important_skills': [
            'deep learning', 'neural networks', 'pandas', 'numpy',
            'data visualization', 'feature engineering', 'r'
        ],
        'optional_skills': [
            'mlops', 'kubernetes', 'docker', 'aws', 'azure', 'google cloud',
            'big data', 'model deployment', 'scikit-learn', 'jupyter'
        ],
        'experience': '3+ years in machine learning and data science',
        'education': 'PhD in Computer Science, Statistics, or related field (preferred)'
    },
    
    'full stack developer': {
        'description': 'Full Stack Developer - Web Applications',
        'core_skills': [
            'javascript', 'react', 'node.js', 'html', 'css', 'sql', 'git'
        ],
        'important_skills': [
            'python', 'typescript', 'rest api', 'postgresql', 'mongodb'
        ],
        'optional_skills': [
            'express.js', 'docker', 'aws', 'azure', 'redis',
            'webpack', 'graphql', 'jest', 'testing'
        ],
        'experience': '3+ years in full stack development',
        'education': 'Bachelor\'s degree in Computer Science or related field'
    },
    
    'devops engineer': {
        'description': 'DevOps Engineer - Infrastructure & Automation',
        'core_skills': [
            'docker', 'kubernetes', 'linux', 'git', 'cicd'
        ],
        'important_skills': [
            'jenkins', 'terraform', 'aws', 'bash', 'python', 'monitoring'
        ],
        'optional_skills': [
            'ansible', 'azure', 'google cloud', 'gitlab ci', 'github actions',
            'prometheus', 'grafana', 'elasticsearch', 'infrastructure as code'
        ],
        'experience': '3+ years in DevOps or infrastructure',
        'education': 'Bachelor\'s degree in Computer Science or related field'
    },
    
    'data engineer': {
        'description': 'Data Engineer - Big Data & ETL',
        'core_skills': [
            'python', 'sql', 'etl', 'data pipelines'
        ],
        'important_skills': [
            'spark', 'kafka', 'airflow', 'aws', 'postgresql'
        ],
        'optional_skills': [
            'hadoop', 'azure', 'google cloud', 'mongodb',
            'redis', 'elasticsearch', 'data warehousing', 'big data', 'docker', 'kubernetes'
        ],
        'experience': '3+ years in data engineering',
        'education': 'Bachelor\'s degree in Computer Science, Engineering, or related field'
    },
    
    'frontend developer': {
        'description': 'Frontend Developer - UI/UX Implementation',
        'core_skills': [
            'javascript', 'react', 'html', 'css', 'git'
        ],
        'important_skills': [
            'typescript', 'responsive design', 'rest api', 'webpack'
        ],
        'optional_skills': [
            'angular', 'vue.js', 'sass', 'redux', 'graphql',
            'jest', 'testing', 'figma', 'bootstrap', 'material ui', 'next.js'
        ],
        'experience': '2+ years in frontend development',
        'education': 'Bachelor\'s degree in Computer Science or related field'
    },
    
    'backend developer': {
        'description': 'Backend Developer - Server-side Development',
        'core_skills': [
            'python', 'sql', 'rest api', 'git'
        ],
        'important_skills': [
            'postgresql', 'mongodb', 'redis', 'docker', 'microservices'
        ],
        'optional_skills': [
            'java', 'node.js', 'django', 'flask', 'spring boot',
            'graphql', 'kubernetes', 'aws', 'azure',
            'testing', 'jenkins', 'rabbitmq', 'kafka'
        ],
        'experience': '3+ years in backend development',
        'education': 'Bachelor\'s degree in Computer Science or related field'
    },
    
    'machine learning engineer': {
        'description': 'Machine Learning Engineer - Model Development & Deployment',
        'core_skills': [
            'machine learning', 'python', 'tensorflow', 'pytorch', 'git'
        ],
        'important_skills': [
            'deep learning', 'mlops', 'docker', 'kubernetes', 'model deployment'
        ],
        'optional_skills': [
            'scikit-learn', 'neural networks', 'nlp', 'computer vision',
            'aws', 'azure', 'google cloud', 'sql', 'mongodb', 'feature engineering'
        ],
        'experience': '3+ years in machine learning',
        'education': 'Master\'s or PhD in Computer Science, AI, or related field (preferred)'
    },
    
    'cloud architect': {
        'description': 'Cloud Architect - Cloud Infrastructure Design',
        'core_skills': [
            'aws', 'azure', 'kubernetes', 'terraform', 'microservices'
        ],
        'important_skills': [
            'docker', 'serverless', 'monitoring', 'security', 'iam'
        ],
        'optional_skills': [
            'google cloud', 'lambda', 'api gateway', 'cloudformation',
            'vpc', 'cost optimization', 'high availability', 'disaster recovery'
        ],
        'experience': '5+ years in cloud architecture',
        'education': 'Bachelor\'s degree in Computer Science or related field'
    },
    
    'software engineer': {
        'description': 'Software Engineer - General Development',
        'core_skills': [
            'python', 'java', 'git', 'algorithms', 'data structures'
        ],
        'important_skills': [
            'sql', 'rest api', 'testing', 'debugging', 'object oriented programming'
        ],
        'optional_skills': [
            'javascript', 'agile', 'scrum'
        ],
        'experience': '2+ years in software development',
        'education': 'Bachelor\'s degree in Computer Science or related field'
    },
    
    'qa engineer': {
        'description': 'QA Engineer - Quality Assurance & Testing',
        'core_skills': [
            'testing', 'automation testing', 'manual testing', 'git'
        ],
        'important_skills': [
            'selenium', 'api testing', 'python', 'jira', 'test planning'
        ],
        'optional_skills': [
            'pytest', 'jest', 'junit', 'postman', 'javascript',
            'sql', 'performance testing', 'regression testing',
            'continuous integration', 'jenkins'
        ],
        'experience': '2+ years in QA/testing',
        'education': 'Bachelor\'s degree in Computer Science or related field'
    },
    
    'product manager': {
        'description': 'Product Manager - Product Strategy & Development',
        'core_skills': [
            'product management', 'agile', 'scrum', 'roadmap planning'
        ],
        'important_skills': [
            'jira', 'data analysis', 'user research', 'wireframing', 'analytics'
        ],
        'optional_skills': [
            'confluence', 'prototyping', 'figma', 'sql',
            'a/b testing', 'market research'
        ],
        'experience': '3+ years in product management',
        'education': 'Bachelor\'s degree in Business, Computer Science, or related field'
    },
    
    'cybersecurity engineer': {
        'description': 'Cybersecurity Engineer - Security & Compliance',
        'core_skills': [
            'cybersecurity', 'network security', 'penetration testing', 'linux'
        ],
        'important_skills': [
            'vulnerability assessment', 'firewall', 'intrusion detection',
            'python', 'incident response', 'encryption'
        ],
        'optional_skills': [
            'siem', 'windows security', 'ssl/tls',
            'cissp', 'cism', 'security compliance'
        ],
        'experience': '3+ years in cybersecurity',
        'education': 'Bachelor\'s degree in Computer Science, Cybersecurity, or related field'
    }
}

def get_role_requirements(role_name):
    """
    Get technical requirements for a specific role.
    
    Args:
        role_name (str): The job role name (case-insensitive)
        
    Returns:
        dict: Role requirements or None if role not found
    """
    role_key = role_name.lower().strip()
    
    # Try exact match first
    if role_key in ROLE_REQUIREMENTS:
        return ROLE_REQUIREMENTS[role_key]
    
    # Try fuzzy matching for common variations
    # Handle "software engineering" -> "software engineer", etc.
    if role_key.endswith('ing'):
        # Try removing 'ing' and adding 'er'
        base_role = role_key[:-3] + 'er'
        if base_role in ROLE_REQUIREMENTS:
            return ROLE_REQUIREMENTS[base_role]
    
    # Try partial word matching
    role_words = set(role_key.split())
    for db_role_name, db_role_data in ROLE_REQUIREMENTS.items():
        db_role_words = set(db_role_name.split())
        # If search words significantly overlap with database role (80%+)
        if len(role_words & db_role_words) >= max(1, int(len(role_words) * 0.8)):
            return db_role_data
    
    return None

def get_all_roles():
    """
    Get list of all available roles.
    
    Returns:
        list: List of role names
    """
    return [role.title() for role in ROLE_REQUIREMENTS.keys()]

def search_roles(search_term):
    """
    Search for roles matching a search term.
    
    Args:
        search_term (str): Term to search for
        
    Returns:
        list: List of matching role names
    """
    search_term = search_term.lower().strip()
    matching_roles = []
    
    # Split search term into words for flexible matching
    search_words = set(search_term.split())
    
    for role_name in ROLE_REQUIREMENTS.keys():
        role_name_lower = role_name.lower()
        description_lower = ROLE_REQUIREMENTS[role_name]['description'].lower()
        
        # Split role name and description into words
        role_words = set(role_name_lower.split())
        description_words = set(description_lower.split())
        
        # Check if exact search term matches
        if search_term in role_name_lower or search_term in description_lower:
            matching_roles.append(role_name.title())
        # Check if all search words are found in role name or description
        elif search_words.issubset(role_words) or search_words.issubset(description_words):
            matching_roles.append(role_name.title())
        # Check if any significant search words match (at least 80% overlap)
        elif len(search_words & role_words) >= max(1, int(len(search_words) * 0.8)):
            matching_roles.append(role_name.title())
    
    return matching_roles

def generate_job_description(role_name):
    """
    Generate a technical-only job description for a role.
    
    Args:
        role_name (str): The job role name
        
    Returns:
        str: Formatted job description with only technical skills
    """
    role = get_role_requirements(role_name)
    
    if not role:
        return None
    
    job_desc = f"""{role['description']}

TECHNICAL REQUIREMENTS:
- {role['experience']}
- Education: {role['education']}

CORE REQUIRED SKILLS:
"""
    
    # Add core skills
    for skill in role.get('core_skills', []):
        job_desc += f"- {skill}\n"
    
    job_desc += "\nIMPORTANT SKILLS:\n"
    for skill in role.get('important_skills', []):
        job_desc += f"- {skill}\n"
    
    job_desc += "\nOPTIONAL/PREFERRED SKILLS:\n"
    for skill in role.get('optional_skills', []):
        job_desc += f"- {skill}\n"
    
    return job_desc

def get_core_skills(role_name):
    """Get only the core/critical skills for a role."""
    role = get_role_requirements(role_name)
    if not role:
        return []
    return role.get('core_skills', [])

def get_important_skills(role_name):
    """Get important (but not critical) skills for a role."""
    role = get_role_requirements(role_name)
    if not role:
        return []
    return role.get('important_skills', [])
