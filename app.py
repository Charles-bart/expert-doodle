"""
Personal Password Auditor
A comprehensive tool for password strength analysis, breach detection, and security recommendations
"""

import os
import math
import string
import random
import requests
import hashlib
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from zxcvbn import zxcvbn

app = Flask(__name__)
CORS(app)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Initialize modules
from password_strength import PasswordStrengthAnalyzer
from entropy_calculator import EntropyCalculator
from breach_detector import BreachDetector
from password_suggestions import PasswordSuggestions
from password_generator import PasswordGenerator
from report_generator import ReportGenerator

# Initialize analyzers
strength_analyzer = PasswordStrengthAnalyzer()
entropy_calc = EntropyCalculator()
breach_detector = BreachDetector()
suggestions = PasswordSuggestions()
generator = PasswordGenerator()
report_gen = ReportGenerator()


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/api/analyze', methods=['POST'])
def analyze_password():
    """Analyze password strength, entropy, and provide suggestions"""
    try:
        data = request.get_json()
        password = data.get('password', '')
        
        if not password:
            return jsonify({'error': 'Password is required'}), 400
        
        # Perform comprehensive analysis
        strength_data = strength_analyzer.analyze(password)
        entropy_data = entropy_calc.calculate(password)
        suggestions_data = suggestions.get_suggestions(password, strength_data)
        breach_data = breach_detector.check_password(password)
        
        # Calculate zxcvbn score
        zxcvbn_result = zxcvbn(password)
        
        result = {
            'password_length': len(password),
            'strength': strength_data,
            'entropy': entropy_data,
            'suggestions': suggestions_data,
            'breach_detected': breach_data['breached'],
            'breach_count': breach_data['count'],
            'zxcvbn_score': zxcvbn_result['score'],
            'zxcvbn_feedback': zxcvbn_result['feedback'],
            'cracking_time': zxcvbn_result['crack_times_display'],
            'timestamp': datetime.now().isoformat()
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/generate', methods=['POST'])
def generate_password():
    """Generate a strong password based on criteria"""
    try:
        data = request.get_json()
        length = data.get('length', 16)
        include_uppercase = data.get('include_uppercase', True)
        include_lowercase = data.get('include_lowercase', True)
        include_numbers = data.get('include_numbers', True)
        include_symbols = data.get('include_symbols', True)
        exclude_ambiguous = data.get('exclude_ambiguous', False)
        
        password = generator.generate(
            length=length,
            include_uppercase=include_uppercase,
            include_lowercase=include_lowercase,
            include_numbers=include_numbers,
            include_symbols=include_symbols,
            exclude_ambiguous=exclude_ambiguous
        )
        
        # Analyze the generated password
        strength_data = strength_analyzer.analyze(password)
        entropy_data = entropy_calc.calculate(password)
        
        return jsonify({
            'password': password,
            'strength': strength_data,
            'entropy': entropy_data,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/batch-check', methods=['POST'])
def batch_check():
    """Check multiple passwords at once"""
    try:
        data = request.get_json()
        passwords = data.get('passwords', [])
        
        if not passwords:
            return jsonify({'error': 'Password list is required'}), 400
        
        results = []
        for pwd in passwords[:50]:  # Limit to 50 passwords per request
            strength_data = strength_analyzer.analyze(pwd)
            entropy_data = entropy_calc.calculate(pwd)
            breach_data = breach_detector.check_password(pwd)
            
            results.append({
                'password': pwd if not data.get('hide_passwords', True) else '***',
                'strength_score': strength_data['score'],
                'entropy_bits': entropy_data['entropy_bits'],
                'breached': breach_data['breached'],
                'breach_count': breach_data['count']
            })
        
        return jsonify({'results': results, 'total_checked': len(results)})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/generate-report', methods=['POST'])
def generate_report():
    """Generate a PDF report of password audit"""
    try:
        data = request.get_json()
        analyses = data.get('analyses', [])
        
        if not analyses:
            return jsonify({'error': 'No analysis data provided'}), 400
        
        report_path = report_gen.generate_pdf_report(analyses)
        
        return send_file(
            report_path,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=f"password_audit_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        )
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    os.makedirs('reports', exist_ok=True)
    
    # Run the Flask app
    app.run(debug=True, host='127.0.0.1', port=5000)
