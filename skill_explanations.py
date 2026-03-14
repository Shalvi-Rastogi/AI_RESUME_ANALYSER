"""
Skill explanations database - explains why specific skills are important for different roles.
"""

# General skill explanations (used if no role-specific explanation exists)
GENERAL_SKILL_EXPLANATIONS = {
    # Programming Languages
    'python': 'Core programming language used for development, automation, and scripting',
    'javascript': 'Essential for front-end web development and interactive user interfaces',
    'java': 'Widely used for enterprise applications and Android development',
    'typescript': 'Adds type safety to JavaScript for scalable application development',
    'r': 'Statistical programming language for data analysis and visualization',
    'c++': 'High-performance language for system programming and resource-intensive applications',
    'c#': 'Primary language for .NET framework and Windows application development',
    'go': 'Efficient language for building scalable microservices and cloud applications',
    'sql': 'Essential for database querying and data manipulation',
    'html': 'Foundation for creating web page structure',
    'css': 'Styling language for designing web interfaces',
    
    # Web Technologies
    'react': 'Popular JavaScript library for building modern, dynamic user interfaces',
    'angular': 'Comprehensive framework for building enterprise-scale web applications',
    'vue.js': 'Progressive framework for building interactive web interfaces',
    'node.js': 'JavaScript runtime for building scalable server-side applications',
    'express.js': 'Minimal web framework for building APIs and web servers',
    'django': 'High-level Python framework for rapid web development',
    'flask': 'Lightweight Python framework for building web applications and APIs',
    'rest api': 'Standard for creating web services and enabling system integration',
    'graphql': 'Query language for flexible and efficient API data fetching',
    
    # Databases
    'mysql': 'Popular relational database for web applications',
    'postgresql': 'Advanced relational database with powerful features',
    'mongodb': 'NoSQL database for handling flexible, document-based data',
    'redis': 'In-memory data store for caching and real-time applications',
    'elasticsearch': 'Search and analytics engine for full-text search capabilities',
    
    # Cloud & DevOps
    'aws': 'Leading cloud platform for hosting, scaling, and managing applications',
    'azure': 'Microsoft cloud platform for enterprise solutions and integrations',
    'google cloud': 'Google cloud platform for scalable computing and data services',
    'docker': 'Containerization tool for consistent deployment across environments',
    'kubernetes': 'Container orchestration for managing deployed applications at scale',
    'jenkins': 'Automation server for continuous integration and deployment',
    'terraform': 'Infrastructure as code tool for cloud resource management',
    'git': 'Version control system for tracking code changes and collaboration',
    
    # Data Science & ML
    'machine learning': 'Creating systems that learn from data to make predictions',
    'deep learning': 'Advanced ML using neural networks for complex pattern recognition',
    'tensorflow': 'ML framework for building and training neural networks',
    'pytorch': 'Flexible deep learning framework popular in research and production',
    'scikit-learn': 'Library providing simple ML algorithms for data analysis',
    'pandas': 'Data manipulation library for analyzing structured data',
    'numpy': 'Fundamental library for numerical computing and array operations',
    'statistics': 'Mathematical foundation for data analysis and inference',
    'data visualization': 'Creating visual representations of data for insights',
    'feature engineering': 'Creating meaningful input variables to improve model performance',
    'nlp': 'Processing and analyzing human language data',
    'computer vision': 'Enabling machines to interpret and analyze visual information',
}

# Role-specific skill explanations
ROLE_SKILL_EXPLANATIONS = {
    'data scientist': {
        'python': 'Primary language for data analysis, ML model development, and data processing pipelines',
        'r': 'Statistical analysis, data visualization, and advanced statistical modeling',
        'machine learning': 'Core responsibility - building predictive models from data',
        'deep learning': 'Advanced technique for complex patterns in image, text, and time-series data',
        'tensorflow': 'Industry-standard framework for developing and deploying ML models',
        'pytorch': 'Flexible framework for research and production ML models',
        'statistics': 'Foundation for hypothesis testing, A/B testing, and model validation',
        'data visualization': 'Communicating insights to stakeholders through charts and dashboards',
        'feature engineering': 'Critical skill for improving model accuracy and performance',
        'sql': 'Extracting and manipulating data from databases for analysis',
        'pandas': 'Essential for data cleaning, transformation, and exploratory analysis',
        'numpy': 'Numerical operations and array manipulations in data pipelines',
        'aws': 'Deploying models and processing large datasets in the cloud',
        'azure': 'Cloud platform for ML services and data processing',
        'google cloud': 'BigQuery for data analysis and Vertex AI for ML deployment',
        'mlops': 'Production deployment, monitoring, and maintenance of ML models',
        'docker': 'Containerizing ML models for consistent deployment',
        'kubernetes': 'Scaling ML applications and managing model serving',
    },
    
    'full stack developer': {
        'javascript': 'Core language for both front-end interactions and back-end with Node.js',
        'typescript': 'Type-safe development for large-scale applications',
        'react': 'Building modern, responsive user interfaces',
        'node.js': 'Server-side JavaScript for building scalable APIs',
        'python': 'Back-end development, scripting, and data processing',
        'sql': 'Database design and data management',
        'mongodb': 'Flexible data storage for modern web applications',
        'rest api': 'Creating communication layer between front-end and back-end',
        'git': 'Version control for tracking changes and team collaboration',
        'docker': 'Containerizing full application stack for deployment',
        'aws': 'Hosting applications and managing cloud infrastructure',
        'html': 'Creating semantic web page structure',
        'css': 'Styling and responsive design for user interfaces',
    },
    
    'machine learning engineer': {
        'python': 'Primary language for ML pipelines, model training, and deployment',
        'tensorflow': 'Building and deploying production ML models',
        'pytorch': 'Developing and training neural networks',
        'machine learning': 'Core skill - implementing ML algorithms in production',
        'deep learning': 'Neural networks for computer vision, NLP, and complex tasks',
        'docker': 'Containerizing ML models for scalable deployment',
        'kubernetes': 'Orchestrating ML services and managing model serving',
        'mlops': 'End-to-end ML lifecycle management and automation',
        'aws': 'Using SageMaker and other services for ML workflows',
        'sql': 'Data extraction and feature engineering from databases',
        'git': 'Version control for code and model versioning',
    },
    
    'devops engineer': {
        'docker': 'Core skill - containerizing applications for consistent deployment',
        'kubernetes': 'Essential for orchestrating containers at scale',
        'aws': 'Managing cloud infrastructure and services',
        'azure': 'Cloud infrastructure management and automation',
        'terraform': 'Infrastructure as code for reproducible environments',
        'jenkins': 'Automating CI/CD pipelines',
        'git': 'Version control for infrastructure code and scripts',
        'python': 'Scripting and automation tasks',
        'bash': 'Shell scripting for system automation',
        'linux': 'Operating system administration and troubleshooting',
    },
    
    'frontend developer': {
        'javascript': 'Core language for interactive web interfaces',
        'typescript': 'Type-safe code for maintainable large applications',
        'react': 'Building component-based user interfaces',
        'html': 'Semantic markup for accessible web pages',
        'css': 'Styling, animations, and responsive design',
        'vue.js': 'Alternative framework for building UIs',
        'angular': 'Enterprise-scale front-end applications',
        'webpack': 'Bundling and optimizing front-end assets',
        'git': 'Version control and collaboration',
    },
    
    'backend developer': {
        'python': 'Building server-side applications and APIs',
        'java': 'Enterprise application development',
        'node.js': 'JavaScript-based server applications',
        'sql': 'Database design and optimization',
        'postgresql': 'Robust relational database management',
        'mongodb': 'NoSQL database for flexible data structures',
        'rest api': 'Designing APIs for client-server communication',
        'docker': 'Containerizing back-end services',
        'redis': 'Caching for performance optimization',
        'aws': 'Cloud hosting and serverless architectures',
    },
}

def get_skill_explanation(skill: str, role: str = None) -> str:
    """
    Get explanation for why a skill is important.
    
    Args:
        skill: The skill name
        role: Optional role name for role-specific explanation
        
    Returns:
        Explanation string
    """
    skill_lower = skill.lower()
    
    # Try to get role-specific explanation first
    if role:
        role_lower = role.lower()
        for role_key, explanations in ROLE_SKILL_EXPLANATIONS.items():
            if role_key in role_lower:
                if skill_lower in explanations:
                    return explanations[skill_lower]
    
    # Fall back to general explanation
    if skill_lower in GENERAL_SKILL_EXPLANATIONS:
        return GENERAL_SKILL_EXPLANATIONS[skill_lower]
    
    # Default explanation
    return f"Important technical skill for {role if role else 'this position'}"

def get_missing_skills_with_explanations(missing_skills: list, role: str = None) -> list:
    """
    Get missing skills with their explanations.
    
    Args:
        missing_skills: List of missing skill names
        role: Optional role name
        
    Returns:
        List of dictionaries with skill and explanation
    """
    result = []
    for skill in missing_skills:
        result.append({
            'skill': skill,
            'explanation': get_skill_explanation(skill, role)
        })
    return result
