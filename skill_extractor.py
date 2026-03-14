"""
Skill extraction module for identifying skills from text using predefined skill lists.
"""

import re
from typing import List, Dict, Set, Tuple
from skills_database import get_all_skills, SKILL_CATEGORIES
from text_processor import TextProcessor

class SkillExtractor:
    """Class for extracting skills from text using various matching techniques."""
    
    def __init__(self, custom_skills: List[str] = None):
        """
        Initialize skill extractor.
        
        Args:
            custom_skills (List[str], optional): Additional custom skills to include
        """
        self.text_processor = TextProcessor()
        self.predefined_skills = get_all_skills()
        
        # Add custom skills if provided
        if custom_skills:
            self.predefined_skills.extend(custom_skills)
        
        # Convert to lowercase for case-insensitive matching
        self.skills_lower = [skill.lower() for skill in self.predefined_skills]
        
        # Create skill variations and synonyms
        self.skill_variations = self._create_skill_variations()
    
    def _create_skill_variations(self) -> Dict[str, List[str]]:
        """
        Create variations and common synonyms for skills.
        
        Returns:
            Dict[str, List[str]]: Dictionary mapping skills to their variations
        """
        variations = {}
        
        # Common programming language variations
        common_variations = {
            'javascript': ['js', 'javascript', 'java script'],
            'typescript': ['ts', 'typescript', 'type script'],
            'python': ['python', 'python3', 'py'],
            'c++': ['cpp', 'c++', 'c plus plus'],
            'c#': ['csharp', 'c#', 'c sharp'],
            'node.js': ['nodejs', 'node.js', 'node js'],
            'vue.js': ['vuejs', 'vue.js', 'vue js'],
            'react': ['reactjs', 'react.js', 'react js'],
            'angular': ['angularjs', 'angular.js', 'angular js'],
            'machine learning': ['ml', 'machine learning', 'machinelearning'],
            'artificial intelligence': ['ai', 'artificial intelligence'],
            'deep learning': ['dl', 'deep learning', 'deeplearning'],
            'tensorflow': ['tf', 'tensorflow', 'tensor flow'],
            'scikit-learn': ['sklearn', 'scikit-learn', 'scikit learn'],
            'natural language processing': ['nlp', 'natural language processing'],
            'computer vision': ['cv', 'computer vision'],
            'sql server': ['sqlserver', 'sql server', 'microsoft sql server'],
            'visual studio': ['vs', 'visual studio', 'visualstudio'],
            'visual studio code': ['vscode', 'vs code', 'visual studio code'],
            'amazon web services': ['aws', 'amazon web services'],
            'google cloud platform': ['gcp', 'google cloud', 'google cloud platform'],
            'microsoft azure': ['azure', 'microsoft azure']
        }
        
        # Add variations for each skill
        for skill in self.skills_lower:
            variations[skill] = [skill]
            
            # Add specific variations if they exist
            if skill in common_variations:
                variations[skill].extend(common_variations[skill])
            
            # Add versions with dots, hyphens, and spaces
            if '.' in skill:
                variations[skill].append(skill.replace('.', ''))
                variations[skill].append(skill.replace('.', ' '))
            
            if '-' in skill:
                variations[skill].append(skill.replace('-', ''))
                variations[skill].append(skill.replace('-', ' '))
            
            if '_' in skill:
                variations[skill].append(skill.replace('_', ''))
                variations[skill].append(skill.replace('_', ' '))
        
        return variations
    
    def extract_skills(self, text: str) -> Dict[str, any]:
        """
        Extract skills from text using multiple matching techniques.
        
        Args:
            text (str): Text to extract skills from
            
        Returns:
            Dict[str, any]: Dictionary containing extracted skills and metadata
        """
        if not text:
            return {
                'found_skills': [],
                'skills_by_category': {},
                'skill_count': 0,
                'skill_frequency': {},
                'confidence_scores': {}
            }
        
        # Clean and preprocess text
        cleaned_text = self.text_processor.clean_text(text)
        tokens = self.text_processor.preprocess_text(cleaned_text, remove_stopwords=False)
        
        # Find skills using different methods
        exact_matches = self._find_exact_matches(cleaned_text)
        fuzzy_matches = self._find_fuzzy_matches(cleaned_text)
        token_matches = self._find_token_matches(tokens)
        
        # Combine and deduplicate results
        all_found_skills = list(set(exact_matches + fuzzy_matches + token_matches))
        
        # Calculate skill frequency and confidence
        skill_frequency = self._calculate_skill_frequency(cleaned_text, all_found_skills)
        confidence_scores = self._calculate_confidence_scores(cleaned_text, all_found_skills, skill_frequency)
        
        # Categorize skills
        skills_by_category = self._categorize_skills(all_found_skills)
        
        return {
            'found_skills': sorted(all_found_skills),
            'skills_by_category': skills_by_category,
            'skill_count': len(all_found_skills),
            'skill_frequency': skill_frequency,
            'confidence_scores': confidence_scores
        }
    
    def _find_exact_matches(self, text: str) -> List[str]:
        """Find skills using exact string matching."""
        found_skills = []
        text_lower = text.lower()
        
        for skill in self.skills_lower:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text_lower):
                found_skills.append(skill)
        
        return found_skills
    
    def _find_fuzzy_matches(self, text: str) -> List[str]:
        """Find skills using variations and common synonyms."""
        found_skills = []
        text_lower = text.lower()
        
        for skill, variations in self.skill_variations.items():
            for variation in variations:
                pattern = r'\b' + re.escape(variation) + r'\b'
                if re.search(pattern, text_lower):
                    if skill not in found_skills:
                        found_skills.append(skill)
                    break
        
        return found_skills
    
    def _find_token_matches(self, tokens: List[str]) -> List[str]:
        """Find skills by matching individual tokens."""
        found_skills = []
        tokens_lower = [token.lower() for token in tokens]
        
        for skill in self.skills_lower:
            skill_tokens = skill.split()
            if len(skill_tokens) == 1:
                if skill_tokens[0] in tokens_lower:
                    found_skills.append(skill)
            else:
                # Check for multi-word skills in token sequence
                if self._check_token_sequence(tokens_lower, skill_tokens):
                    found_skills.append(skill)
        
        return found_skills
    
    def _check_token_sequence(self, tokens: List[str], skill_tokens: List[str]) -> bool:
        """Check if skill tokens appear in sequence within the token list."""
        if len(skill_tokens) > len(tokens):
            return False
        
        for i in range(len(tokens) - len(skill_tokens) + 1):
            if tokens[i:i + len(skill_tokens)] == skill_tokens:
                return True
        
        return False
    
    def _calculate_skill_frequency(self, text: str, skills: List[str]) -> Dict[str, int]:
        """Calculate how many times each skill appears in the text."""
        frequency = {}
        text_lower = text.lower()
        
        for skill in skills:
            count = 0
            # Check main skill
            pattern = r'\b' + re.escape(skill) + r'\b'
            count += len(re.findall(pattern, text_lower))
            
            # Check variations
            if skill in self.skill_variations:
                for variation in self.skill_variations[skill]:
                    if variation != skill:
                        var_pattern = r'\b' + re.escape(variation) + r'\b'
                        count += len(re.findall(var_pattern, text_lower))
            
            frequency[skill] = count
        
        return frequency
    
    def _calculate_confidence_scores(self, text: str, skills: List[str], 
                                   frequency: Dict[str, int]) -> Dict[str, float]:
        """Calculate confidence scores for each found skill."""
        confidence_scores = {}
        
        for skill in skills:
            score = 0.0
            
            # Base score for finding the skill
            score += 0.3
            
            # Frequency bonus (more mentions = higher confidence)
            freq = frequency.get(skill, 1)
            score += min(0.3, freq * 0.1)
            
            # Context bonus (skill appears with related keywords)
            context_score = self._calculate_context_score(text, skill)
            score += context_score * 0.4
            
            confidence_scores[skill] = min(1.0, score)
        
        return confidence_scores
    
    def _calculate_context_score(self, text: str, skill: str) -> float:
        """Calculate context score based on nearby related terms."""
        # This is a simplified context analysis
        # In a more sophisticated system, you could use word embeddings or NLP models
        
        context_keywords = {
            'programming': ['development', 'coding', 'programming', 'software', 'application'],
            'database': ['database', 'data', 'storage', 'query', 'table'],
            'web': ['web', 'website', 'frontend', 'backend', 'api'],
            'cloud': ['cloud', 'aws', 'azure', 'deployment', 'infrastructure'],
            'ml': ['machine learning', 'data science', 'ai', 'model', 'algorithm']
        }
        
        text_lower = text.lower()
        score = 0.0
        
        # Simple keyword matching for context
        for category, keywords in context_keywords.items():
            for keyword in keywords:
                if keyword in text_lower:
                    score += 0.1
        
        return min(1.0, score)
    
    def _categorize_skills(self, skills: List[str]) -> Dict[str, List[str]]:
        """Categorize found skills by their domain."""
        categorized = {}
        
        for category, category_skills in SKILL_CATEGORIES.items():
            category_skills_lower = [s.lower() for s in category_skills]
            found_in_category = []
            
            for skill in skills:
                if skill in category_skills_lower:
                    found_in_category.append(skill)
            
            if found_in_category:
                categorized[category] = sorted(found_in_category)
        
        return categorized
    
    def get_missing_skills(self, resume_skills: List[str], job_skills: List[str]) -> List[str]:
        """
        Find skills present in job description but missing from resume.
        
        Args:
            resume_skills (List[str]): Skills found in resume
            job_skills (List[str]): Skills found in job description
            
        Returns:
            List[str]: Skills missing from resume
        """
        resume_skills_set = set(skill.lower() for skill in resume_skills)
        job_skills_set = set(skill.lower() for skill in job_skills)
        
        missing_skills = job_skills_set - resume_skills_set
        return sorted(list(missing_skills))
    
    def calculate_skill_match_percentage(self, resume_skills: List[str], 
                                       job_skills: List[str]) -> float:
        """
        Calculate percentage of job skills that are present in resume.
        
        Args:
            resume_skills (List[str]): Skills found in resume
            job_skills (List[str]): Skills found in job description
            
        Returns:
            float: Match percentage (0-100)
        """
        if not job_skills:
            return 100.0
        
        resume_skills_set = set(skill.lower() for skill in resume_skills)
        job_skills_set = set(skill.lower() for skill in job_skills)
        
        matching_skills = resume_skills_set.intersection(job_skills_set)
        match_percentage = (len(matching_skills) / len(job_skills_set)) * 100
        
        return round(match_percentage, 2)