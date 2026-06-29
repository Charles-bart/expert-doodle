# Quick Start Guide - Personal Password Auditor

## 5-Minute Setup

### 1. Install Python (if not already installed)
- Download from: https://www.python.org/downloads/
- Ensure Python 3.8+ is installed
- Add Python to PATH during installation

### 2. Install Dependencies
```bash
cd "Personal Password Auditor"
pip install -r requirements.txt
```

### 3. Run the Application
```bash
python app.py
```

### 4. Open in Browser
- Navigate to: `http://localhost:5000`
- The web interface will load automatically

## What Can You Do?

### 🔍 Analyze Any Password
1. Go to "Analyze Password" tab
2. Enter a password
3. Get instant results including:
   - Strength score (0-100)
   - Entropy calculation
   - Breach detection
   - Improvement suggestions

### 🎲 Generate Strong Passwords
1. Go to "Generate Password" tab
2. Set your preferences (length, character types)
3. Click "Generate Password"
4. Copy the generated password
5. It's automatically analyzed for security

### ✅ Check Multiple Passwords
1. Go to "Batch Check" tab
2. Enter passwords (one per line)
3. Get summary of all passwords
4. See which ones are weak or breached

## Important Features Explained

### Strength Score
- **0-19**: Very Weak ❌
- **20-39**: Weak ⚠️
- **40-59**: Moderate ✓
- **60-79**: Strong ✅
- **80-100**: Very Strong ⭐

### Entropy
- Higher entropy = More secure
- Measured in bits
- 128+ bits = Excellent security
- Shows estimated cracking time

### Breach Detection
- Checks if password appeared in data breaches
- Uses Have I Been Pwned database
- Your password stays private (only hash sent)
- Get warned if password is compromised

### Suggestions
- Prioritized by severity (critical, high, medium, info)
- Specific actions to improve security
- Best practices and recommendations

## Tips for Strong Passwords

✅ **DO:**
- Use 16+ characters for critical accounts
- Mix uppercase, lowercase, numbers, symbols
- Use unique passwords for each service
- Use a password manager to store them

❌ **DON'T:**
- Use dictionary words
- Use personal information (birthdate, name)
- Use keyboard patterns (qwerty, asdf)
- Reuse passwords across services

## Example Passwords

### ❌ Weak (Don't Use)
- `password`
- `123456`
- `qwerty`
- `admin123`

### ✓ Moderate
- `MyPassword2024`
- `Welcome@Home123`
- `Coffee-Dawn-42`

### ⭐ Strong (Use These)
- `MyRareCoffee#2024$Special!@456`
- `BlueMountain-Jazz*Forest&Keys!89`
- `Quantum@Physics#Entropy$Dreams-2024!`

## Common Issues & Solutions

### Issue: "Port 5000 already in use"
**Solution:** Modify port in `app.py`
```python
app.run(debug=True, host='127.0.0.1', port=5001)
```

### Issue: "Module not found" error
**Solution:** Reinstall dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Issue: "Have I Been Pwned API error"
**Solution:** Application falls back to local database
- Don't worry, offline checking still works
- Try again after a few minutes

## Need More Help?

1. **Check README.md** for detailed documentation
2. **Read Security Recommendations** in the About tab
3. **Test with Example Passwords** to understand features
4. **Review Test File** (`test_password_auditor.py`) for more examples

## Next Steps

1. ✓ Generate a strong password for your most important account
2. ✓ Check your current passwords
3. ✓ Update weak or breached passwords
4. ✓ Set up a password manager
5. ✓ Enable 2-factor authentication

---

**You're all set! Start auditing your passwords! 🔐**
