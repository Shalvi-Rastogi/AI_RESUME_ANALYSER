# AI-Based Skill Gap Analyzer

A comprehensive tool that analyzes the skill gap between a candidate's resume and a job description using AI-powered natural language processing and machine learning techniques.

## 🌟 Features

- **Text Preprocessing**: Advanced text cleaning using NLTK
- **Skill Extraction**: Intelligent skill identification using predefined skill databases
- **Similarity Analysis**: TF-IDF vectorization with cosine similarity calculation
- **Gap Analysis**: Detailed skill gap identification and categorization
- **Interactive Web Interface**: Beautiful Streamlit-based web application
- **Multiple Export Formats**: JSON and text report generation
- **Comprehensive Recommendations**: AI-powered suggestions for skill improvement

## 🚀 Quick Start

### Installation

1. **Clone or download the project files**

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # or
   source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

 4. **Setup NLTK resources** (recommended for first-time setup):
   ```bash
   python setup_nltk.py
   ```
   This downloads required NLP resources. If you skip this step, resources will download automatically when you first run the app (may take a moment).

### Usage

#### 1. Web Interface (Recommended)
```bash
streamlit run app.py
```
This launches an interactive web interface where you can:
- Paste your resume and job description
- View visualizations and detailed analysis
- Get instant recommendations
- Export reports

#### 2. Command Line Interface
```bash
# Interactive mode
python main.py --interactive

# File mode
python main.py --files resume.txt job_description.txt

# With custom output
python main.py --files resume.txt job_description.txt --output analysis.json --format json
```

#### 3. Python API
```python
from skill_gap_analyzer import SkillGapAnalyzer

# Initialize analyzer
analyzer = SkillGapAnalyzer()

# Analyze
result = analyzer.analyze(resume_text, job_description_text)

# Get overall match score
print(f"Match Score: {result['summary']['overall_match_percentage']}%")

# Get missing skills
missing_skills = result['skill_analysis']['skill_gap_analysis']['missing_skills']
print(f"Missing Skills: {missing_skills}")
```

#### 4. Run Example Analysis
```bash
python example_usage.py
```

## 📊 What You Get

### Analysis Results
- **Overall Match Score**: Percentage showing how well the resume matches the job
- **Skill Breakdown**: Detailed categorization of matching, missing, and additional skills
- **Category Coverage**: Skill coverage percentage by domain (Programming, Cloud, etc.)
- **Text Similarity**: Content similarity analysis using TF-IDF and cosine similarity
- **Actionable Recommendations**: Prioritized suggestions for improvement

### Visualizations (Web Interface)
- Skill distribution pie charts
- Category coverage bar charts
- Word clouds of missing skills
- Interactive skill breakdowns

### Export Options
- **JSON Format**: Complete machine-readable analysis data
- **Text Format**: Human-readable summary report

## 🧠 How It Works

### 1. Text Processing
- Cleans and normalizes text data
- Removes noise (URLs, emails, special characters)
- Tokenizes and preprocesses content

### 2. Skill Extraction
- Uses comprehensive skill database (500+ skills across multiple domains)
- Employs fuzzy matching for skill variations
- Calculates confidence scores for found skills
- Supports custom skill addition

### 3. Similarity Analysis
- Applies TF-IDF vectorization
- Calculates cosine similarity between documents
- Identifies common and unique terms
- Provides weighted similarity scoring

### 4. Gap Analysis
- Compares skill sets between resume and job description
- Categorizes skills by domain
- Calculates coverage percentages
- Identifies priority skill gaps

### 5. Recommendations
- Generates targeted improvement suggestions
- Prioritizes recommendations by importance
- Provides category-specific guidance

## 🛠 Project Structure

```
AI_skill/
├── skill_gap_analyzer.py      # Main analyzer class
├── text_processor.py          # Text cleaning and preprocessing
├── skill_extractor.py         # Skill identification and matching
├── similarity_calculator.py   # TF-IDF and similarity calculations
├── skills_database.py         # Comprehensive skill definitions
├── app.py                     # Streamlit web interface
├── main.py                    # Command-line interface
├── example_usage.py           # Example analysis and demonstrations
├── requirements.txt           # Python dependencies
└── README.md                 # This file
```

## 🎯 Skill Categories

The analyzer recognizes skills across multiple domains:
- **Programming Languages**: Python, JavaScript, Java, C++, etc.
- **Web Technologies**: React, Node.js, Django, APIs, etc.
- **Databases**: MySQL, PostgreSQL, MongoDB, etc.
- **Cloud Platforms**: AWS, Azure, Google Cloud, Docker, etc.
- **Data Science**: Machine Learning, TensorFlow, pandas, etc.
- **Tools & Frameworks**: Git, Jenkins, Kubernetes, etc.
- **Soft Skills**: Leadership, communication, teamwork, etc.
- **Business Skills**: Agile, project management, etc.
- **Certifications**: AWS Certified, PMP, etc.

## 📈 Example Output

```
OVERALL MATCH SCORE: 68.5%
MATCH LEVEL: Moderate

SKILL ANALYSIS:
• Total job skills required: 20
• Skills matched: 12
• Skills missing: 8
• Skill match percentage: 60.0%

TOP MISSING SKILLS:
1. machine learning
2. tensorflow
3. data visualization
4. statistics
5. feature engineering

KEY STRENGTHS:
1. python
2. sql
3. git
4. aws
5. docker

HIGH PRIORITY RECOMMENDATIONS:
• Moderate skill gap (8 missing skills). Focus on acquiring key technical skills.
• Low Data Science coverage (25%). Consider strengthening skills in this area.
```

## 🔧 Customization

### Adding Custom Skills
```python
# Via code
custom_skills = ["MLOps", "Kubernetes", "GraphQL"]
analyzer = SkillGapAnalyzer(custom_skills=custom_skills)

# Via web interface
# Use the sidebar in the Streamlit app to add custom skills
```

### Adjusting Weights
```python
# Modify skill vs content weighting
similarity = analyzer.similarity_calculator.calculate_weighted_similarity(
    resume_text, job_text, 
    skill_weight=0.8,  # 80% weight on skills
    content_weight=0.2  # 20% weight on general content
)
```

## 📋 Requirements

- Python 3.7+
- scikit-learn
- nltk
- streamlit
- pandas
- numpy
- matplotlib
- seaborn
- wordcloud
- plotly

## 🔧 Troubleshooting

### NLTK Download Issues

If you encounter NLTK download errors:

1. **Run the setup script**:
   ```bash
   python setup_nltk.py
   ```

2. **Manual download**:
   ```python
   import nltk
   nltk.download('all')  # Downloads all resources (slower but comprehensive)
   ```

3. **SSL Certificate Errors**:
   ```python
   import ssl
   import nltk
   
   ssl._create_default_https_context = ssl._create_unverified_context
   nltk.download('punkt')
   ```

4. **Offline Mode**: The app includes fallback methods and will work even if NLTK downloads fail, though with slightly reduced accuracy.

### ModuleNotFoundError: No module named 'exceptions'

This error occurs when the wrong `docx` package is installed. Fix it by:

```bash
pip uninstall docx -y
pip uninstall python-docx -y
pip install python-docx
```

**Note**: There are two different packages:
- `docx` - Old, incompatible package (❌ Don't use)
- `python-docx` - Correct package (✅ Use this)

### Streamlit Issues

If the app doesn't start:
```bash
# Clear Streamlit cache
streamlit cache clear

# Specify port
streamlit run app.py --server.port 8501
```

### File Upload Issues

- Supported formats: PDF, DOCX, TXT
- Maximum file size: 200MB (configurable in Streamlit)
- Ensure files are not password-protected

## 🎓 Use Cases

- **Job Seekers**: Optimize resumes to better match job requirements
- **Career Planning**: Identify skills to develop for target roles
- **Recruiters**: Quickly assess candidate-job fit
- **HR Departments**: Analyze skill gaps in teams
- **Educational Planning**: Align curriculum with industry demands

## 🔮 Future Enhancements

- **Deep Learning Models**: Advanced skill extraction using transformers
- **Industry-Specific Analysis**: Tailored analysis for different sectors
- **Skill Trend Analysis**: Integration with job market data
- **Multi-Language Support**: Support for non-English resumes
- **API Integration**: Connect with job boards and ATS systems

## 🤝 Contributing

Feel free to contribute by:
- Adding new skills to the database
- Improving skill extraction algorithms
- Enhancing the user interface
- Adding new analysis features
- Reporting issues and bugs

## 📄 License

This project is open-source and available under the MIT License.

---

**Ready to analyze your skill gaps?** Run `streamlit run app.py` to get started!