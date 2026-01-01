# Plagiarism Detection System using Fourier Transform

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Academic](https://img.shields.io/badge/Project-Final%20Year%20Capstone-red.svg)](PROJECT_REPORT.md)
[![Math](https://img.shields.io/badge/Algorithm-Fourier%20Transform-purple.svg)](templates/about.html)

🎓 **Final Year Capstone Project** | 🔬 **Mathematical Approach** | 🌐 **Web Interface**

## Project Overview
A mathematical approach to plagiarism detection using Discrete Fourier Transform (DFT) to analyze document similarity in the frequency domain. This system converts text documents into numerical signals based on word frequencies and applies DFT to extract magnitude spectra for similarity comparison.

## Key Features
- **Web Interface**: Easy-to-use web application for document upload and analysis
- **Multiple Formats**: Supports PDF, DOCX, and TXT files
- **Mathematical Foundation**: Uses Fourier Transform for robust plagiarism detection
- **Real-time Analysis**: Instant similarity results with detailed explanations
- **Academic Grade**: Suitable for university submission with complete documentation

## Quick Start

### Method 1: Web Interface (Recommended)
1. Install dependencies: `pip install -r requirements.txt`
2. Run the web application: `python app.py`
3. Open your browser and go to: `http://localhost:5000`
4. Upload two documents and get instant results

### Method 2: Command Line Interface
1. Install dependencies: `pip install -r requirements.txt`
2. Place documents in the `documents/` folder
3. Run: `python plagiarism_detector.py`
4. View results in console output

## Screenshots

### Web Interface
![Upload Interface](https://via.placeholder.com/800x400/007bff/ffffff?text=Upload+Interface+-+Drag+%26+Drop+Documents)
*Upload page with drag-and-drop interface for document comparison*

![Results Analysis](https://via.placeholder.com/800x400/28a745/ffffff?text=Results+Page+-+Similarity+Analysis+%26+Visualization)
*Results page showing similarity percentage, classification, and mathematical explanation*

![Mathematical Foundation](https://via.placeholder.com/800x400/6f42c1/ffffff?text=About+Page+-+Mathematical+Theory+%26+Algorithms)
*About page with complete mathematical foundation and algorithm explanation*

## Project Structure
```
plagiarism-detection-fourier/
├── app.py                      # Flask web application
├── plagiarism_detector.py      # Core detection algorithm
├── requirements.txt            # Dependencies
├── templates/                  # Web interface templates
│   ├── base.html
│   ├── index.html
│   ├── results.html
│   └── about.html
├── static/                     # Static files (CSS, JS)
├── documents/                  # Sample documents folder
│   ├── sample1.txt
│   ├── sample2.txt
│   └── sample3.txt
├── README.md                   # This file
├── PROJECT_REPORT.md           # Complete academic report
└── VIVA_PREPARATION.md         # Viva questions and answers
```

## Web Interface Features

### Upload Page
- Drag-and-drop file upload
- Support for TXT, PDF, and DOCX files
- Real-time file validation
- Mathematical foundation explanation

### Results Page
- Similarity percentage with visual indicator
- Detailed analysis breakdown
- Mathematical process explanation
- Classification thresholds
- Interpretation guidelines

### About Page
- Complete mathematical foundation
- Step-by-step algorithm explanation
- Comparison with traditional methods
- Academic project information

## Mathematical Foundation
The system models text as discrete signals using word frequency vectors, applies DFT to transform into frequency domain, and uses cosine similarity on magnitude spectra to detect plagiarism patterns that survive paraphrasing.

## Classification Thresholds
- **High Plagiarism**: > 85%
- **Moderate Similarity**: 60-85%
- **Low Similarity**: < 60%

## API Access
The system also provides a REST API endpoint:
```
POST /api/analyze
Content-Type: multipart/form-data
Parameters: file1, file2
```

## Academic Documentation
- `PROJECT_REPORT.md`: Complete university-grade project report
- `VIVA_PREPARATION.md`: Viva questions, answers, and presentation guide
- Mathematical explanations and theoretical foundations
- Comparison with existing methods and future scope