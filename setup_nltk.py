"""
Setup script to download all required NLTK resources.
Run this script once after installing requirements: python setup_nltk.py
"""

import nltk
import ssl

def download_nltk_resources():
    """Download all required NLTK resources with error handling."""
    
    # Try to handle SSL certificate issues
    try:
        _create_unverified_https_context = ssl._create_unverified_context
    except AttributeError:
        pass
    else:
        ssl._create_default_https_context = _create_unverified_https_context
    
    resources = [
        ('punkt', 'tokenizers'),
        ('punkt_tab', 'tokenizers'),
        ('stopwords', 'corpora'),
        ('wordnet', 'corpora'),
        ('omw-1.4', 'corpora'),
        ('averaged_perceptron_tagger', 'taggers')
    ]
    
    print("Downloading NLTK resources...")
    print("-" * 50)
    
    for resource, category in resources:
        try:
            # Check if already downloaded
            try:
                nltk.data.find(f'{category}/{resource}')
                print(f"✓ {resource:30} - Already installed")
                continue
            except LookupError:
                pass
            
            # Download the resource
            print(f"  Downloading {resource}...", end=" ", flush=True)
            nltk.download(resource, quiet=True)
            print("✓ Done")
            
        except Exception as e:
            print(f"✗ Failed: {e}")
            print(f"  Warning: '{resource}' download failed. App will use fallback methods.")
    
    print("-" * 50)
    print("NLTK setup complete!")
    print("\nYou can now run the app with: streamlit run app.py")

if __name__ == "__main__":
    download_nltk_resources()
