"""
Text processing utilities for cleaning and preprocessing text data.
"""

import re
import string
from typing import List, Set
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

class TextProcessor:
    """Class for text cleaning and preprocessing operations."""
    
    def __init__(self):
        """Initialize the text processor and download required NLTK data."""
        self.stemmer = PorterStemmer()
        
        # Download required NLTK data with better error handling
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            try:
                nltk.download('punkt', quiet=True)
            except Exception as e:
                print(f"Warning: Could not download NLTK 'punkt': {e}")
        
        try:
            nltk.data.find('tokenizers/punkt_tab')
        except LookupError:
            try:
                nltk.download('punkt_tab', quiet=True)
            except Exception as e:
                print(f"Warning: Could not download NLTK 'punkt_tab': {e}")
        
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            try:
                nltk.download('stopwords', quiet=True)
            except Exception as e:
                print(f"Warning: Could not download NLTK 'stopwords': {e}")
        
        # Initialize stopwords with fallback
        try:
            self.stop_words = set(stopwords.words('english'))
        except Exception:
            # Fallback to basic stopwords if download fails
            self.stop_words = {'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 
                             'from', 'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 
                             'that', 'the', 'to', 'was', 'will', 'with'}
    
    def clean_text(self, text: str) -> str:
        """
        Clean text by removing special characters, extra whitespace, and converting to lowercase.
        
        Args:
            text (str): Raw text to clean
            
        Returns:
            str: Cleaned text
        """
        if not text:
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove phone numbers
        text = re.sub(r'[\+\(]?[1-9][0-9 .\-\(\)]{8,}[0-9]', '', text)
        
        # Remove special characters but keep spaces and basic punctuation
        text = re.sub(r'[^a-zA-Z0-9\s\.\,\;\:\!\?]', ' ', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove leading and trailing whitespace
        text = text.strip()
        
        return text
    
    def tokenize(self, text: str) -> List[str]:
        """
        Tokenize text into individual words.
        
        Args:
            text (str): Text to tokenize
            
        Returns:
            List[str]: List of tokens
        """
        if not text:
            return []
        
        try:
            tokens = word_tokenize(text)
        except Exception:
            # Fallback to simple tokenization if NLTK fails
            tokens = re.findall(r'\b\w+\b', text.lower())
        
        return tokens
    
    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        """
        Remove common English stopwords from tokens.
        
        Args:
            tokens (List[str]): List of tokens
            
        Returns:
            List[str]: Tokens with stopwords removed
        """
        return [token for token in tokens if token.lower() not in self.stop_words]
    
    def stem_words(self, tokens: List[str]) -> List[str]:
        """
        Apply stemming to reduce words to their root form.
        
        Args:
            tokens (List[str]): List of tokens
            
        Returns:
            List[str]: Stemmed tokens
        """
        return [self.stemmer.stem(token) for token in tokens]
    
    def preprocess_text(self, text: str, remove_stopwords: bool = True, 
                       stem_words: bool = False) -> List[str]:
        """
        Complete text preprocessing pipeline.
        
        Args:
            text (str): Raw text to process
            remove_stopwords (bool): Whether to remove stopwords
            stem_words (bool): Whether to apply stemming
            
        Returns:
            List[str]: Processed tokens
        """
        # Clean text
        cleaned_text = self.clean_text(text)
        
        # Tokenize
        tokens = self.tokenize(cleaned_text)
        
        # Remove punctuation and empty tokens
        tokens = [token for token in tokens if token not in string.punctuation and token.strip()]
        
        # Remove stopwords if requested
        if remove_stopwords:
            tokens = self.remove_stopwords(tokens)
        
        # Apply stemming if requested
        if stem_words:
            tokens = self.stem_words(tokens)
        
        return tokens
    
    def extract_ngrams(self, tokens: List[str], n: int = 2) -> List[str]:
        """
        Extract n-grams from tokens.
        
        Args:
            tokens (List[str]): List of tokens
            n (int): Size of n-grams
            
        Returns:
            List[str]: List of n-grams
        """
        if len(tokens) < n:
            return []
        
        ngrams = []
        for i in range(len(tokens) - n + 1):
            ngram = ' '.join(tokens[i:i + n])
            ngrams.append(ngram)
        
        return ngrams
    
    def get_word_frequency(self, tokens: List[str]) -> dict:
        """
        Get word frequency distribution.
        
        Args:
            tokens (List[str]): List of tokens
            
        Returns:
            dict: Word frequency dictionary
        """
        frequency = {}
        for token in tokens:
            frequency[token] = frequency.get(token, 0) + 1
        
        return frequency