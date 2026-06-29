"""
Configuration file for Personal Password Auditor
"""

import os

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-change-in-production'
    DEBUG = False
    TESTING = False
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    
    # API Configuration
    HIBP_API_TIMEOUT = 5
    HIBP_API_ENABLED = True
    
    # Report Configuration
    REPORTS_DIR = os.path.join(os.path.dirname(__file__), 'reports')
    REPORTS_CLEANUP_DAYS = 7
    
    # Password Requirements
    MIN_PASSWORD_LENGTH = 8
    RECOMMENDED_PASSWORD_LENGTH = 16
    
    # Batch Processing
    MAX_BATCH_SIZE = 50
    
    # Security
    CORS_ORIGINS = ['localhost', '127.0.0.1']


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    CORS_ORIGINS = []  # Configure CORS properly for production


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    HIBP_API_ENABLED = False


def get_config():
    """Get configuration based on environment"""
    env = os.environ.get('FLASK_ENV', 'development').lower()
    
    config_map = {
        'development': DevelopmentConfig,
        'production': ProductionConfig,
        'testing': TestingConfig
    }
    
    return config_map.get(env, DevelopmentConfig)
