#!/usr/bin/env python3
"""
Plagiarism Detection System using Fourier Transform
Final Year Capstone Project

Author: Computer Science Student
Date: January 2026
Description: A mathematical approach to plagiarism detection using Discrete Fourier Transform
"""

import os
import re
import numpy as np
from collections import Counter
from sklearn.metrics.pairwise import cosine_similarity
import PyPDF2
from docx import Document
import warnings
warnings.filterwarnings('ignore')

class FourierPlagiarismDetector:
    """
    Plagiarism Detection System using Discrete Fourier Transform
    
    Mathematical Foundation:
    1. Text → Word Frequency Vector (Signal): x(n)
    2. DFT: X(k) = Σ x(n) * e^(-j2πkn/N)
    3. Magnitude Spectrum: |X(k)|
    4. Cosine Similarity: cos(θ) = (A·B)/(|A||B|)
    """
    
    def __init__(self, documents_folder="documents"):
        self.documents_folder = documents_folder
        self.documents = {}
        self.processed_signals = {}
        self.magnitude_spectra = {}
        self.vocabulary = set()
        
    def read_txt_file(self, filepath):
        """Read text from TXT file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                return file.read()
        except UnicodeDecodeError:
            with open(filepath, 'r', encoding='latin-1') as file:
                return file.read()
    
    def read_pdf_file(self, filepath):
        """Read text from PDF file using PyPDF2"""
        text = ""
        try:
            with open(filepath, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error reading PDF {filepath}: {e}")
        return text
    
    def read_docx_file(self, filepath):
        """Read text from DOCX file"""
        text = ""
        try:
            doc = Document(filepath)
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
        except Exception as e:
            print(f"Error reading DOCX {filepath}: {e}")
        return text
    
    def preprocess_text(self, text):
        """
        Text Preprocessing Pipeline:
        1. Convert to lowercase
        2. Remove punctuation and special characters
        3. Split into words
        4. Remove empty strings
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove punctuation and special characters, keep only alphanumeric and spaces
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        
        # Split into words and remove empty strings
        words = [word for word in text.split() if word.strip()]
        
        return words
    
    def create_word_frequency_signal(self, words, vocabulary):
        """
        Convert text to numerical signal using word frequencies
        
        Mathematical Model:
        x(n) = frequency of nth word in vocabulary
        
        This creates a discrete signal where each sample represents
        the frequency of a specific word in the document.
        """
        word_counts = Counter(words)
        
        # Create signal vector based on vocabulary
        signal = np.zeros(len(vocabulary))
        vocab_list = sorted(list(vocabulary))
        
        for i, word in enumerate(vocab_list):
            signal[i] = word_counts.get(word, 0)
        
        # Normalize by document length to handle different document sizes
        if len(words) > 0:
            signal = signal / len(words)
        
        return signal
    
    def apply_discrete_fourier_transform(self, signal):
        """
        Apply Discrete Fourier Transform (DFT)
        
        Mathematical Formula:
        X(k) = Σ(n=0 to N-1) x(n) * e^(-j2πkn/N)
        
        Where:
        - X(k) = DFT coefficient at frequency k
        - x(n) = input signal sample
        - N = signal length
        - j = imaginary unit
        
        Returns magnitude spectrum |X(k)|
        """
        # Apply DFT using NumPy's FFT (efficient implementation of DFT)
        dft_coefficients = np.fft.fft(signal)
        
        # Extract magnitude spectrum (ignore phase information)
        magnitude_spectrum = np.abs(dft_coefficients)
        
        return magnitude_spectrum
    
    def load_documents(self):
        """Load all documents from the documents folder"""
        print("=" * 60)
        print("PLAGIARISM DETECTION SYSTEM USING FOURIER TRANSFORM")
        print("=" * 60)
        print(f"Loading documents from '{self.documents_folder}' folder...")
        
        if not os.path.exists(self.documents_folder):
            print(f"Error: '{self.documents_folder}' folder not found!")
            return False
        
        supported_extensions = ['.txt', '.pdf', '.docx']
        files_found = []
        
        for filename in os.listdir(self.documents_folder):
            filepath = os.path.join(self.documents_folder, filename)
            if os.path.isfile(filepath):
                file_ext = os.path.splitext(filename)[1].lower()
                if file_ext in supported_extensions:
                    files_found.append((filename, filepath, file_ext))
        
        if not files_found:
            print("No supported documents found! Please add TXT, PDF, or DOCX files.")
            return False
        
        print(f"Found {len(files_found)} supported documents:")
        
        # Read documents
        for filename, filepath, file_ext in files_found:
            print(f"  - Reading: {filename}")
            
            if file_ext == '.txt':
                text = self.read_txt_file(filepath)
            elif file_ext == '.pdf':
                text = self.read_pdf_file(filepath)
            elif file_ext == '.docx':
                text = self.read_docx_file(filepath)
            
            if text.strip():
                self.documents[filename] = text
                print(f"    ✓ Successfully loaded ({len(text)} characters)")
            else:
                print(f"    ✗ Empty or unreadable file")
        
        if len(self.documents) < 2:
            print("Error: Need at least 2 documents for plagiarism detection!")
            return False
        
        print(f"\nSuccessfully loaded {len(self.documents)} documents for analysis.")
        return True
    
    def process_documents(self):
        """Process all documents through the Fourier Transform pipeline"""
        print("\n" + "=" * 60)
        print("DOCUMENT PROCESSING PIPELINE")
        print("=" * 60)
        
        # Step 1: Preprocess all documents and build vocabulary
        print("Step 1: Text Preprocessing and Vocabulary Building")
        all_words = []
        processed_docs = {}
        
        for filename, text in self.documents.items():
            words = self.preprocess_text(text)
            processed_docs[filename] = words
            all_words.extend(words)
            print(f"  - {filename}: {len(words)} words after preprocessing")
        
        # Build global vocabulary
        self.vocabulary = set(all_words)
        print(f"  - Global vocabulary size: {len(self.vocabulary)} unique words")
        
        # Step 2: Convert to frequency signals
        print("\nStep 2: Converting Text to Word Frequency Signals")
        for filename, words in processed_docs.items():
            signal = self.create_word_frequency_signal(words, self.vocabulary)
            self.processed_signals[filename] = signal
            print(f"  - {filename}: Signal vector of length {len(signal)}")
        
        # Step 3: Apply Discrete Fourier Transform
        print("\nStep 3: Applying Discrete Fourier Transform (DFT)")
        for filename, signal in self.processed_signals.items():
            magnitude_spectrum = self.apply_discrete_fourier_transform(signal)
            self.magnitude_spectra[filename] = magnitude_spectrum
            print(f"  - {filename}: DFT magnitude spectrum computed")
        
        print("\n✓ All documents processed successfully!")
    
    def calculate_similarity_matrix(self):
        """Calculate cosine similarity between all document pairs"""
        filenames = list(self.magnitude_spectra.keys())
        n_docs = len(filenames)
        
        # Create matrix of magnitude spectra
        spectra_matrix = np.array([self.magnitude_spectra[filename] for filename in filenames])
        
        # Calculate cosine similarity matrix
        similarity_matrix = cosine_similarity(spectra_matrix)
        
        # Prepare results
        results = []
        for i in range(n_docs):
            for j in range(i + 1, n_docs):
                similarity = similarity_matrix[i][j]
                percentage = similarity * 100
                
                # Classify similarity level
                if percentage > 85:
                    classification = "HIGH PLAGIARISM"
                    status = "⚠️  ALERT"
                elif percentage >= 60:
                    classification = "MODERATE SIMILARITY"
                    status = "⚡ WARNING"
                else:
                    classification = "LOW SIMILARITY"
                    status = "✅ SAFE"
                
                results.append({
                    'doc1': filenames[i],
                    'doc2': filenames[j],
                    'similarity': percentage,
                    'classification': classification,
                    'status': status
                })
        
        return results
    
    def display_mathematical_explanation(self):
        """Display the mathematical foundation of the system"""
        print("\n" + "=" * 60)
        print("MATHEMATICAL FOUNDATION")
        print("=" * 60)
        
        print("1. TEXT TO SIGNAL CONVERSION:")
        print("   x(n) = normalized frequency of nth word in vocabulary")
        print("   Signal length = vocabulary size")
        print()
        
        print("2. DISCRETE FOURIER TRANSFORM (DFT):")
        print("   X(k) = Σ(n=0 to N-1) x(n) × e^(-j2πkn/N)")
        print("   Where:")
        print("   - X(k) = DFT coefficient at frequency k")
        print("   - x(n) = input signal sample")
        print("   - N = signal length")
        print("   - j = imaginary unit (√-1)")
        print()
        
        print("3. MAGNITUDE SPECTRUM:")
        print("   |X(k)| = √(Re(X(k))² + Im(X(k))²)")
        print("   Phase information is discarded, keeping only magnitudes")
        print()
        
        print("4. COSINE SIMILARITY:")
        print("   cos(θ) = (A · B) / (|A| × |B|)")
        print("   Where A and B are magnitude spectrum vectors")
        print()
        
        print("5. WHY FOURIER TRANSFORM WORKS FOR PLAGIARISM DETECTION:")
        print("   - Frequency domain captures word usage patterns")
        print("   - Magnitude spectrum is invariant to word order changes")
        print("   - Similar documents have similar frequency characteristics")
        print("   - Paraphrasing preserves overall word frequency patterns")
        print()
        
        print("6. PARSEVAL'S IDENTITY VALIDATION:")
        print("   Σ|x(n)|² = (1/N) × Σ|X(k)|²")
        print("   Energy is preserved between time and frequency domains")
    
    def run_analysis(self):
        """Run the complete plagiarism detection analysis"""
        # Load documents
        if not self.load_documents():
            return
        
        # Process documents through Fourier Transform pipeline
        self.process_documents()
        
        # Calculate and display similarity results
        results = self.calculate_similarity_matrix()
        
        # Display mathematical explanation
        self.display_mathematical_explanation()
        
        print("\n" + "=" * 60)
        print("ANALYSIS COMPLETE")
        print("=" * 60)
        print(f"✓ Processed {len(self.documents)} documents")
        print(f"✓ Vocabulary size: {len(self.vocabulary)} words")
        print(f"✓ Compared {len(results)} document pairs")
        print("\nThank you for using the Fourier Transform Plagiarism Detection System!")
        
        return results

def main():
    """Main function to run the plagiarism detection system"""
    detector = FourierPlagiarismDetector()
    results = detector.run_analysis()

if __name__ == "__main__":
    main()