"""
Test module for Personal Password Auditor
Run tests with: python -m pytest test_password_auditor.py -v
"""

import pytest
from password_strength import PasswordStrengthAnalyzer
from entropy_calculator import EntropyCalculator
from breach_detector import BreachDetector
from password_suggestions import PasswordSuggestions
from password_generator import PasswordGenerator


class TestPasswordStrengthAnalyzer:
    """Test password strength analyzer"""
    
    def setup_method(self):
        self.analyzer = PasswordStrengthAnalyzer()
    
    def test_empty_password(self):
        result = self.analyzer.analyze('')
        assert result['score'] == 0
        assert result['strength'] == 'Very Weak'
    
    def test_short_password(self):
        result = self.analyzer.analyze('short')
        assert result['score'] < 40
    
    def test_strong_password(self):
        result = self.analyzer.analyze('MyStr0ng!P@ssw0rd123')
        assert result['score'] >= 70
    
    def test_common_password(self):
        result = self.analyzer.analyze('password')
        assert result['score'] < 30


class TestEntropyCalculator:
    """Test entropy calculator"""
    
    def setup_method(self):
        self.entropy_calc = EntropyCalculator()
    
    def test_empty_password_entropy(self):
        result = self.entropy_calc.calculate('')
        assert result['entropy_bits'] == 0
    
    def test_entropy_calculation(self):
        result = self.entropy_calc.calculate('MyPassword123!')
        assert result['entropy_bits'] > 0
        assert 'cracking_time' in result
    
    def test_entropy_score(self):
        result = self.entropy_calc.calculate('VeryLongPasswordWith123Special!Chars')
        assert result['entropy_score'] == 'Excellent'


class TestPasswordGenerator:
    """Test password generator"""
    
    def setup_method(self):
        self.generator = PasswordGenerator()
    
    def test_generate_default(self):
        password = self.generator.generate()
        assert len(password) == 16
        assert any(c.isupper() for c in password)
        assert any(c.islower() for c in password)
        assert any(c.isdigit() for c in password)
    
    def test_generate_custom_length(self):
        password = self.generator.generate(length=20)
        assert len(password) == 20
    
    def test_generate_lowercase_only(self):
        password = self.generator.generate(
            length=10,
            include_lowercase=True,
            include_uppercase=False,
            include_numbers=False,
            include_symbols=False
        )
        assert len(password) == 10
        assert all(c.islower() for c in password)
    
    def test_passphrase_generation(self):
        passphrase = self.generator.generate_passphrase()
        assert '-' in passphrase
        assert len(passphrase) > 10


class TestPasswordSuggestions:
    """Test password suggestions"""
    
    def setup_method(self):
        self.suggester = PasswordSuggestions()
        self.analyzer = PasswordStrengthAnalyzer()
    
    def test_suggestions_weak_password(self):
        password = 'weak'
        analysis = self.analyzer.analyze(password)
        suggestions = self.suggester.get_suggestions(password, analysis)
        assert len(suggestions) > 0
    
    def test_suggestions_strong_password(self):
        password = 'MyStr0ng!P@ssw0rd123'
        analysis = self.analyzer.analyze(password)
        suggestions = self.suggester.get_suggestions(password, analysis)
        assert any(s['priority'] == 'info' for s in suggestions)


class TestBreachDetector:
    """Test breach detector"""
    
    def setup_method(self):
        self.detector = BreachDetector()
    
    def test_offline_check_common_password(self):
        result = self.detector._offline_check('password')
        assert result['breached'] == True
    
    def test_offline_check_uncommon_password(self):
        result = self.detector._offline_check('MyRarePassword123!')
        assert result['breached'] == False


def test_integration():
    """Integration test"""
    password = "TestPassword123!"
    
    analyzer = PasswordStrengthAnalyzer()
    entropy_calc = EntropyCalculator()
    detector = BreachDetector()
    suggester = PasswordSuggestions()
    
    strength = analyzer.analyze(password)
    entropy = entropy_calc.calculate(password)
    breach = detector._offline_check(password)
    suggestions = suggester.get_suggestions(password, strength)
    
    assert strength['score'] > 0
    assert entropy['entropy_bits'] > 0
    assert 'breached' in breach
    assert len(suggestions) > 0


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
