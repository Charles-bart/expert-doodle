"""
Password Suggestions Module
Provides specific recommendations for password improvement
"""

import re


class PasswordSuggestions:
    """Generates password improvement suggestions"""
    
    def get_suggestions(self, password, strength_analysis):
        """
        Get specific suggestions for password improvement
        """
        suggestions = []
        
        analysis = strength_analysis
        length = len(password)
        
        # Length suggestions
        if length < 8:
            suggestions.append({
                'priority': 'critical',
                'category': 'length',
                'suggestion': 'Password is too short',
                'detail': f'Current: {length} characters. Use at least 12 characters for better security.',
                'action': 'Increase length to at least 12-16 characters'
            })
        elif length < 12:
            suggestions.append({
                'priority': 'high',
                'category': 'length',
                'suggestion': 'Extend password length',
                'detail': f'Current: {length} characters. Aim for 16+ characters.',
                'action': 'Add 4-8 more characters'
            })
        
        # Character type suggestions
        if not analysis['character_types']['has_lowercase']:
            suggestions.append({
                'priority': 'high',
                'category': 'characters',
                'suggestion': 'Add lowercase letters',
                'detail': 'Use a-z to increase character variety',
                'action': 'Include at least one lowercase letter'
            })
        
        if not analysis['character_types']['has_uppercase']:
            suggestions.append({
                'priority': 'high',
                'category': 'characters',
                'suggestion': 'Add uppercase letters',
                'detail': 'Use A-Z to increase character variety',
                'action': 'Include at least one uppercase letter'
            })
        
        if not analysis['character_types']['has_numbers']:
            suggestions.append({
                'priority': 'high',
                'category': 'characters',
                'suggestion': 'Add numbers',
                'detail': 'Use 0-9 to increase complexity',
                'action': 'Include at least two numbers'
            })
        
        if not analysis['character_types']['has_symbols']:
            suggestions.append({
                'priority': 'high',
                'category': 'characters',
                'suggestion': 'Add special characters',
                'detail': 'Use !@#$%^&* to significantly boost security',
                'action': 'Include at least 2-3 special characters'
            })
        
        # Pattern suggestions
        if self._has_common_substitutions(password):
            suggestions.append({
                'priority': 'medium',
                'category': 'patterns',
                'suggestion': 'Avoid common character substitutions',
                'detail': 'Substitutions like a→@ or e→3 are commonly tried in attacks',
                'action': 'Use random characters instead of predictable substitutions'
            })
        
        if self._has_dictionary_words(password):
            suggestions.append({
                'priority': 'medium',
                'category': 'patterns',
                'suggestion': 'Avoid dictionary words',
                'detail': 'Dictionary words are easily cracked with specialized tools',
                'action': 'Use random combinations or passphrases instead'
            })
        
        if self._has_personal_patterns(password):
            suggestions.append({
                'priority': 'high',
                'category': 'personal',
                'suggestion': 'Avoid personal information',
                'detail': 'Dates, names, or IDs are easily guessed',
                'action': 'Use random characters with no personal connection'
            })
        
        if self._has_repeated_patterns(password):
            suggestions.append({
                'priority': 'medium',
                'category': 'patterns',
                'suggestion': 'Avoid repeated patterns',
                'detail': 'Repeating characters or sequences reduce entropy',
                'action': 'Use more varied character distribution'
            })
        
        # Positive suggestions
        if analysis['score'] >= 70:
            suggestions.append({
                'priority': 'info',
                'category': 'positive',
                'suggestion': 'Good password strength',
                'detail': f'Your password score is {analysis["score"]}/100',
                'action': 'Consider using this as a model for other passwords'
            })
        
        if analysis['score'] >= 85:
            suggestions.append({
                'priority': 'info',
                'category': 'positive',
                'suggestion': 'Excellent security',
                'detail': f'Your password has strong resistance to attacks',
                'action': 'Maintain this password security level for all accounts'
            })
        
        # Best practices
        suggestions.append({
            'priority': 'info',
            'category': 'best_practice',
            'suggestion': 'Use a password manager',
            'detail': 'Store complex passwords securely with tools like Bitwarden or 1Password',
            'action': 'Consider using a password manager for better security'
        })
        
        suggestions.append({
            'priority': 'info',
            'category': 'best_practice',
            'suggestion': 'Use unique passwords for each account',
            'detail': 'Reusing passwords puts all accounts at risk if one service is breached',
            'action': 'Generate different passwords for each service'
        })
        
        # Sort by priority
        priority_order = {'critical': 0, 'high': 1, 'medium': 2, 'info': 3}
        suggestions.sort(key=lambda x: priority_order.get(x['priority'], 4))
        
        return suggestions
    
    def _has_common_substitutions(self, password):
        """Check for common character substitutions"""
        substitutions = ['@', '0', '1', '3', '5', '7', '4', '8']
        common_patterns = ['a@', 'e3', 'i1', 'o0', 's5', 't7', 'l1', 'b8']
        return any(pattern in password.lower() for pattern in common_patterns)
    
    def _has_dictionary_words(self, password):
        """Check for common dictionary words"""
        common_words = [
            'password', 'admin', 'welcome', 'login', 'user', 'test',
            'demo', 'guest', 'temp', 'sample', 'example', 'master',
            'secret', 'dragon', 'monkey', 'baseball', 'football',
            'sunshine', 'letmein', 'trustno1', 'qwerty', 'asdf'
        ]
        pwd_lower = password.lower()
        for word in common_words:
            if word in pwd_lower:
                return True
        return False
    
    def _has_personal_patterns(self, password):
        """Check for personal information patterns"""
        # Year patterns
        if re.search(r'(19|20)\d{2}', password):
            return True
        # Common personal patterns
        if re.search(r'\d{4}', password):  # 4-digit sequences
            return True
        if len(password) > 3 and password[:3].isalpha() and password[3:].isdigit():
            return True
        return False
    
    def _has_repeated_patterns(self, password):
        """Check for repeated character patterns"""
        # Check for character repetition
        for i in range(len(password) - 2):
            if password[i] == password[i+1] == password[i+2]:
                return True
        
        # Check for repeating subsequences
        for length in range(2, len(password) // 2):
            substring = password[:length]
            if substring in password[length:]:
                return True
        
        return False
