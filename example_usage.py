"""
Example usage of the Skill Gap Analyzer with sample data.
"""

from skill_gap_analyzer import SkillGapAnalyzer

# Sample resume text
SAMPLE_RESUME = """
John Smith
Senior Software Engineer
Email: john.smith@email.com
Phone: (555) 123-4567

PROFESSIONAL SUMMARY:
Experienced software engineer with 5+ years in full-stack web development. 
Strong background in Python, JavaScript, and cloud technologies. Passionate 
about building scalable applications and working with cross-functional teams.

TECHNICAL SKILLS:
• Programming Languages: Python, JavaScript, Java, SQL
• Web Technologies: React, Node.js, HTML, CSS, REST APIs
• Databases: MySQL, PostgreSQL, MongoDB
• Cloud Platforms: AWS (EC2, S3, Lambda), Docker
• Tools: Git, Jenkins, Jira, Visual Studio Code

PROFESSIONAL EXPERIENCE:

Senior Software Engineer | TechCorp Inc. | 2020 - Present
• Developed and maintained web applications using React and Node.js
• Implemented RESTful APIs and microservices architecture
• Worked with PostgreSQL databases and optimized query performance
• Used Docker for containerization and AWS for cloud deployment
• Collaborated in Agile development environment with daily standups
• Mentored junior developers and conducted code reviews

Software Engineer | StartupXYZ | 2018 - 2020
• Built responsive web applications using JavaScript and Python
• Integrated third-party APIs and payment processing systems
• Implemented automated testing and CI/CD pipelines with Jenkins
• Worked closely with product managers and designers
• Participated in sprint planning and retrospectives

EDUCATION:
Bachelor of Science in Computer Science
University of Technology, 2018

CERTIFICATIONS:
• AWS Certified Solutions Architect - Associate
• Scrum Master Certified
"""

# Sample job description
SAMPLE_JOB_DESCRIPTION = """
Senior Data Scientist Position
TechStartup AI | San Francisco, CA

ABOUT THE ROLE:
We are seeking a highly skilled Senior Data Scientist to join our growing AI team. 
You will be responsible for developing machine learning models, analyzing large 
datasets, and driving data-driven decisions across the organization.

REQUIRED QUALIFICATIONS:
• Master's or PhD in Computer Science, Statistics, Mathematics, or related field
• 3+ years of experience in data science and machine learning
• Strong programming skills in Python and R
• Experience with machine learning frameworks: TensorFlow, PyTorch, scikit-learn
• Proficiency in SQL and experience with big data technologies (Spark, Hadoop)
• Knowledge of statistics, probability, and statistical modeling
• Experience with data visualization tools (Matplotlib, Seaborn, Plotly)
• Familiarity with cloud platforms (AWS, Azure, Google Cloud)
• Strong analytical and problem-solving skills
• Excellent communication and presentation skills

PREFERRED QUALIFICATIONS:
• Experience with deep learning and neural networks
• Knowledge of natural language processing (NLP) and computer vision
• Experience with MLOps and model deployment
• Familiarity with containerization technologies (Docker, Kubernetes)
• Experience with feature engineering and model evaluation
• Knowledge of A/B testing and experimental design
• Experience with version control (Git) and collaborative development

RESPONSIBILITIES:
• Develop and implement machine learning models and algorithms
• Analyze large, complex datasets to extract meaningful insights
• Collaborate with engineering teams to deploy models in production
• Create data visualizations and reports for stakeholders
• Conduct statistical analysis and hypothesis testing
• Stay current with latest developments in machine learning and AI
• Mentor junior data scientists and contribute to team growth

WHAT WE OFFER:
• Competitive salary and equity package
• Comprehensive health, dental, and vision insurance
• Flexible work arrangements and remote work options
• Professional development opportunities and conference attendance
• State-of-the-art equipment and tools
• Collaborative and innovative work environment
"""

def run_analysis_example():
    """Run a complete analysis example."""
    print("=" * 60)
    print("SKILL GAP ANALYZER - EXAMPLE ANALYSIS")
    print("=" * 60)
    
    # Initialize the analyzer
    print("\n1. Initializing Skill Gap Analyzer...")
    
    # Add some custom skills specific to this analysis
    custom_skills = [
        "MLOps", "A/B Testing", "Hypothesis Testing", 
        "Feature Engineering", "Model Evaluation",
        "Statistical Modeling", "Big Data"
    ]
    
    analyzer = SkillGapAnalyzer(custom_skills=custom_skills)
    
    print("   ✓ Analyzer initialized with custom skills")
    
    # Perform the analysis
    print("\n2. Analyzing skill gaps...")
    print("   • Processing resume text...")
    print("   • Processing job description...")
    print("   • Extracting skills...")
    print("   • Calculating similarities...")
    print("   • Generating recommendations...")
    
    analysis_result = analyzer.analyze(SAMPLE_RESUME, SAMPLE_JOB_DESCRIPTION)
    
    print("   ✓ Analysis complete!")
    
    # Display key results
    print("\n" + "=" * 60)
    print("ANALYSIS RESULTS")
    print("=" * 60)
    
    summary = analysis_result['summary']
    print(f"\nOVERALL MATCH SCORE: {summary['overall_match_percentage']}%")
    print(f"MATCH LEVEL: {summary['match_level']}")
    print(f"DESCRIPTION: {summary['match_description']}")
    
    # Skill analysis details
    skill_analysis = analysis_result['skill_analysis']['skill_gap_analysis']
    print(f"\nSKILL ANALYSIS:")
    print(f"  • Total job skills required: {skill_analysis['total_job_skills']}")
    print(f"  • Skills matched: {skill_analysis['total_matching']}")
    print(f"  • Skills missing: {len(skill_analysis['missing_skills'])}")
    print(f"  • Skill match percentage: {skill_analysis['skill_match_percentage']}%")
    
    # Most critical missing skills
    print(f"\nTOP 10 MISSING SKILLS:")
    for i, skill in enumerate(skill_analysis['missing_skills'][:10], 1):
        print(f"  {i:2d}. {skill}")
    
    # Key strengths (matching skills)
    print(f"\nKEY STRENGTHS (MATCHING SKILLS):")
    for i, skill in enumerate(skill_analysis['matching_skills'][:10], 1):
        print(f"  {i:2d}. {skill}")
    
    # Category coverage
    print(f"\nSKILL COVERAGE BY CATEGORY:")
    for category, coverage in skill_analysis['category_coverage'].items():
        status = "Strong" if coverage >= 70 else "Moderate" if coverage >= 40 else "Weak"
        print(f"  • {category}: {coverage}% ({status})")
    
    # Recommendations
    recommendations = analysis_result['recommendations']
    
    if recommendations['high_priority']:
        print(f"\nHIGH PRIORITY RECOMMENDATIONS:")
        for i, rec in enumerate(recommendations['high_priority'], 1):
            print(f"  {i}. {rec}")
    
    if recommendations['medium_priority']:
        print(f"\nMEDIUM PRIORITY RECOMMENDATIONS:")
        for i, rec in enumerate(recommendations['medium_priority'], 1):
            print(f"  {i}. {rec}")
    
    # Text similarity analysis
    text_similarity = analysis_result['text_similarity']
    print(f"\nTEXT SIMILARITY ANALYSIS:")
    print(f"  • Content similarity: {text_similarity['match_percentage']}%")
    print(f"  • Cosine similarity: {text_similarity['cosine_similarity']:.4f}")
    
    if text_similarity['common_terms']:
        print(f"  • Common terms: {', '.join(text_similarity['common_terms'][:10])}")
    
    # Save detailed analysis
    print(f"\n3. Saving detailed analysis...")
    
    # Save as JSON
    json_report = analyzer.export_analysis(analysis_result, 'json')
    with open('example_analysis.json', 'w') as f:
        f.write(json_report)
    print("   ✓ JSON report saved as 'example_analysis.json'")
    
    # Save as text
    text_report = analyzer.export_analysis(analysis_result, 'text')
    with open('example_analysis.txt', 'w') as f:
        f.write(text_report)
    print("   ✓ Text report saved as 'example_analysis.txt'")
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE")
    print("=" * 60)
    print("\nThis example demonstrates how the Skill Gap Analyzer:")
    print("• Extracts skills from both resume and job description")
    print("• Calculates skill match percentages and text similarity")
    print("• Identifies missing skills and skill gaps by category")
    print("• Provides actionable recommendations for improvement")
    print("• Generates comprehensive reports in multiple formats")
    
    return analysis_result

def demonstrate_features():
    """Demonstrate specific features of the analyzer."""
    print("\n" + "=" * 60)
    print("FEATURE DEMONSTRATION")
    print("=" * 60)
    
    analyzer = SkillGapAnalyzer()
    
    # 1. Text preprocessing demonstration
    print("\n1. Text Preprocessing:")
    sample_messy_text = "I have experience with Python, JavaScript & Node.js!! Also worked with AWS (Amazon Web Services) and Docker containers."
    cleaned = analyzer.text_processor.clean_text(sample_messy_text)
    print(f"   Original: {sample_messy_text}")
    print(f"   Cleaned:  {cleaned}")
    
    # 2. Skill extraction demonstration
    print("\n2. Skill Extraction:")
    skills_result = analyzer.skill_extractor.extract_skills(sample_messy_text)
    print(f"   Found skills: {skills_result['found_skills']}")
    print(f"   Confidence scores: {skills_result['confidence_scores']}")
    
    # 3. Similarity calculation demonstration
    print("\n3. Similarity Calculation:")
    text1 = "Python developer with web development experience"
    text2 = "Looking for Python programmer with web application skills"
    similarity = analyzer.similarity_calculator.calculate_similarity(text1, text2)
    print(f"   Text 1: {text1}")
    print(f"   Text 2: {text2}")
    print(f"   Similarity: {similarity['match_percentage']}%")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    # Run the main analysis example
    analysis_result = run_analysis_example()
    
    # Demonstrate specific features
    demonstrate_features()
    
    print(f"\nExample completed successfully!")
    print(f"Check the generated files:")
    print(f"  • example_analysis.json - Complete analysis in JSON format")
    print(f"  • example_analysis.txt - Human-readable analysis report")