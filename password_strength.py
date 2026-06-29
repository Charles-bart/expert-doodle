"""
Password Strength Analyzer Module
Analyzes password strength based on multiple criteria
"""

import re
import string


class PasswordStrengthAnalyzer:
    """Analyzes password strength"""
    
    def __init__(self):
        self.common_passwords = self._load_common_passwords()
    
    def _load_common_passwords(self):
        """Load common passwords for checking"""
        common_passwords = [
            'password', '123456', '12345678', 'qwerty', 'abc123',
            'monkey', '1234567', 'letmein', 'trustno1', 'dragon',
            'baseball', '111111', 'iloveyou', 'master', 'sunshine',
            'ashley', 'bailey', 'passw0rd', 'shadow', '123123',
            '654321', 'superman', 'qazwsx', 'michael', 'football',
            'welcome', 'jesus', 'ninja', 'mustang', 'password123'
        ]
        return set(pwd.lower() for pwd in common_passwords)
    
    def analyze(self, password):
        """
        Analyze password strength
        Returns a dictionary with detailed strength analysis
        """
        if not password:
            return {
                'score': 0,
                'strength': 'Very Weak',
                'feedback': ['Password is empty'],
                'meets_requirements': []
            }
        
        score = 0
        feedback = []
        meets_requirements = []
        
        # Length checks
        length = len(password)
        if length >= 8:
            score += 10
            meets_requirements.append('At least 8 characters')
        else:
            feedback.append(f'Password is too short ({length} characters). Use at least 8 characters.')
        
        if length >= 12:
            score += 10
            meets_requirements.append('At least 12 characters')
        
        if length >= 16:
            score += 10
            meets_requirements.append('At least 16 characters')
        
        # Character type checks
        has_lowercase = bool(re.search(r'[a-z]', password))
        if has_lowercase:
            score += 10
            meets_requirements.append('Contains lowercase letters')
        else:
            feedback.append('Add lowercase letters for better security')
        
        has_uppercase = bool(re.search(r'[A-Z]', password))
        if has_uppercase:
            score += 10
            meets_requirements.append('Contains uppercase letters')
        else:
            feedback.append('Add uppercase letters for better security')
        
        has_numbers = bool(re.search(r'\d', password))
        if has_numbers:
            score += 10
            meets_requirements.append('Contains numbers')
        else:
            feedback.append('Add numbers for better security')
        
        has_symbols = bool(re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password))
        if has_symbols:
            score += 15
            meets_requirements.append('Contains special characters')
        else:
            feedback.append('Add special characters (!@#$%^&*) for maximum security')
        
        # Pattern checks
        if self._has_sequential(password):
            score -= 10
            feedback.append('Avoid sequential characters (abc, 123, etc.)')
        
        if self._has_repeated_chars(password):
            score -= 10
            feedback.append('Avoid repeated characters (aaa, 111, etc.)')
        
        if self._has_keyboard_patterns(password):
            score -= 15
            feedback.append('Avoid keyboard patterns (qwerty, asdf, etc.)')
        
        # Check for common passwords
        if password.lower() in self.common_passwords:
            score = max(0, score - 50)
            feedback.append('This is a commonly used password. Choose something unique.')
        
        # Check for personal info patterns (basic check)
        if self._looks_like_personal_info(password):
            score -= 5
            feedback.append('Password might contain obvious personal information')
        
        # Calculate final score
        score = max(0, min(100, score))
        
        # Determine strength level
        if score >= 80:
            strength = 'Very Strong'
        elif score >= 60:
            strength = 'Strong'
        elif score >= 40:
            strength = 'Moderate'
        elif score >= 20:
            strength = 'Weak'
        else:
            strength = 'Very Weak'
        
        # Positive feedback
        if score >= 80:
            meets_requirements.append('Excellent password strength!')
        elif score >= 60:
            meets_requirements.append('Good password strength')
        
        return {
            'score': score,
            'strength': strength,
            'feedback': feedback,
            'meets_requirements': meets_requirements,
            'length': length,
            'character_types': {
                'has_lowercase': has_lowercase,
                'has_uppercase': has_uppercase,
                'has_numbers': has_numbers,
                'has_symbols': has_symbols
            }
        }
    
    def _has_sequential(self, password):
        """Check for sequential character patterns"""
        for i in range(len(password) - 2):
            char1, char2, char3 = ord(password[i]), ord(password[i+1]), ord(password[i+2])
            if char2 - char1 == 1 and char3 - char2 == 1:
                return True
        return False
    
    def _has_repeated_chars(self, password):
        """Check for repeated characters"""
        for i in range(len(password) - 2):
            if password[i] == password[i+1] == password[i+2]:
                return True
        return False
    
    def _has_keyboard_patterns(self, password):
        """Check for keyboard patterns"""
        keyboard_patterns = [
            'qwerty', 'asdf', 'zxcv', 'qazwsx', 'qweasd',
            'qwertyuiop', 'asdfghjkl', 'zxcvbnm',
            '12345', '123456', '12345678', '0987654321'
        ]
        pwd_lower = password.lower()
        return any(pattern in pwd_lower for pattern in keyboard_patterns)
    
    def _looks_like_personal_info(self, password):
        """Basic check for obvious personal information"""
        # Check for obvious date patterns (years)
        if re.search(r'(19|20)\d{2}', password):
            return True
        # Check for month/day patterns
        if re.search(r'(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])', password):
            return True
        return False
