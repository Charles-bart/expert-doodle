# Personal Password Auditor 🔐

A comprehensive web-based tool for analyzing password security, generating strong passwords, and detecting compromised passwords.

## Features

### 🔍 **Password Strength Analysis**
- Evaluates password strength based on multiple criteria (length, character types, patterns)
- Scores passwords on a 0-100 scale
- Provides detailed feedback and improvement suggestions
- Uses industry-standard ZXCVBN algorithm for accurate scoring

### 📊 **Entropy Calculation**
- Calculates Shannon entropy in bits
- Estimates brute-force cracking time for different attack scenarios
- Shows resistance to offline, online, and GPU-based attacks
- Provides entropy recommendations

### 🚨 **Breach Detection**
- Checks if passwords appear in known data breaches
- Uses Have I Been Pwned API with k-anonymity model (your password stays private)
- Shows how many times a password was found in breaches
- Falls back to local database if API is unavailable

### 💡 **Password Improvement Suggestions**
- Categorized suggestions (critical, high, medium, info)
- Specific actionable recommendations
- Best practices and security guidelines
- Positive feedback for strong passwords

### 🎲 **Password Generator**
- Generates cryptographically secure random passwords
- Customizable length and character types
- Option to exclude ambiguous characters (i, l, 1, L, o, 0, O)
- Multiple generation modes (random, passphrase, memorable)

### 📋 **Batch Processing**
- Check multiple passwords at once
- Summary statistics
- Optional password hiding in results

### 📄 **Report Generation**
- Generate PDF reports of password audits
- Summary statistics and findings
- Detailed analysis for each password
- Security recommendations
- CSV export support

## Installation

### Requirements
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. **Clone the repository**
```bash
cd "Personal Password Auditor"
```

2. **Create a virtual environment** (optional but recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application

1. **Start the Flask server**
```bash
python app.py
```

2. **Open your browser**
Navigate to: `http://localhost:5000`

### Features Overview

#### **Analyze Password Tab**
1. Enter a password to analyze
2. Get comprehensive analysis including:
   - Strength score (0-100)
   - Entropy calculation
   - Breach detection
   - Specific improvement suggestions

#### **Generate Password Tab**
1. Set desired password length (4-128 characters)
2. Choose character types to include/exclude
3. Click "Generate Password"
4. Review strength and entropy
5. Copy to clipboard

#### **Batch Check Tab**
1. Enter multiple passwords (one per line)
2. Optionally hide passwords in results
3. Get summary of findings
4. View detailed results in table format

## Understanding the Results

### Strength Levels
- **Very Weak** (0-19): Easily cracked, not recommended
- **Weak** (20-39): Can be cracked relatively quickly
- **Moderate** (40-59): Reasonable security level
- **Strong** (60-79): Good security level
- **Very Strong** (80-100): Excellent security level

### Entropy Scores
- **< 30 bits**: Very Low entropy
- **30-50 bits**: Low entropy
- **50-80 bits**: Good entropy
- **80-128 bits**: Very Good entropy
- **> 128 bits**: Excellent entropy

### Breach Detection
- **Green**: Password not found in known breaches ✓
- **Red**: Password found in breaches - CHANGE IMMEDIATELY ❌

## Security Recommendations

### Best Practices

1. **Use Unique Passwords**
   - Never reuse passwords across different services
   - If one service is breached, all accounts using that password are compromised

2. **Aim for Length**
   - Use at least 12-16 characters
   - Each additional character exponentially increases security

3. **Mix Character Types**
   - Use uppercase, lowercase, numbers, and symbols
   - Increases the character pool and entropy

4. **Avoid Patterns**
   - Dictionary words (easily cracked with specialized tools)
   - Keyboard patterns (qwerty, asdf)
   - Personal information (birth dates, names, addresses)
   - Simple substitutions (a→@, e→3)

5. **Use a Password Manager**
   - Recommended: Bitwarden, 1Password, LastPass, KeePass
   - Securely store complex passwords
   - Generate strong passwords automatically
   - Synchronize across devices

6. **Enable 2FA/MFA**
   - Add two-factor authentication to important accounts
   - Types: authenticator apps (Google Authenticator, Authy), SMS, hardware keys

7. **Regular Audits**
   - Periodically check your passwords
   - Update compromised passwords immediately
   - Review password strength regularly

8. **Monitor for Breaches**
   - Subscribe to Have I Been Pwned notifications
   - Check for compromised accounts regularly
   - Update passwords found in breaches

## API Endpoints

### POST `/api/analyze`
Analyze password strength, entropy, and breach status

**Request:**
```json
{
  "password": "YourPassword123!"
}
```

**Response:**
```json
{
  "password_length": 17,
  "strength": {
    "score": 85,
    "strength": "Very Strong",
    "feedback": [],
    "meets_requirements": [...]
  },
  "entropy": {
    "entropy_bits": 98.5,
    "entropy_score": "Very Good",
    "cracking_time": {...}
  },
  "breach_detected": false,
  "breach_count": 0,
  "suggestions": [...]
}
```

### POST `/api/generate`
Generate a strong password

**Request:**
```json
{
  "length": 16,
  "include_uppercase": true,
  "include_lowercase": true,
  "include_numbers": true,
  "include_symbols": true,
  "exclude_ambiguous": false
}
```

### POST `/api/batch-check`
Check multiple passwords

**Request:**
```json
{
  "passwords": ["password1", "password2", ...],
  "hide_passwords": true
}
```

### POST `/api/generate-report`
Generate PDF report

**Request:**
```json
{
  "analyses": [...]
}
```

## File Structure

```
Personal Password Auditor/
├── app.py                    # Main Flask application
├── password_strength.py      # Password strength analyzer
├── entropy_calculator.py     # Entropy calculation module
├── breach_detector.py        # Breach detection module
├── password_suggestions.py   # Suggestion generator
├── password_generator.py     # Password generation module
├── report_generator.py       # PDF report generator
├── requirements.txt          # Python dependencies
├── templates/
│   └── index.html           # Web interface
├── static/                  # Static files (CSS, JS)
└── reports/                 # Generated reports
```

## Privacy & Security

### How It Works
1. **Local Analysis**: Most analysis is performed locally in your browser/server
2. **Have I Been Pwned API**: 
   - Only sends first 5 characters of password hash
   - Uses k-anonymity model for privacy
   - Your full password never reaches their servers

3. **Data Storage**: 
   - No passwords are logged or stored
   - Generated reports are temporary
   - Clear browser cache to remove local data

## Troubleshooting

### API Rate Limiting
If you get rate limit errors from Have I Been Pwned API:
- Wait a few minutes before trying again
- The application falls back to local database

### Port Already in Use
If port 5000 is already in use:
```bash
# Change the port in app.py
app.run(debug=True, host='127.0.0.1', port=5001)
```

### Dependencies Issues
```bash
pip install --upgrade -r requirements.txt
```

## Performance

- Single password analysis: < 1 second
- Batch check (50 passwords): 2-5 seconds
- Password generation: < 100ms
- PDF report generation: 1-3 seconds

## Browser Compatibility

- Chrome/Chromium: ✓
- Firefox: ✓
- Safari: ✓
- Edge: ✓
- Opera: ✓

## Known Limitations

1. **Batch Check Limit**: Maximum 50 passwords per request
2. **API Rate Limiting**: Have I Been Pwned allows ~100 requests/minute
3. **Local Breach Database**: Limited compared to full Have I Been Pwned database

## Contributing

To contribute improvements:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Disclaimer

This tool is provided "as-is" for educational and security purposes. While we strive for accuracy:
- Always use strong, unique passwords for all accounts
- Don't rely solely on this tool for security decisions
- Consider consulting with security professionals for sensitive systems
- Have I Been Pwned API data may not be 100% complete

## References

- [Have I Been Pwned](https://haveibeenpwned.com/)
- [ZXCVBN Password Strength Library](https://github.com/dropbox/zxcvbn)
- [NIST Password Guidelines](https://pages.nist.gov/800-63-3/sp800-63b.html)
- [Shannon Entropy](https://en.wikipedia.org/wiki/Entropy_(information_theory))

## Support

For issues, suggestions, or questions:
1. Check the troubleshooting section
2. Review the API documentation
3. Submit an issue on GitHub

## Version

**Current Version**: 1.0.0

**Last Updated**: 2024

---

**Keep your passwords secure! 🔐**
