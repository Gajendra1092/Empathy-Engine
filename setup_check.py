#!/usr/bin/env python
"""
Quick setup verification script
Helps users verify their environment is ready
"""

import sys
import subprocess

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print("✓ Python version: {}. {} (Good!)".format(version.major, version.minor))
        return True
    else:
        print("✗ Python version: {}. {} (Need 3.8+)".format(version.major, version.minor))
        return False

def check_packages():
    """Check if required packages are installed"""
    packages = ['flask', 'textblob', 'pyttsx3']
    missing = []
    
    for package in packages:
        try:
            __import__(package)
            print(f"✓ {package} is installed")
        except ImportError:
            print(f"✗ {package} is NOT installed")
            missing.append(package)
    
    return len(missing) == 0

def main():
    print("=" * 50)
    print("EMPATHY ENGINE - SETUP VERIFICATION")
    print("=" * 50)
    print()
    
    print("Checking environment...")
    print()
    
    python_ok = check_python_version()
    print()
    
    packages_ok = check_packages()
    print()
    
    if python_ok and packages_ok:
        print("=" * 50)
        print("✓ All checks passed!")
        print("=" * 50)
        print()
        print("You can now run:")
        print("  python main.py          (start web interface)")
        print("  python test_emotion.py  (test emotion detection)")
        return 0
    else:
        print("=" * 50)
        print("✗ Some checks failed")
        print("=" * 50)
        print()
        print("To fix, run:")
        print("  pip install -r requirements.txt")
        return 1

if __name__ == "__main__":
    sys.exit(main())
