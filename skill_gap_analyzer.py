"""
Main Skill Gap Analyzer class that combines all components to analyze resumes against job descriptions.
"""

import json
from typing import Dict, List, Any, Optional
from datetime import datetime

from text_processor import TextProcessor
from skill_extractor import SkillExtractor
from similarity_calculator import SimilarityCalculator


class SkillGapAnalyzer:
    """
    Main class for analyzing skill gaps between resumes and job descriptions.
    
    This class combines text processing, skill extraction, and similarity calculation
    to provide comprehensive analysis of how well a resume matches a job description.
    """
    
    def __init__(self, custom_skills: Optional[List[str]] = None):
        """
        Initialize the Skill Gap Analyzer.
        
        Args:
            custom_skills (Optional[List[str]]): Additional custom skills to include in analysis
        """
        self.text_processor = TextProcessor()
        self.skill_extractor = SkillExtractor(custom_skills)
        self.similarity_calculator = SimilarityCalculator()
        
    def analyze(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        """
        Perform comprehensive skill gap analysis.
        
        Args:
            resume_text (str): The candidate's resume text
            job_description (str): The job posting description
            
        Returns:
            Dict[str, Any]: Comprehensive analysis results
        """
        if not resume_text or not job_description:
            return self._empty_analysis()
        
        # Extract skills from both texts
        print("Extracting skills from resume...")
        resume_skills = self.skill_extractor.extract_skills(resume_text)
        
        print("Extracting skills from job description...")
        job_skills = self.skill_extractor.extract_skills(job_description)
        
        # Calculate text similarity
        print("Calculating text similarity...")
        similarity_analysis = self.similarity_calculator.calculate_similarity(
            resume_text, job_description
        )
        
        # Analyze skill gaps
        print("Analyzing skill gaps...")
        gap_analysis = self._analyze_skill_gaps(resume_skills, job_skills)
        
        # Calculate overall match score
        overall_match = self._calculate_overall_match(
            gap_analysis['skill_match_percentage'],
            similarity_analysis['match_percentage']
        )
        
        # Generate recommendations
        recommendations = self._generate_recommendations(gap_analysis, similarity_analysis)
        
        # Compile final analysis
        analysis_result = {
            'timestamp': datetime.now().isoformat(),
            'overall_match_score': overall_match,
            'skill_analysis': {
                'resume_skills': resume_skills,
                'job_skills': job_skills,
                'skill_gap_analysis': gap_analysis
            },
            'text_similarity': similarity_analysis,
            'recommendations': recommendations,
            'summary': self._generate_summary(gap_analysis, similarity_analysis, overall_match)
        }
        
        return analysis_result
    
    def _analyze_skill_gaps(self, resume_skills: Dict[str, Any], 
                           job_skills: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze gaps between resume skills and job requirements.
        
        Args:
            resume_skills (Dict[str, Any]): Skills extracted from resume
            job_skills (Dict[str, Any]): Skills extracted from job description
            
        Returns:
            Dict[str, Any]: Skill gap analysis
        """
        resume_skill_list = resume_skills['found_skills']
        job_skill_list = job_skills['found_skills']
        
        # Find matching, missing, and additional skills
        matching_skills = self._find_matching_skills(resume_skill_list, job_skill_list)
        missing_skills = self.skill_extractor.get_missing_skills(resume_skill_list, job_skill_list)
        additional_skills = self.skill_extractor.get_missing_skills(job_skill_list, resume_skill_list)
        
        # Calculate skill match percentage
        skill_match_percentage = self.skill_extractor.calculate_skill_match_percentage(
            resume_skill_list, job_skill_list
        )
        
        # Categorize missing skills
        missing_by_category = self._categorize_missing_skills(missing_skills)
        
        # Calculate skill coverage by category
        category_coverage = self._calculate_category_coverage(
            resume_skills['skills_by_category'],
            job_skills['skills_by_category']
        )
        
        return {
            'matching_skills': matching_skills,
            'missing_skills': missing_skills,
            'additional_skills': additional_skills,
            'skill_match_percentage': skill_match_percentage,
            'missing_by_category': missing_by_category,
            'category_coverage': category_coverage,
            'total_job_skills': len(job_skill_list),
            'total_resume_skills': len(resume_skill_list),
            'total_matching': len(matching_skills)
        }
    
    def _find_matching_skills(self, resume_skills: List[str], job_skills: List[str]) -> List[str]:
        """Find skills that appear in both resume and job description."""
        resume_set = set(skill.lower() for skill in resume_skills)
        job_set = set(skill.lower() for skill in job_skills)
        matching = resume_set.intersection(job_set)
        return sorted(list(matching))
    
    def _categorize_missing_skills(self, missing_skills: List[str]) -> Dict[str, List[str]]:
        """Categorize missing skills by domain."""
        categorized = {}
        
        # Use the skill extractor's categorization method
        dummy_skills_dict = {'found_skills': missing_skills}
        categorized_skills = self.skill_extractor._categorize_skills(missing_skills)
        
        return categorized_skills
    
    def _calculate_category_coverage(self, resume_categories: Dict[str, List[str]], 
                                   job_categories: Dict[str, List[str]]) -> Dict[str, float]:
        """Calculate skill coverage percentage for each category."""
        coverage = {}
        
        for category, job_skills in job_categories.items():
            if not job_skills:
                continue
                
            resume_skills = resume_categories.get(category, [])
            
            # Convert to sets for intersection
            job_set = set(skill.lower() for skill in job_skills)
            resume_set = set(skill.lower() for skill in resume_skills)
            
            # Calculate coverage percentage
            matching = len(job_set.intersection(resume_set))
            total_required = len(job_set)
            coverage_percentage = (matching / total_required) * 100 if total_required > 0 else 0
            
            coverage[category] = round(coverage_percentage, 2)
        
        return coverage
    
    def _calculate_overall_match(self, skill_match_percentage: float, 
                               text_similarity_percentage: float,
                               skill_weight: float = 0.7) -> float:
        """
        Calculate overall match score combining skill match and text similarity.
        
        Args:
            skill_match_percentage (float): Skill matching percentage
            text_similarity_percentage (float): Text similarity percentage
            skill_weight (float): Weight given to skill matching vs text similarity
            
        Returns:
            float: Overall match score (0-100)
        """
        text_weight = 1.0 - skill_weight
        overall_score = (skill_match_percentage * skill_weight + 
                        text_similarity_percentage * text_weight)
        
        return round(overall_score, 2)
    
    def _generate_recommendations(self, gap_analysis: Dict[str, Any], 
                                similarity_analysis: Dict[str, Any]) -> Dict[str, List[str]]:
        """Generate recommendations based on the analysis."""
        recommendations = {
            'high_priority': [],
            'medium_priority': [],
            'low_priority': [],
            'general': []
        }
        
        missing_skills = gap_analysis['missing_skills']
        skill_match_percentage = gap_analysis['skill_match_percentage']
        category_coverage = gap_analysis['category_coverage']
        
        # High priority recommendations
        if skill_match_percentage < 50:
            recommendations['high_priority'].append(
                "Critical skill gap identified. Focus on acquiring the most important missing skills."
            )
        
        # Recommendations based on missing skills count
        if len(missing_skills) > 10:
            recommendations['high_priority'].append(
                f"Large skill gap detected ({len(missing_skills)} missing skills). "
                "Consider prioritizing the most relevant skills for this role."
            )
        elif len(missing_skills) > 5:
            recommendations['medium_priority'].append(
                f"Moderate skill gap ({len(missing_skills)} missing skills). "
                "Focus on acquiring key technical skills."
            )
        
        # Category-specific recommendations
        for category, coverage in category_coverage.items():
            if coverage < 30:
                recommendations['high_priority'].append(
                    f"Low {category} coverage ({coverage}%). "
                    f"Consider strengthening skills in this area."
                )
            elif coverage < 60:
                recommendations['medium_priority'].append(
                    f"Moderate {category} coverage ({coverage}%). "
                    f"Adding a few more {category} skills would improve your profile."
                )
        
        # General recommendations
        if similarity_analysis['match_percentage'] < 40:
            recommendations['general'].append(
                "Consider tailoring your resume language to better match the job description."
            )
        
        recommendations['general'].append(
            "Review the job description carefully and highlight relevant experience that matches the requirements."
        )
        
        if gap_analysis['additional_skills']:
            recommendations['general'].append(
                "You have additional skills not mentioned in the job description. "
                "Consider highlighting how these skills add value to the role."
            )
        
        return recommendations
    
    def _generate_summary(self, gap_analysis: Dict[str, Any], 
                        similarity_analysis: Dict[str, Any], 
                        overall_match: float) -> Dict[str, Any]:
        """Generate a summary of the analysis."""
        missing_count = len(gap_analysis['missing_skills'])
        matching_count = gap_analysis['total_matching']
        total_job_skills = gap_analysis['total_job_skills']
        
        # Determine match level
        if overall_match >= 80:
            match_level = "Excellent"
            match_description = "Your profile is an excellent match for this position."
        elif overall_match >= 70:
            match_level = "Good"
            match_description = "Your profile is a good match with some areas for improvement."
        elif overall_match >= 50:
            match_level = "Moderate"
            match_description = "Your profile has potential but requires skill development."
        else:
            match_level = "Poor"
            match_description = "Significant skill gaps exist for this position."
        
        return {
            'overall_match_percentage': overall_match,
            'match_level': match_level,
            'match_description': match_description,
            'skills_matched': matching_count,
            'skills_missing': missing_count,
            'total_job_skills': total_job_skills,
            'text_similarity_percentage': similarity_analysis['match_percentage'],
            'key_strengths': gap_analysis['matching_skills'][:5],  # Top 5 matching skills
            'top_skill_gaps': gap_analysis['missing_skills'][:5]   # Top 5 missing skills
        }
    
    def _empty_analysis(self) -> Dict[str, Any]:
        """Return empty analysis structure when input is invalid."""
        return {
            'timestamp': datetime.now().isoformat(),
            'overall_match_score': 0.0,
            'skill_analysis': {
                'resume_skills': {'found_skills': [], 'skills_by_category': {}, 'skill_count': 0},
                'job_skills': {'found_skills': [], 'skills_by_category': {}, 'skill_count': 0},
                'skill_gap_analysis': {
                    'matching_skills': [],
                    'missing_skills': [],
                    'skill_match_percentage': 0.0
                }
            },
            'text_similarity': {'match_percentage': 0.0, 'cosine_similarity': 0.0},
            'recommendations': {'high_priority': [], 'medium_priority': [], 'low_priority': [], 'general': []},
            'summary': {
                'overall_match_percentage': 0.0,
                'match_level': 'Poor',
                'match_description': 'Unable to analyze - invalid input provided.'
            }
        }
    
    def export_analysis(self, analysis_result: Dict[str, Any], format: str = 'json') -> str:
        """
        Export analysis results in different formats.
        
        Args:
            analysis_result (Dict[str, Any]): Analysis results from analyze()
            format (str): Export format ('json', 'text')
            
        Returns:
            str: Formatted analysis results
        """
        if format == 'json':
            return json.dumps(analysis_result, indent=2, default=str)
        elif format == 'text':
            return self._format_text_report(analysis_result)
        else:
            raise ValueError("Unsupported format. Use 'json' or 'text'.")
    
    def _format_text_report(self, analysis: Dict[str, Any]) -> str:
        """Format analysis results as a text report."""
        summary = analysis['summary']
        skill_analysis = analysis['skill_analysis']['skill_gap_analysis']
        
        report = f"""
SKILL GAP ANALYSIS REPORT
Generated: {analysis['timestamp']}
{'=' * 50}

OVERALL MATCH SCORE: {summary['overall_match_percentage']}%
MATCH LEVEL: {summary['match_level']}

{summary['match_description']}

SKILL ANALYSIS:
- Total Job Skills Required: {summary['total_job_skills']}
- Skills Matched: {summary['skills_matched']}
- Skills Missing: {summary['skills_missing']}
- Skill Match Percentage: {skill_analysis['skill_match_percentage']}%

KEY STRENGTHS:
{chr(10).join('• ' + skill for skill in summary['key_strengths'])}

TOP SKILL GAPS:
{chr(10).join('• ' + skill for skill in summary['top_skill_gaps'])}

RECOMMENDATIONS:
"""
        
        recommendations = analysis['recommendations']
        if recommendations['high_priority']:
            report += "\nHigh Priority:\n"
            for rec in recommendations['high_priority']:
                report += f"• {rec}\n"
        
        if recommendations['medium_priority']:
            report += "\nMedium Priority:\n"
            for rec in recommendations['medium_priority']:
                report += f"• {rec}\n"
        
        if recommendations['general']:
            report += "\nGeneral:\n"
            for rec in recommendations['general']:
                report += f"• {rec}\n"
        
        return report