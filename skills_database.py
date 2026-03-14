"""
Skills database containing predefined skills categorized by domain.
"""

# Technical Skills
PROGRAMMING_LANGUAGES = [
    'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust',
    'swift', 'kotlin', 'scala', 'r', 'matlab', 'sql', 'html', 'css', 'typescript',
    'shell scripting', 'bash', 'powershell'
]

WEB_TECHNOLOGIES = [
    'react', 'angular', 'vue.js', 'node.js', 'express.js', 'django', 'flask',
    'spring boot', 'laravel', 'asp.net', 'jquery', 'bootstrap', 'sass', 'less',
    'webpack', 'grunt', 'gulp', 'rest api', 'graphql', 'websockets'
]

DATABASES = [
    'mysql', 'postgresql', 'mongodb', 'redis', 'cassandra', 'oracle',
    'sql server', 'sqlite', 'elasticsearch', 'dynamodb', 'firebase',
    'neo4j', 'couchdb'
]

CLOUD_PLATFORMS = [
    'aws', 'azure', 'google cloud', 'docker', 'kubernetes', 'terraform',
    'ansible', 'jenkins', 'gitlab ci', 'github actions', 'circleci',
    'heroku', 'digitalocean', 'cloudflare'
]

DATA_SCIENCE = [
    'machine learning', 'deep learning', 'neural networks', 'tensorflow',
    'pytorch', 'scikit-learn', 'pandas', 'numpy', 'matplotlib', 'seaborn',
    'plotly', 'jupyter', 'data visualization', 'statistics', 'data mining',
    'nlp', 'computer vision', 'reinforcement learning', 'feature engineering',
    'model selection', 'cross-validation'
]

TOOLS_FRAMEWORKS = [
    'git', 'github', 'gitlab', 'bitbucket', 'jira', 'confluence', 'slack',
    'trello', 'figma', 'adobe photoshop', 'adobe illustrator', 'sketch',
    'postman', 'swagger', 'eclipse', 'intellij', 'visual studio', 'vscode',
    'vim', 'emacs'
]

# Soft Skills
SOFT_SKILLS = [
    'leadership', 'communication', 'teamwork', 'problem solving',
    'analytical thinking', 'creativity', 'adaptability', 'time management',
    'project management', 'critical thinking', 'collaboration',
    'presentation skills', 'negotiation', 'mentoring', 'coaching',
    'decision making', 'strategic planning', 'conflict resolution'
]

# Business Skills
BUSINESS_SKILLS = [
    'agile', 'scrum', 'kanban', 'lean', 'six sigma', 'project management',
    'product management', 'business analysis', 'requirements gathering',
    'stakeholder management', 'risk management', 'quality assurance',
    'testing', 'user experience', 'user interface design', 'wireframing',
    'prototyping', 'market research', 'competitive analysis'
]

# Certifications
CERTIFICATIONS = [
    'pmp', 'cissp', 'cism', 'aws certified', 'azure certified',
    'google cloud certified', 'scrum master', 'product owner',
    'itil', 'prince2', 'comptia security+', 'comptia network+',
    'cisco ccna', 'cisco ccnp', 'microsoft certified', 'oracle certified'
]

# Combine all skills into a master list
ALL_SKILLS = (
    PROGRAMMING_LANGUAGES + 
    WEB_TECHNOLOGIES + 
    DATABASES + 
    CLOUD_PLATFORMS + 
    DATA_SCIENCE + 
    TOOLS_FRAMEWORKS + 
    SOFT_SKILLS + 
    BUSINESS_SKILLS + 
    CERTIFICATIONS
)

# Create a dictionary for skill categories
SKILL_CATEGORIES = {
    'Programming Languages': PROGRAMMING_LANGUAGES,
    'Web Technologies': WEB_TECHNOLOGIES,
    'Databases': DATABASES,
    'Cloud Platforms': CLOUD_PLATFORMS,
    'Data Science': DATA_SCIENCE,
    'Tools & Frameworks': TOOLS_FRAMEWORKS,
    'Soft Skills': SOFT_SKILLS,
    'Business Skills': BUSINESS_SKILLS,
    'Certifications': CERTIFICATIONS
}

def get_all_skills():
    """Return all predefined skills."""
    return ALL_SKILLS

def get_skills_by_category(category):
    """Return skills for a specific category."""
    return SKILL_CATEGORIES.get(category, [])

def get_skill_categories():
    """Return all available skill categories."""
    return list(SKILL_CATEGORIES.keys())