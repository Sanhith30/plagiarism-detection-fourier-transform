#!/usr/bin/env python3
"""
Web-based Plagiarism Detection System using Fourier Transform
Final Year Capstone Project

Author: Computer Science Student
Date: January 2026
Description: Flask web application for plagiarism detection using DFT
"""

import os
import tempfile
from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
from werkzeug.utils import secure_filename
from plagiarism_detector import FourierPlagiarismDetector
import json

app = Flask(__name__)
app.secret_key = 'plagiarism_detection_fourier_transform_2026'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Allowed file extensions
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'docx'}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Main page with upload form"""
    return render_template('index.html')

@app.route('/about')
def about():
    """About page with mathematical explanation"""
    return render_template('about.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    """Handle file upload and plagiarism detection"""
    try:
        # Check if files were uploaded
        if 'file1' not in request.files or 'file2' not in request.files:
            flash('Please select both documents for comparison', 'error')
            return redirect(url_for('index'))
        
        file1 = request.files['file1']
        file2 = request.files['file2']
        
        # Check if files are selected
        if file1.filename == '' or file2.filename == '':
            flash('Please select both documents for comparison', 'error')
            return redirect(url_for('index'))
        
        # Check file extensions
        if not (allowed_file(file1.filename) and allowed_file(file2.filename)):
            flash('Only TXT, PDF, and DOCX files are supported', 'error')
            return redirect(url_for('index'))
        
        # Create temporary directory for processing
        with tempfile.TemporaryDirectory() as temp_dir:
            # Save uploaded files
            filename1 = secure_filename(file1.filename)
            filename2 = secure_filename(file2.filename)
            
            filepath1 = os.path.join(temp_dir, filename1)
            filepath2 = os.path.join(temp_dir, filename2)
            
            file1.save(filepath1)
            file2.save(filepath2)
            
            # Initialize detector with temporary directory
            detector = FourierPlagiarismDetector(temp_dir)
            
            # Process documents
            if not detector.load_documents():
                flash('Error loading documents. Please check file formats.', 'error')
                return redirect(url_for('index'))
            
            detector.process_documents()
            results = detector.calculate_similarity_matrix()
            
            # Extract result for the two uploaded documents
            if results:
                result = results[0]  # First (and only) comparison
                similarity_percentage = result['similarity']
                classification = result['classification']
                
                # Determine status and color
                if similarity_percentage > 85:
                    status = "HIGH PLAGIARISM DETECTED"
                    status_class = "danger"
                    alert_type = "danger"
                elif similarity_percentage >= 60:
                    status = "MODERATE SIMILARITY"
                    status_class = "warning"
                    alert_type = "warning"
                else:
                    status = "LOW SIMILARITY"
                    status_class = "success"
                    alert_type = "success"
                
                # Prepare detailed analysis
                analysis_data = {
                    'file1_name': filename1,
                    'file2_name': filename2,
                    'similarity_percentage': round(similarity_percentage, 2),
                    'classification': classification,
                    'status': status,
                    'status_class': status_class,
                    'alert_type': alert_type,
                    'vocabulary_size': len(detector.vocabulary),
                    'file1_words': len(detector.preprocess_text(detector.documents[filename1])),
                    'file2_words': len(detector.preprocess_text(detector.documents[filename2]))
                }
                
                return render_template('results.html', analysis=analysis_data)
            
            else:
                flash('Error processing documents', 'error')
                return redirect(url_for('index'))
                
    except Exception as e:
        flash(f'An error occurred: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """API endpoint for programmatic access"""
    try:
        if 'file1' not in request.files or 'file2' not in request.files:
            return jsonify({'error': 'Both files are required'}), 400
        
        file1 = request.files['file1']
        file2 = request.files['file2']
        
        if not (allowed_file(file1.filename) and allowed_file(file2.filename)):
            return jsonify({'error': 'Only TXT, PDF, and DOCX files are supported'}), 400
        
        # Process files (similar to upload_files but return JSON)
        with tempfile.TemporaryDirectory() as temp_dir:
            filename1 = secure_filename(file1.filename)
            filename2 = secure_filename(file2.filename)
            
            filepath1 = os.path.join(temp_dir, filename1)
            filepath2 = os.path.join(temp_dir, filename2)
            
            file1.save(filepath1)
            file2.save(filepath2)
            
            detector = FourierPlagiarismDetector(temp_dir)
            
            if not detector.load_documents():
                return jsonify({'error': 'Error loading documents'}), 400
            
            detector.process_documents()
            results = detector.calculate_similarity_matrix()
            
            if results:
                result = results[0]
                return jsonify({
                    'similarity_percentage': round(result['similarity'], 2),
                    'classification': result['classification'],
                    'file1_name': filename1,
                    'file2_name': filename2,
                    'vocabulary_size': len(detector.vocabulary)
                })
            else:
                return jsonify({'error': 'Error processing documents'}), 500
                
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    print("=" * 60)
    print("PLAGIARISM DETECTION SYSTEM - WEB INTERFACE")
    print("=" * 60)
    print("Starting Flask web server...")
    print("Open your browser and go to: http://localhost:5000")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)