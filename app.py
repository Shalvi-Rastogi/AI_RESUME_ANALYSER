"""
Streamlit web application for the Skill Gap Analyzer.
Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import plotly.express as px
import plotly.graph_objects as go
from skill_gap_analyzer import SkillGapAnalyzer
from role_database import get_all_roles, get_role_requirements, generate_job_description, search_roles
from skill_explanations import get_skill_explanation
import io
import PyPDF2
from docx import Document
import nltk
import os

# Ensure required NLTK resources are available
def download_nltk_resources():
    """Download required NLTK resources with better error handling."""
    resources = ['punkt', 'punkt_tab', 'stopwords', 'wordnet', 'omw-1.4']
    
    for resource in resources:
        try:
            # Check if resource is already available
            nltk.data.find(f'tokenizers/{resource}' if 'punkt' in resource else f'corpora/{resource}')
        except LookupError:
            try:
                # Download if not found
                nltk.download(resource, quiet=True)
            except Exception as e:
                # If download fails, try offline mode
                print(f"Warning: Could not download NLTK resource '{resource}': {e}")
                pass

# Download NLTK resources
download_nltk_resources()

# Page configuration
st.set_page_config(
    page_title="AI Skill Gap Analyzer",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-container {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .skill-tag {
        background-color: #e1f5fe;
        color: #01579b;
        padding: 0.2rem 0.5rem;
        border-radius: 15px;
        margin: 0.1rem;
        display: inline-block;
        font-size: 0.8rem;
    }
    .missing-skill-tag {
        background-color: #ffebee;
        color: #c62828;
        padding: 0.2rem 0.5rem;
        border-radius: 15px;
        margin: 0.1rem;
        display: inline-block;
        font-size: 0.8rem;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def analyze_skills(resume_text, job_description, custom_skills=None):
    """Cached function to analyze skills."""
    analyzer = SkillGapAnalyzer(custom_skills=custom_skills)
    return analyzer.analyze(resume_text, job_description)

def suggest_best_roles(resume_text):
    """Analyze resume against all roles and suggest best matches."""
    try:
        all_roles = get_all_roles()
        role_scores = []
        
        for role in all_roles:
            job_desc = generate_job_description(role)
            if job_desc:
                analysis = analyze_skills(resume_text, job_desc)
                match_score = analysis['summary']['overall_match_percentage']
                role_scores.append((role, match_score))
        
        # Sort by score descending
        role_scores.sort(key=lambda x: x[1], reverse=True)
        return role_scores
    except Exception as e:
        st.error(f"Error suggesting roles: {str(e)}")
        return []

def extract_text_from_pdf(pdf_file):
    """Extract text from a PDF file."""
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading PDF file: {str(e)}")
        return None

def extract_text_from_docx(docx_file):
    """Extract text from a Word document."""
    try:
        doc = Document(docx_file)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading Word document: {str(e)}")
        return None

def process_uploaded_file(uploaded_file):
    """Process uploaded resume file and extract text."""
    if uploaded_file is None:
        return ""
    
    file_type = uploaded_file.type
    
    if file_type == "application/pdf":
        return extract_text_from_pdf(uploaded_file)
    elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        return extract_text_from_docx(uploaded_file)
    elif file_type == "text/plain":
        return str(uploaded_file.read(), "utf-8")
    else:
        st.error(f"Unsupported file type: {file_type}")
        return None

def create_skill_coverage_chart(category_coverage):
    """Create a bar chart showing skill coverage by category."""
    if not category_coverage:
        return None
    
    categories = list(category_coverage.keys())
    scores = list(category_coverage.values())
    
    fig = go.Figure(data=[
        go.Bar(
            x=categories,
            y=scores,
            marker_color=px.colors.qualitative.Set3[:len(categories)],
            text=[f'{score}%' for score in scores],
            textposition='auto'
        )
    ])
    
    fig.update_layout(
        title="Skill Coverage by Category",
        xaxis_title="Skill Category",
        yaxis_title="Coverage Percentage (%)",
        yaxis=dict(range=[0, 100]),
        height=500
    )
    
    return fig

def create_skills_comparison_chart(matching_skills, missing_skills, additional_skills):
    """Create a pie chart comparing different types of skills."""
    labels = ['Matching Skills', 'Missing Skills', 'Additional Skills']
    values = [len(matching_skills), len(missing_skills), len(additional_skills)]
    colors = ['#2ecc71', '#e74c3c', '#f39c12']
    
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        marker_colors=colors,
        textinfo='label+percent+value',
        textfont_size=12
    )])
    
    fig.update_layout(
        title="Skills Distribution Overview",
        height=400
    )
    
    return fig

def create_wordcloud(skills_list, title):
    """Create a word cloud from skills list."""
    if not skills_list:
        return None
    
    text = ' '.join(skills_list)
    wordcloud = WordCloud(
        width=400,
        height=200,
        background_color='white',
        colormap='viridis'
    ).generate(text)
    
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    ax.set_title(title, fontsize=16, pad=20)
    
    return fig

def display_skills_with_tags(skills, tag_type="skill"):
    """Display skills as styled tags."""
    if not skills:
        st.write("None found")
        return
    
    tag_class = "skill-tag" if tag_type == "skill" else "missing-skill-tag"
    
    skills_html = ""
    for skill in skills[:20]:  # Limit to first 20 skills
        skills_html += f'<span class="{tag_class}">{skill}</span> '
    
    if len(skills) > 20:
        skills_html += f'<br><small>... and {len(skills) - 20} more</small>'
    
    st.markdown(skills_html, unsafe_allow_html=True)

def display_missing_skills_with_explanations(missing_skills, job_description="", role_info=None):
    """Display missing skills with explanations for why they're important."""
    if not missing_skills:
        st.success("🎉 Great! You have all the required skills for this role!")
        return
    
    # Try to extract role name from job description
    role_name = ""
    if job_description:
        # Simple extraction - look for common role patterns
        first_lines = job_description.split('\n')[:3]
        for line in first_lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in ['position', 'role', 'engineer', 'developer', 'scientist', 'analyst']):
                role_name = line.strip()
                break
    
    # If we have role info, separate skills by priority
    if role_info:
        core_skills = role_info.get('core_skills', [])
        important_skills = role_info.get('important_skills', [])
        
        # Filter missing skills by priority
        missing_core = [s for s in missing_skills if s.lower() in [c.lower() for c in core_skills]]
        missing_important = [s for s in missing_skills if s.lower() in [i.lower() for i in important_skills]]
        missing_optional = [s for s in missing_skills if s not in missing_core and s not in missing_important]
        
        # Show only core and important skills
        priority_skills = missing_core + missing_important
        
        if missing_core:
            st.error(f"🔴 **{len(missing_core)} Critical Skills Missing** (Must have for this role)")
            for i, skill in enumerate(missing_core, 1):
                explanation = get_skill_explanation(skill, role_name)
                with st.container():
                    st.markdown(f"**{i}. {skill}**")
                    st.markdown(f"   ↳ {explanation}")
                    st.markdown("")
        
        if missing_important:
            st.warning(f"🟡 **{len(missing_important)} Important Skills Missing** (Highly recommended)")
            for i, skill in enumerate(missing_important, 1):
                explanation = get_skill_explanation(skill, role_name)
                with st.container():
                    st.markdown(f"**{i}. {skill}**")
                    st.markdown(f"   ↳ {explanation}")
                    st.markdown("")
        
        if missing_optional:
            with st.expander(f"🔵 {len(missing_optional)} Optional Skills (Nice to have)"):
                for skill in missing_optional:
                    st.markdown(f"• {skill}")
    else:
        # No role info - show all missing skills
        st.markdown(f"**Found {len(missing_skills[:10])} key skills to develop:**")
        st.markdown("---")
        
        for i, skill in enumerate(missing_skills[:10], 1):  # Limit to 10 most important
            explanation = get_skill_explanation(skill, role_name)
            
            with st.container():
                col1, col2 = st.columns([1, 4])
                with col1:
                    st.markdown(f"### {i}. `{skill}`")
                with col2:
                    st.markdown(f"**Why it's needed:** {explanation}")
                st.markdown("")
        
        if len(missing_skills) > 10:
            with st.expander(f"View {len(missing_skills) - 10} more skills"):
                for skill in missing_skills[10:]:
                    st.markdown(f"• {skill}")

def main():
    """Main Streamlit application."""
    # Header
    st.markdown('<h1 class="main-header">🎯 AI Skill Gap Analyzer</h1>', unsafe_allow_html=True)
    st.markdown(
        "**Analyze how well your resume matches a job description using AI-powered skill extraction and similarity analysis.**"
    )
    
    st.markdown("---")
    
    # Sidebar for configuration
    st.sidebar.header("Configuration")
    
    # Custom skills input
    custom_skills_input = st.sidebar.text_area(
        "Custom Skills (one per line, optional)",
        placeholder="e.g.,\nTensorFlow\nDocker\nKubernetes"
    )
    
    custom_skills = None
    if custom_skills_input.strip():
        custom_skills = [skill.strip() for skill in custom_skills_input.split('\n') if skill.strip()]
        st.sidebar.success(f"Added {len(custom_skills)} custom skills")
    
    # Show available roles
    with st.sidebar.expander("📋 Available Roles"):
        roles = get_all_roles()
        for role in sorted(roles):
            st.markdown(f"• {role}")
    
    # Example button
    if st.sidebar.button("Load Example Data"):
        st.session_state.example_resume = """
John Smith
Senior Software Engineer

EXPERIENCE:
Software Engineer at TechCorp (2020-2024)
- Developed web applications using Python, Django, and React
- Worked with PostgreSQL and Redis databases
- Implemented REST APIs and microservices architecture
- Used Docker for containerization and AWS for deployment
- Collaborated with cross-functional teams using Agile methodology

Skills: Python, JavaScript, React, Django, SQL, Git, Docker, AWS, Machine Learning, Data Analysis
        """
        
        st.session_state.example_job = """
Senior Data Scientist Position

We are looking for a Senior Data Scientist to join our AI team.

REQUIREMENTS:
- 3+ years of experience in machine learning and data science
- Strong programming skills in Python and R
- Experience with TensorFlow, PyTorch, or similar ML frameworks
- Knowledge of statistics, data visualization, and feature engineering
- Familiarity with cloud platforms (AWS, Azure, Google Cloud)
- Experience with SQL and big data technologies
- Strong communication and teamwork skills

PREFERRED:
- PhD in Computer Science, Statistics, or related field
- Experience with deep learning and neural networks
- Knowledge of MLOps and model deployment
- Experience with Kubernetes and Docker
        """
    
    # Main layout - Role-based analysis
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📄 Your Resume")
        
        # File upload or text input option
        input_method = st.radio(
            "Choose input method:",
            ["Upload Document", "Paste Text"],
            horizontal=True,
            key="role_input_method"
        )
        
        resume_text = ""
        
        if input_method == "Upload Document":
            uploaded_file = st.file_uploader(
                "Upload your resume document:",
                type=['pdf', 'docx', 'txt'],
                help="Supported formats: PDF, Word (.docx), or plain text (.txt)",
                key="role_file_upload"
            )
            
            if uploaded_file is not None:
                with st.spinner("Processing document..."):
                    extracted_text = process_uploaded_file(uploaded_file)
                    if extracted_text:
                        resume_text = extracted_text
                        st.success(f"Document processed successfully! ({len(resume_text)} characters)")
                        
                        # Show preview of extracted text
                        with st.expander("Preview extracted text"):
                            st.text_area("Extracted text:", value=resume_text[:500] + "..." if len(resume_text) > 500 else resume_text, height=200, disabled=True)
                    else:
                        st.error("Failed to extract text from the document.")
        else:
            resume_text = st.text_area(
                "Paste your resume content here:",
                height=300,
                value=st.session_state.get('example_resume', ''),
                placeholder="Paste your resume text here...",
                key="role_resume_text"
            )
    
    with col2:
        st.subheader("💼 Job Role")
        
        # Add helper to suggest matching roles
        if resume_text and resume_text.strip():
            if st.button("🎯 Find Best Matching Roles for My Resume", key="suggest_roles_btn"):
                with st.spinner("Analyzing your resume against all available roles..."):
                    best_roles = suggest_best_roles(resume_text)
                    if best_roles:
                        st.success("### 💡 Top 5 Recommended Roles:")
                        for i, (role, score) in enumerate(best_roles[:5], 1):
                            emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else "📍"
                            color = "green" if score >= 70 else "orange" if score >= 50 else "red"
                            st.markdown(f"{emoji} **{role.title()}** - :{color}[{score}% match]")
                        st.info("💡 Tip: Select one of these roles from the dropdown below for better results!")
            st.markdown("---")
        
        # Role selection
        role_input_method = st.radio(
            "How would you like to specify the role?",
            ["Select from List", "Enter Role Name"],
            horizontal=True
        )
        
        job_description = ""
        selected_role = None
        
        if role_input_method == "Select from List":
            available_roles = get_all_roles()
            selected_role = st.selectbox(
                "Choose a job role:",
                [""] + sorted(available_roles),
                help="Select a role to see its technical requirements"
            )
            
            if selected_role:
                role_req = get_role_requirements(selected_role)
                if role_req:
                    st.success(f"✅ Loaded: {role_req['description']}")
                    with st.expander("View Technical Requirements"):
                        st.markdown(f"**Experience:** {role_req['experience']}")
                        st.markdown(f"**Education:** {role_req['education']}")
                        
                        st.markdown("**🔴 Core Skills (Critical):**")
                        for skill in role_req.get('core_skills', []):
                            st.markdown(f"• {skill}")
                        
                        st.markdown("**🟡 Important Skills:**")
                        for skill in role_req.get('important_skills', []):
                            st.markdown(f"• {skill}")
                        
                        st.markdown("**🔵 Optional Skills:**")
                        for skill in role_req.get('optional_skills', []):
                            st.markdown(f"• {skill}")
                    
                    # Store role info in session state
                    st.session_state['current_role_info'] = role_req
                    # Generate job description for analysis
                    job_description = generate_job_description(selected_role)
        else:
            role_name_input = st.text_input(
                "Enter job role name:",
                placeholder="e.g., Senior Data Scientist, Full Stack Developer",
                help="Enter the job role you want to analyze"
            )
            
            if role_name_input:
                # Try to find matching roles
                role_req = get_role_requirements(role_name_input)
                
                if role_req:
                    selected_role = role_name_input
                    st.success(f"✅ Found: {role_req['description']}")
                    with st.expander("View Technical Requirements"):
                        st.markdown(f"**Experience:** {role_req['experience']}")
                        st.markdown(f"**Education:** {role_req['education']}")
                        
                        st.markdown("**🔴 Core Skills (Critical):**")
                        for skill in role_req.get('core_skills', []):
                            st.markdown(f"• {skill}")
                        
                        st.markdown("**🟡 Important Skills:**")
                        for skill in role_req.get('important_skills', []):
                            st.markdown(f"• {skill}")
                        
                        st.markdown("**🔵 Optional Skills:**")
                        for skill in role_req.get('optional_skills', []):
                            st.markdown(f"• {skill}")
                    
                    # Store role info in session state
                    st.session_state['current_role_info'] = role_req
                    job_description = generate_job_description(role_name_input)
                    
                    job_description = generate_job_description(role_name_input)
                else:
                    # Search for similar roles
                    matching_roles = search_roles(role_name_input)
                    if matching_roles:
                        st.warning(f"⚠️ Role '{role_name_input}' not found. Did you mean:")
                        for role in matching_roles[:5]:
                            st.markdown(f"• {role}")
                    else:
                        st.error(f"❌ Role '{role_name_input}' not found in database. Please select from available roles or add custom skills.")
    
    # Info message
    st.info("ℹ️ **Role-Based Analysis:** This mode analyzes only technical/hard skills from the selected job role, excluding soft skills like communication, teamwork, etc.")
    
    # Analyze button
    if st.button("🔍 Analyze Technical Skills", type="primary"):
        if not resume_text or not resume_text.strip():
            st.error("Please provide resume content either by uploading a document or pasting text.")
            return
        
        if not job_description.strip():
            st.error("Please provide job description text.")
            return
        
        # Perform analysis
        with st.spinner("Analyzing skill gaps... This may take a few moments."):
            try:
                analysis = analyze_skills(resume_text, job_description, custom_skills)
                
                # Display results
                st.success("Analysis complete!")
                
                # Show which role is being analyzed
                if selected_role:
                    st.markdown(f"### 🎯 Analyzing Against Role: **{selected_role.title()}**")
                    st.markdown("---")
                
                # Overview metrics
                st.markdown("## 📊 Analysis Overview")
                
                summary = analysis['summary']
                skill_analysis = analysis['skill_analysis']['skill_gap_analysis']
                
                # Metrics row
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric(
                        "Overall Match Score",
                        f"{summary['overall_match_percentage']}%",
                        delta=f"{summary['match_level']} Match"
                    )
                
                with col2:
                    st.metric(
                        "Skills Matched",
                        skill_analysis['total_matching'],
                        delta=f"{skill_analysis['skill_match_percentage']}% of required"
                    )
                
                with col3:
                    st.metric(
                        "Skills Missing",
                        len(skill_analysis['missing_skills']),
                        delta="Skills to acquire"
                    )
                
                with col4:
                    st.metric(
                        "Additional Skills",
                        len(skill_analysis['additional_skills']),
                        delta="Bonus strengths"
                    )
                
                # Match description
                if summary['overall_match_percentage'] >= 70:
                    st.success(f"✅ {summary['match_description']}")
                elif summary['overall_match_percentage'] >= 50:
                    st.warning(f"⚠️ {summary['match_description']}")
                else:
                    st.error(f"❌ {summary['match_description']}")
                    
                    # If match is very low, suggest better matches
                    if summary['overall_match_percentage'] < 20:
                        st.warning("""⚠️ **Very Low Match Detected!** 
                        
The match score is very low, which might indicate you've selected a role that doesn't align with your background. 
Would you like to see which roles better match your resume?""")
                        
                        if st.button("🔍 Suggest Better Matching Roles"):
                            with st.spinner("Finding best matching roles..."):
                                best_roles = suggest_best_roles(resume_text)
                                if best_roles:
                                    st.info("### 💡 Suggested Roles Based on Your Resume:")
                                    for i, (role, score) in enumerate(best_roles[:5], 1):
                                        st.markdown(f"{i}. **{role.title()}** - {score}% match")
                
                # Detailed Analysis
                st.markdown("## 🔍 Detailed Analysis")
                
                # Create tabs for different views
                tab1, tab2, tab3, tab4 = st.tabs(["📈 Visualizations", "🎯 Skills Breakdown", "💡 Recommendations", "📑 Full Report"])
                
                with tab1:
                    # Visualizations
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        # Skills comparison pie chart
                        skills_fig = create_skills_comparison_chart(
                            skill_analysis['matching_skills'],
                            skill_analysis['missing_skills'],
                            skill_analysis['additional_skills']
                        )
                        st.plotly_chart(skills_fig, width='stretch')
                    
                    with col2:
                        # Category coverage chart
                        coverage_fig = create_skill_coverage_chart(skill_analysis['category_coverage'])
                        if coverage_fig:
                            st.plotly_chart(coverage_fig, width='stretch')
                        else:
                            st.info("No category coverage data available.")
                    
                    # Missing Skills with Explanations
                    if skill_analysis['missing_skills']:
                        st.markdown("### ❌ Missing Skills - What You Need to Learn")
                        role_info = st.session_state.get('current_role_info', None)
                        display_missing_skills_with_explanations(skill_analysis['missing_skills'], job_description, role_info)
                
                with tab2:
                    # Skills breakdown
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("### ✅ Matching Skills")
                        display_skills_with_tags(skill_analysis['matching_skills'], "skill")
                        
                        st.markdown("### 🎁 Additional Skills")
                        display_skills_with_tags(skill_analysis['additional_skills'], "skill")
                    
                    with col2:
                        st.markdown("### ❌ Missing Skills - Detailed List")
                        role_info = st.session_state.get('current_role_info', None)
                        display_missing_skills_with_explanations(skill_analysis['missing_skills'], job_description, role_info)
                        
                        # Category breakdown
                        if skill_analysis['missing_by_category']:
                            st.markdown("### 📂 Missing Skills by Category")
                            for category, skills in skill_analysis['missing_by_category'].items():
                                with st.expander(f"{category} ({len(skills)} skills)"):
                                    for skill in skills:
                                        st.markdown(f"**{skill}**: {get_skill_explanation(skill, job_description)}")
                
                with tab3:
                    # Recommendations
                    recommendations = analysis['recommendations']
                    
                    if recommendations['high_priority']:
                        st.markdown("### 🚨 High Priority Recommendations")
                        for rec in recommendations['high_priority']:
                            st.error(f"• {rec}")
                    
                    if recommendations['medium_priority']:
                        st.markdown("### ⚠️ Medium Priority Recommendations")
                        for rec in recommendations['medium_priority']:
                            st.warning(f"• {rec}")
                    
                    if recommendations['general']:
                        st.markdown("### 💡 General Recommendations")
                        for rec in recommendations['general']:
                            st.info(f"• {rec}")
                
                with tab4:
                    # Full report
                    st.markdown("### 📑 Complete Analysis Report")
                    
                    # Export options
                    col1, col2 = st.columns([3, 1])
                    with col2:
                        report_format = st.selectbox("Format", ["JSON", "Text"])
                    
                    analyzer = SkillGapAnalyzer()
                    
                    if report_format == "JSON":
                        report_text = analyzer.export_analysis(analysis, 'json')
                        st.code(report_text, language='json')
                    else:
                        report_text = analyzer.export_analysis(analysis, 'text')
                        st.text(report_text)
                    
                    # Download button
                    file_extension = 'json' if report_format == 'JSON' else 'txt'
                    st.download_button(
                        label="📥 Download Report",
                        data=report_text,
                        file_name=f"skill_gap_analysis.{file_extension}",
                        mime=f"application/{file_extension}"
                    )
                
            except Exception as e:
                st.error(f"An error occurred during analysis: {str(e)}")
                st.error("Please check your input and try again.")

if __name__ == "__main__":
    main()