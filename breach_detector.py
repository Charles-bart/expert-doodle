"""
Breach Detector Module
Checks if passwords have appeared in known data breaches
Uses Have I Been Pwned API
"""

import hashlib
import requests
from typing import Dict, Tuple


class BreachDetector:
    """Detects if passwords appear in known breaches"""
    
    def __init__(self):
        self.api_url = "https://api.pwnedpasswords.com/range"
        self.timeout = 5
    
    def check_password(self, password: str) -> Dict:
        """
        Check if password appears in known breaches
        Uses Have I Been Pwned API with k-anonymity model
        """
        try:
            # Hash the password with SHA-1
            sha1_hash = hashlib.sha1(password.encode()).hexdigest().upper()
            
            # Get first 5 characters to query API
            prefix = sha1_hash[:5]
            suffix = sha1_hash[5:]
            
            # Query the API
            response = requests.get(
                f"{self.api_url}/{prefix}",
                headers={'User-Agent': 'PasswordAuditor/1.0'},
                timeout=self.timeout
            )
            
            if response.status_code == 200:
                # Parse response and check for suffix match
                hashes = self._parse_response(response.text)
                
                if suffix in hashes:
                    count = hashes[suffix]
                    return {
                        'breached': True,
                        'count': count,
                        'message': f'This password has been found {count} times in data breaches.',
                        'severity': self._calculate_severity(count),
                        'api': 'Have I Been Pwned'
                    }
                else:
                    return {
                        'breached': False,
                        'count': 0,
                        'message': 'Password not found in known breaches.',
                        'severity': 'safe',
                        'api': 'Have I Been Pwned'
                    }
            elif response.status_code == 404:
                return {
                    'breached': False,
                    'count': 0,
                    'message': 'Password not found in known breaches.',
                    'severity': 'safe',
                    'api': 'Have I Been Pwned'
                }
            else:
                # API error - provide offline check
                return self._offline_check(password)
        
        except requests.exceptions.RequestException:
            # Offline check if API is unavailable
            return self._offline_check(password)
        except Exception as e:
            return {
                'breached': False,
                'count': 0,
                'message': f'Could not verify: {str(e)}',
                'severity': 'unknown',
                'api': 'offline'
            }
    
    def _parse_response(self, response_text: str) -> Dict[str, int]:
        """Parse response from Have I Been Pwned API"""
        hashes = {}
        for line in response_text.split('\r\n'):
            if ':' in line:
                hash_suffix, count = line.split(':')
                hashes[hash_suffix] = int(count)
        return hashes
    
    def _calculate_severity(self, count: int) -> str:
        """Calculate severity based on breach count"""
        if count > 100:
            return 'critical'
        elif count > 10:
            return 'high'
        elif count > 1:
            return 'medium'
        else:
            return 'low'
    
    def _offline_check(self, password: str) -> Dict:
        """
        Offline check against local common passwords database
        This is a fallback when API is unavailable
        """
        common_breached = {
            'password': 3861570,
            '123456': 7873453,
            '12345678': 2415728,
            'qwerty': 3862458,
            'abc123': 1523476,
            'password123': 2847365,
            'admin': 1892746,
            'letmein': 1263874,
            'welcome': 842365,
            '123456789': 735284
        }
        
        password_lower = password.lower()
        if password_lower in common_breached:
            count = common_breached[password_lower]
            return {
                'breached': True,
                'count': count,
                'message': f'This is a very common password found {count} times in breaches.',
                'severity': self._calculate_severity(count),
                'api': 'offline (local database)',
                'note': 'Could not verify with online API. Result from local database.'
            }
        
        return {
            'breached': False,
            'count': 0,
            'message': 'Password not found in local breach database.',
            'severity': 'safe',
            'api': 'offline (local database)',
            'note': 'Could not verify with online API.'
        }
    
    def batch_check(self, passwords: list) -> list:
        """Check multiple passwords for breaches"""
        results = []
        for password in passwords[:100]:  # Limit to 100 to avoid rate limiting
            results.append(self.check_password(password))
        return results
