#!/usr/bin/env python3
"""
Installation script for Plagiarism Detection System
Checks dependencies and sets up the environment
"""

import subprocess
import sys
import os

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    else:
        print(f"✅ Python version: {sys.version.split()[0]} (Compatible)")
        return True

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Error installing packages")
        return False

def check_directories():
    """Check and create necessary directories"""
    print("\n📁 Checking directories...")
    
    directories = ['documents', 'templates', 'static']
    for directory in directories:
        if os.path.exists(directory):
            print(f"✅ {directory}/ directory exists")
        else:
            os.makedirs(directory)
            print(f"✅ Created {directory}/ directory")
    
    return True

def check_sample_documents():
    """Check if sample documents exist"""
    print("\n📄 Checking sample documents...")
    
    sample_files = ['sample1.txt', 'sample2.txt', 'sample3.txt']
    existing_files = []
    
    for filename in sample_files:
        filepath = os.path.join('documents', filename)
        if os.path.exists(filepath):
            existing_files.append(filename)
    
    if existing_files:
        print(f"✅ Found {len(existing_files)} sample documents: {', '.join(existing_files)}")
    else:
        print("⚠️  No sample documents found in documents/ folder")
        print("   You can add your own TXT, PDF, or DOCX files for testing")
    
    return True

def main():
    """Main installation function"""
    print("=" * 60)
    print("PLAGIARISM DETECTION SYSTEM - INSTALLATION")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Install requirements
    if not install_requirements():
        return False
    
    # Check directories
    if not check_directories():
        return False
    
    # Check sample documents
    check_sample_documents()
    
    print("\n" + "=" * 60)
    print("🎉 INSTALLATION COMPLETE!")
    print("=" * 60)
    print("Next steps:")
    print("1. Run the web interface: python app.py")
    print("2. Open your browser: http://localhost:5000")
    print("3. Upload two documents for plagiarism analysis")
    print("\nAlternatively:")
    print("- Run CLI demo: python demo.py")
    print("- Run CLI version: python plagiarism_detector.py")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)