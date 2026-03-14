"""
Similarity calculation module using TF-IDF vectorization and cosine similarity.
"""

import numpy as np
from typing import List, Dict, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from text_processor import TextProcessor

class SimilarityCalculator:
    """Class for calculating text similarity using TF-IDF and cosine similarity."""
    
    def __init__(self, max_features: int = 5000, ngram_range: Tuple[int, int] = (1, 2)):
        """
        Initialize similarity calculator.
        
        Args:
            max_features (int): Maximum number of features for TF-IDF
            ngram_range (Tuple[int, int]): Range of n-grams to use
        """
        self.text_processor = TextProcessor()
        self.max_features = max_features
        self.ngram_range = ngram_range
        self.vectorizer = None
        self.tfidf_matrix = None
        
    def calculate_similarity(self, resume_text: str, job_description: str) -> Dict[str, any]:
        """
        Calculate similarity between resume and job description.
        
        Args:
            resume_text (str): Resume text
            job_description (str): Job description text
            
        Returns:
            Dict[str, any]: Similarity metrics and analysis
        """
        if not resume_text or not job_description:
            return {
                'cosine_similarity': 0.0,
                'match_percentage': 0.0,
                'common_terms': [],
                'resume_unique_terms': [],
                'job_unique_terms': [],
                'top_matching_terms': []
            }
        
        # Preprocess texts
        resume_processed = self._preprocess_for_tfidf(resume_text)
        job_processed = self._preprocess_for_tfidf(job_description)
        
        # Create TF-IDF vectors
        documents = [resume_processed, job_processed]
        
        # Initialize and fit TF-IDF vectorizer
        self.vectorizer = TfidfVectorizer(
            max_features=self.max_features,
            ngram_range=self.ngram_range,
            stop_words='english',
            lowercase=True,
            token_pattern=r'\b[a-zA-Z][a-zA-Z0-9]*\b'
        )
        
        self.tfidf_matrix = self.vectorizer.fit_transform(documents)
        
        # Calculate cosine similarity
        similarity_matrix = cosine_similarity(self.tfidf_matrix)
        cosine_sim = similarity_matrix[0][1]  # Similarity between resume and job description
        
        # Convert to percentage
        match_percentage = cosine_sim * 100
        
        # Analyze term overlap and importance
        analysis = self._analyze_term_overlap(resume_processed, job_processed)
        
        return {
            'cosine_similarity': round(cosine_sim, 4),
            'match_percentage': round(match_percentage, 2),
            'common_terms': analysis['common_terms'],
            'resume_unique_terms': analysis['resume_unique_terms'],
            'job_unique_terms': analysis['job_unique_terms'],
            'top_matching_terms': analysis['top_matching_terms']
        }
    
    def _preprocess_for_tfidf(self, text: str) -> str:
        """
        Preprocess text specifically for TF-IDF vectorization.
        
        Args:
            text (str): Raw text
            
        Returns:
            str: Preprocessed text
        """
        # Clean text
        cleaned_text = self.text_processor.clean_text(text)
        
        # Tokenize and rejoin (keeping it as string for TF-IDF)
        tokens = self.text_processor.preprocess_text(cleaned_text, remove_stopwords=False)
        
        # Filter out very short tokens and numbers-only tokens
        filtered_tokens = []
        for token in tokens:
            if len(token) > 2 and not token.isdigit():
                filtered_tokens.append(token)
        
        return ' '.join(filtered_tokens)
    
    def _analyze_term_overlap(self, resume_text: str, job_text: str) -> Dict[str, List[str]]:
        """
        Analyze term overlap between resume and job description.
        
        Args:
            resume_text (str): Preprocessed resume text
            job_text (str): Preprocessed job description text
            
        Returns:
            Dict[str, List[str]]: Analysis of term overlap
        """
        # Get feature names and TF-IDF scores
        feature_names = self.vectorizer.get_feature_names_out()
        resume_scores = self.tfidf_matrix[0].toarray()[0]
        job_scores = self.tfidf_matrix[1].toarray()[0]
        
        # Find terms present in both documents
        resume_terms = set()
        job_terms = set()
        common_terms = set()
        
        for i, feature in enumerate(feature_names):
            if resume_scores[i] > 0:
                resume_terms.add(feature)
            if job_scores[i] > 0:
                job_terms.add(feature)
            if resume_scores[i] > 0 and job_scores[i] > 0:
                common_terms.add(feature)
        
        # Find unique terms
        resume_unique = resume_terms - job_terms
        job_unique = job_terms - resume_terms
        
        # Find top matching terms (terms with high scores in both documents)
        top_matching_terms = []
        for i, feature in enumerate(feature_names):
            if resume_scores[i] > 0 and job_scores[i] > 0:
                combined_score = resume_scores[i] * job_scores[i]
                top_matching_terms.append((feature, combined_score))
        
        # Sort by combined score and take top terms
        top_matching_terms.sort(key=lambda x: x[1], reverse=True)
        top_matching_terms = [term[0] for term in top_matching_terms[:20]]
        
        return {
            'common_terms': sorted(list(common_terms))[:30],
            'resume_unique_terms': sorted(list(resume_unique))[:30],
            'job_unique_terms': sorted(list(job_unique))[:30],
            'top_matching_terms': top_matching_terms
        }
    
    def get_feature_importance(self, text_index: int = 0, top_n: int = 20) -> List[Tuple[str, float]]:
        """
        Get top features (terms) by TF-IDF score for a given document.
        
        Args:
            text_index (int): Index of document (0 for resume, 1 for job description)
            top_n (int): Number of top features to return
            
        Returns:
            List[Tuple[str, float]]: List of (feature, score) tuples
        """
        if self.vectorizer is None or self.tfidf_matrix is None:
            return []
        
        feature_names = self.vectorizer.get_feature_names_out()
        scores = self.tfidf_matrix[text_index].toarray()[0]
        
        # Create list of (feature, score) tuples
        feature_scores = [(feature_names[i], scores[i]) for i in range(len(feature_names)) if scores[i] > 0]
        
        # Sort by score and return top N
        feature_scores.sort(key=lambda x: x[1], reverse=True)
        return feature_scores[:top_n]
    
    def calculate_weighted_similarity(self, resume_text: str, job_description: str,
                                    skill_weight: float = 0.6, content_weight: float = 0.4) -> Dict[str, any]:
        """
        Calculate weighted similarity giving more importance to skills vs general content.
        
        Args:
            resume_text (str): Resume text
            job_description (str): Job description text
            skill_weight (float): Weight for skill-based similarity
            content_weight (float): Weight for general content similarity
            
        Returns:
            Dict[str, any]: Weighted similarity metrics
        """
        # Calculate general content similarity
        content_similarity = self.calculate_similarity(resume_text, job_description)
        
        # For skill-weighted similarity, we could implement skill-focused TF-IDF
        # This is a simplified version - in practice, you might want to:
        # 1. Extract skills first
        # 2. Create separate TF-IDF for skills vs general content
        # 3. Weight them appropriately
        
        # For now, return the general similarity with the understanding that
        # skill matching is handled separately in the SkillExtractor
        weighted_similarity = {
            'weighted_score': content_similarity['cosine_similarity'],
            'weighted_percentage': content_similarity['match_percentage'],
            'content_similarity': content_similarity,
            'skill_weight': skill_weight,
            'content_weight': content_weight
        }
        
        return weighted_similarity
    
    def compare_multiple_documents(self, documents: List[str], labels: List[str] = None) -> np.ndarray:
        """
        Compare multiple documents and return similarity matrix.
        
        Args:
            documents (List[str]): List of documents to compare
            labels (List[str], optional): Labels for documents
            
        Returns:
            np.ndarray: Similarity matrix
        """
        if not documents:
            return np.array([])
        
        # Preprocess all documents
        processed_docs = [self._preprocess_for_tfidf(doc) for doc in documents]
        
        # Create TF-IDF vectors
        vectorizer = TfidfVectorizer(
            max_features=self.max_features,
            ngram_range=self.ngram_range,
            stop_words='english',
            lowercase=True
        )
        
        tfidf_matrix = vectorizer.fit_transform(processed_docs)
        
        # Calculate similarity matrix
        similarity_matrix = cosine_similarity(tfidf_matrix)
        
        return similarity_matrix