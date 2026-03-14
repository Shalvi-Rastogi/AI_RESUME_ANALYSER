"""
Main script to run the Skill Gap Analyzer from command line.
"""

import argparse
import sys
from pathlib import Path

from skill_gap_analyzer import SkillGapAnalyzer


def read_file(file_path: str) -> str:
    """Read content from a file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return ""


def save_analysis_to_file(analysis_result: dict, output_path: str, format: str = 'json'):
    """Save analysis results to a file."""
    try:
        analyzer = SkillGapAnalyzer()
        formatted_result = analyzer.export_analysis(analysis_result, format)
        
        with open(output_path, 'w', encoding='utf-8') as file:
            file.write(formatted_result)
        
        print(f"Analysis saved to: {output_path}")
    except Exception as e:
        print(f"Error saving analysis: {e}")


def main():
    """Main function to run the skill gap analyzer."""
    parser = argparse.ArgumentParser(
        description="Analyze skill gaps between a resume and job description"
    )
    
    # Input options
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        '--files', '-f',
        nargs=2,
        help='Path to resume file and job description file (in that order)'
    )
    group.add_argument(
        '--interactive', '-i',
        action='store_true',
        help='Run in interactive mode'
    )
    
    # Output options
    parser.add_argument(
        '--output', '-o',
        help='Path to save analysis results (optional)'
    )
    parser.add_argument(
        '--format',
        choices=['json', 'text'],
        default='json',
        help='Output format (default: json)'
    )
    parser.add_argument(
        '--custom-skills',
        nargs='*',
        help='Additional custom skills to include in analysis'
    )
    
    args = parser.parse_args()
    
    # Initialize analyzer
    analyzer = SkillGapAnalyzer(custom_skills=args.custom_skills)
    
    if args.files:
        # File mode
        resume_path, job_path = args.files
        print(f"Reading resume from: {resume_path}")
        print(f"Reading job description from: {job_path}")
        
        resume_text = read_file(resume_path)
        job_description = read_file(job_path)
        
        if not resume_text:
            print("Error: Could not read resume file.")
            sys.exit(1)
        if not job_description:
            print("Error: Could not read job description file.")
            sys.exit(1)
            
    elif args.interactive:
        # Interactive mode
        print("=== Skill Gap Analyzer - Interactive Mode ===\n")
        
        print("Please paste your resume text (press Enter twice when done):")
        resume_lines = []
        while True:
            line = input()
            if line == "" and resume_lines and resume_lines[-1] == "":
                break
            resume_lines.append(line)
        resume_text = '\n'.join(resume_lines[:-1])  # Remove the last empty line
        
        print("\nPlease paste the job description (press Enter twice when done):")
        job_lines = []
        while True:
            line = input()
            if line == "" and job_lines and job_lines[-1] == "":
                break
            job_lines.append(line)
        job_description = '\n'.join(job_lines[:-1])  # Remove the last empty line
    
    # Perform analysis
    print("\n=== Starting Analysis ===")
    try:
        analysis_result = analyzer.analyze(resume_text, job_description)
        
        # Display results
        print("\n=== ANALYSIS COMPLETE ===\n")
        
        summary = analysis_result['summary']
        print(f"Overall Match Score: {summary['overall_match_percentage']}%")
        print(f"Match Level: {summary['match_level']}")
        print(f"Description: {summary['match_description']}\n")
        
        skill_gap = analysis_result['skill_analysis']['skill_gap_analysis']
        print(f"Skills Analysis:")
        print(f"  • Total job skills required: {skill_gap['total_job_skills']}")
        print(f"  • Skills matched: {skill_gap['total_matching']}")
        print(f"  • Skills missing: {len(skill_gap['missing_skills'])}")
        print(f"  • Skill match percentage: {skill_gap['skill_match_percentage']}%\n")
        
        # Show top missing skills
        if skill_gap['missing_skills']:
            print("Top Missing Skills:")
            for skill in skill_gap['missing_skills'][:10]:
                print(f"  • {skill}")
            print()
        
        # Show recommendations
        recommendations = analysis_result['recommendations']
        if recommendations['high_priority']:
            print("High Priority Recommendations:")
            for rec in recommendations['high_priority']:
                print(f"  • {rec}")
            print()
        
        # Save to file if requested
        if args.output:
            save_analysis_to_file(analysis_result, args.output, args.format)
        else:
            # Ask if user wants to save
            save_choice = input("Would you like to save the detailed analysis to a file? (y/n): ").lower()
            if save_choice == 'y':
                filename = f"skill_gap_analysis.{args.format}"
                save_analysis_to_file(analysis_result, filename, args.format)
        
    except Exception as e:
        print(f"Error during analysis: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()