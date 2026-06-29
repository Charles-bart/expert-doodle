"""
Installation Verification Script
Run this to verify that all components are properly installed and working
"""

import sys
import os


def check_python_version():
    """Check Python version"""
    print("=" * 60)
    print("CHECKING PYTHON VERSION")
    print("=" * 60)
    
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ ERROR: Python 3.8 or higher is required!")
        return False
    
    print("✓ Python version is compatible")
    return True


def check_dependencies():
    """Check all required dependencies"""
    print("\n" + "=" * 60)
    print("CHECKING DEPENDENCIES")
    print("=" * 60)
    
    required_packages = {
        'flask': 'Flask',
        'flask_cors': 'Flask-CORS',
        'requests': 'requests',
        'reportlab': 'reportlab',
        'zxcvbn': 'zxcvbn',
        'dotenv': 'python-dotenv'
    }
    
    all_installed = True
    for package, display_name in required_packages.items():
        try:
            __import__(package)
            print(f"✓ {display_name} is installed")
        except ImportError:
            print(f"❌ {display_name} is NOT installed")
            all_installed = False
    
    return all_installed


def check_modules():
    """Check all project modules"""
    print("\n" + "=" * 60)
    print("CHECKING PROJECT MODULES")
    print("=" * 60)
    
    modules = [
        'password_strength',
        'entropy_calculator',
        'breach_detector',
        'password_suggestions',
        'password_generator',
        'report_generator',
        'config'
    ]
    
    all_modules_ok = True
    for module in modules:
        try:
            __import__(module)
            print(f"✓ {module}.py is accessible")
        except ImportError as e:
            print(f"❌ {module}.py has issues: {e}")
            all_modules_ok = False
    
    return all_modules_ok


def check_directories():
    """Check required directories"""
    print("\n" + "=" * 60)
    print("CHECKING DIRECTORIES")
    print("=" * 60)
    
    directories = {
        'templates': 'templates/',
        'static': 'static/',
        'reports': 'reports/'
    }
    
    all_dirs_ok = True
    for dir_name, dir_path in directories.items():
        if os.path.isdir(dir_path):
            print(f"✓ {dir_name}/ directory exists")
        else:
            print(f"❌ {dir_name}/ directory NOT found")
            all_dirs_ok = False
    
    return all_dirs_ok


def check_templates():
    """Check template files"""
    print("\n" + "=" * 60)
    print("CHECKING TEMPLATE FILES")
    print("=" * 60)
    
    templates = {
        'templates/index.html': 'Main web interface'
    }
    
    all_templates_ok = True
    for file_path, description in templates.items():
        if os.path.isfile(file_path):
            file_size = os.path.getsize(file_path)
            print(f"✓ {description} ({file_path}) - {file_size} bytes")
        else:
            print(f"❌ {description} ({file_path}) NOT found")
            all_templates_ok = False
    
    return all_templates_ok


def test_imports():
    """Test importing main modules"""
    print("\n" + "=" * 60)
    print("TESTING MODULE IMPORTS")
    print("=" * 60)
    
    try:
        from password_strength import PasswordStrengthAnalyzer
        print("✓ PasswordStrengthAnalyzer imported successfully")
        
        from entropy_calculator import EntropyCalculator
        print("✓ EntropyCalculator imported successfully")
        
        from breach_detector import BreachDetector
        print("✓ BreachDetector imported successfully")
        
        from password_suggestions import PasswordSuggestions
        print("✓ PasswordSuggestions imported successfully")
        
        from password_generator import PasswordGenerator
        print("✓ PasswordGenerator imported successfully")
        
        from report_generator import ReportGenerator
        print("✓ ReportGenerator imported successfully")
        
        return True
    
    except Exception as e:
        print(f"❌ Import error: {e}")
        return False


def test_functionality():
    """Test basic functionality"""
    print("\n" + "=" * 60)
    print("TESTING FUNCTIONALITY")
    print("=" * 60)
    
    try:
        # Test strength analyzer
        from password_strength import PasswordStrengthAnalyzer
        analyzer = PasswordStrengthAnalyzer()
        result = analyzer.analyze("TestPassword123!")
        assert result['score'] > 0
        print("✓ Password strength analysis works")
        
        # Test entropy calculator
        from entropy_calculator import EntropyCalculator
        entropy_calc = EntropyCalculator()
        result = entropy_calc.calculate("TestPassword123!")
        assert result['entropy_bits'] > 0
        print("✓ Entropy calculation works")
        
        # Test breach detector
        from breach_detector import BreachDetector
        detector = BreachDetector()
        result = detector._offline_check("TestPassword123!")
        assert 'breached' in result
        print("✓ Breach detection works")
        
        # Test suggestions
        from password_suggestions import PasswordSuggestions
        suggester = PasswordSuggestions()
        from password_strength import PasswordStrengthAnalyzer
        analyzer = PasswordStrengthAnalyzer()
        strength_data = analyzer.analyze("weak")
        suggestions = suggester.get_suggestions("weak", strength_data)
        assert len(suggestions) > 0
        print("✓ Password suggestions work")
        
        # Test password generator
        from password_generator import PasswordGenerator
        generator = PasswordGenerator()
        password = generator.generate()
        assert len(password) == 16
        print("✓ Password generation works")
        
        return True
    
    except Exception as e:
        print(f"❌ Functionality test error: {e}")
        return False


def main():
    """Run all checks"""
    print("\n" + "🔐 PERSONAL PASSWORD AUDITOR - INSTALLATION VERIFICATION" + "\n")
    
    results = {
        'Python Version': check_python_version(),
        'Dependencies': check_dependencies(),
        'Modules': check_modules(),
        'Directories': check_directories(),
        'Templates': check_templates(),
        'Imports': test_imports(),
        'Functionality': test_functionality()
    }
    
    # Summary
    print("\n" + "=" * 60)
    print("VERIFICATION SUMMARY")
    print("=" * 60)
    
    all_passed = True
    for check_name, result in results.items():
        status = "✓ PASS" if result else "❌ FAIL"
        print(f"{check_name}: {status}")
        if not result:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("\n✓ ALL CHECKS PASSED! The application is ready to run.")
        print("\nRun the application with:")
        print("  python app.py")
        print("\nThen open your browser to:")
        print("  http://localhost:5000")
        return 0
    else:
        print("\n❌ SOME CHECKS FAILED! Please fix the issues above.")
        print("\nCommon solutions:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Ensure you're in the correct directory")
        print("3. Check that Python 3.8+ is installed")
        print("4. Check internet connection (for dependency downloads)")
        return 1


if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)
