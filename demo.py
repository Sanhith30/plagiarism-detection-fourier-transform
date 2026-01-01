#!/usr/bin/env python3
"""
Demo script for Plagiarism Detection System
Shows the system working with sample documents
"""

from plagiarism_detector import FourierPlagiarismDetector
import os

def run_demo():
    """Run a demonstration of the plagiarism detection system"""
    print("=" * 70)
    print("PLAGIARISM DETECTION SYSTEM DEMONSTRATION")
    print("Using Fourier Transform for Mathematical Analysis")
    print("=" * 70)
    
    # Check if sample documents exist
    if not os.path.exists('documents'):
        print("Error: 'documents' folder not found!")
        print("Please ensure sample documents are in the 'documents' folder.")
        return
    
    # Initialize detector
    detector = FourierPlagiarismDetector('documents')
    
    # Run analysis
    results = detector.run_analysis()
    
    if results:
        print("\n" + "=" * 70)
        print("DEMO SUMMARY")
        print("=" * 70)
        print(f"✓ Successfully analyzed {len(detector.documents)} documents")
        print(f"✓ Found {len(results)} document pairs")
        print(f"✓ Vocabulary size: {len(detector.vocabulary)} unique words")
        
        print("\nKey Findings:")
        for result in results:
            print(f"  • {result['doc1']} vs {result['doc2']}: {result['similarity']:.1f}% ({result['classification']})")
        
        print("\n" + "=" * 70)
        print("WEB INTERFACE AVAILABLE")
        print("=" * 70)
        print("For a better experience, run the web interface:")
        print("1. Run: python app.py")
        print("2. Open: http://localhost:5000")
        print("3. Upload any two documents for comparison")
        print("=" * 70)

if __name__ == "__main__":
    run_demo()