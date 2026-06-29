"""
Entropy Calculator Module
Calculates password entropy and resistance to brute force attacks
"""

import math
import string


class EntropyCalculator:
    """Calculates password entropy"""
    
    def calculate(self, password):
        """
        Calculate password entropy in bits
        Entropy = log2(charset^length)
        """
        if not password:
            return {
                'entropy_bits': 0,
                'entropy_score': 'Very Low',
                'possible_combinations': 0,
                'cracking_time': {},
                'pool_size': 0,
                'pool_description': 'Empty password'
            }
        
        length = len(password)
        charset_size = self._calculate_charset_size(password)
        
        # Calculate entropy in bits
        entropy_bits = length * math.log2(charset_size) if charset_size > 0 else 0
        
        # Possible combinations
        possible_combinations = charset_size ** length
        
        # Entropy score
        if entropy_bits >= 128:
            entropy_score = 'Excellent'
        elif entropy_bits >= 80:
            entropy_score = 'Very Good'
        elif entropy_bits >= 50:
            entropy_score = 'Good'
        elif entropy_bits >= 30:
            entropy_score = 'Fair'
        elif entropy_bits >= 15:
            entropy_score = 'Low'
        else:
            entropy_score = 'Very Low'
        
        # Calculate cracking times (assuming 1 billion guesses per second)
        cracking_times = self._calculate_cracking_times(entropy_bits)
        
        return {
            'entropy_bits': round(entropy_bits, 2),
            'entropy_score': entropy_score,
            'possible_combinations': f'{possible_combinations:.2e}',
            'cracking_time': cracking_times,
            'pool_size': charset_size,
            'pool_description': self._describe_charset(password),
            'length': length,
            'recommendations': self._get_recommendations(entropy_bits)
        }
    
    def _calculate_charset_size(self, password):
        """Calculate the size of character pool used in password"""
        size = 0
        
        # Check for lowercase letters
        if any(c in string.ascii_lowercase for c in password):
            size += 26
        
        # Check for uppercase letters
        if any(c in string.ascii_uppercase for c in password):
            size += 26
        
        # Check for digits
        if any(c in string.digits for c in password):
            size += 10
        
        # Check for special characters
        special_chars = '!@#$%^&*()_+-=[]{};\':\",./<>?\\|`~'
        if any(c in special_chars for c in password):
            size += 32
        
        # Check for extended ASCII or Unicode
        if any(ord(c) > 127 for c in password):
            size += 128
        
        return size
    
    def _calculate_cracking_times(self, entropy_bits):
        """Calculate estimated time to crack password"""
        # Assumptions:
        # - 1 billion guesses per second (typical for online attack)
        # - Average found in 50% of time
        guesses_per_second = 1e9
        
        # Total possible combinations
        total_combinations = 2 ** entropy_bits
        
        # Average guesses needed (50% of total)
        avg_guesses = total_combinations / 2
        
        # Time in seconds
        seconds = avg_guesses / guesses_per_second
        
        # Convert to readable format
        times = {
            'online_attack': self._format_time(seconds),
            'offline_attack': self._format_time(seconds / 1000),  # 1000x faster
            'gpu_attack': self._format_time(seconds / 10000),     # 10000x faster
            'seconds': seconds
        }
        
        return times
    
    def _format_time(self, seconds):
        """Format seconds into human readable time"""
        if seconds < 1:
            return f'{seconds:.2e} seconds'
        elif seconds < 60:
            return f'{seconds:.2f} seconds'
        elif seconds < 3600:
            minutes = seconds / 60
            return f'{minutes:.2f} minutes'
        elif seconds < 86400:
            hours = seconds / 3600
            return f'{hours:.2f} hours'
        elif seconds < 31536000:
            days = seconds / 86400
            return f'{days:.2f} days'
        elif seconds < 31536000 * 100:
            years = seconds / 31536000
            return f'{years:.2f} years'
        else:
            return 'Centuries'
    
    def _describe_charset(self, password):
        """Describe the character set used"""
        has_lower = any(c in string.ascii_lowercase for c in password)
        has_upper = any(c in string.ascii_uppercase for c in password)
        has_digits = any(c in string.digits for c in password)
        has_special = any(c in '!@#$%^&*()_+-=[]{};\':\",./<>?\\|`~' for c in password)
        has_unicode = any(ord(c) > 127 for c in password)
        
        parts = []
        if has_lower:
            parts.append('lowercase')
        if has_upper:
            parts.append('uppercase')
        if has_digits:
            parts.append('digits')
        if has_special:
            parts.append('special characters')
        if has_unicode:
            parts.append('unicode characters')
        
        return ', '.join(parts) if parts else 'limited character set'
    
    def _get_recommendations(self, entropy_bits):
        """Get entropy-based recommendations"""
        recommendations = []
        
        if entropy_bits < 50:
            recommendations.append('Password entropy is low. Increase length or add more character types.')
        elif entropy_bits < 80:
            recommendations.append('Consider increasing password length or complexity for better security.')
        elif entropy_bits < 128:
            recommendations.append('Good entropy level. Consider 128+ bits for maximum security.')
        else:
            recommendations.append('Excellent entropy! This password has very strong resistance to brute force attacks.')
        
        return recommendations
