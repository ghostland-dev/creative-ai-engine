"""
Configuration du Modèle d'IA Créative
====================================

Fichier de configuration centralisé pour le système d'IA créative.
"""

import os
import secrets
from typing import Dict, Any

class Config:
    """Configuration de base"""
    
    # Configuration générale
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # Configuration de l'API
    API_HOST = os.getenv('API_HOST', '0.0.0.0')
    API_PORT = int(os.getenv('API_PORT', '5000'))
    API_DEBUG = os.getenv('API_DEBUG', 'True').lower() == 'true'
    
    # Configuration des modèles d'IA
    DEVICE = os.getenv('DEVICE', 'auto')  # auto, cpu, cuda
    MODEL_PRECISION = os.getenv('MODEL_PRECISION', 'float32')
    MAX_MEMORY_SIZE = int(os.getenv('MAX_MEMORY_SIZE', '10000'))
    
    # Configuration de la créativité
    CREATIVITY_THRESHOLD = float(os.getenv('CREATIVITY_THRESHOLD', '0.7'))
    NOVELTY_WEIGHT = float(os.getenv('NOVELTY_WEIGHT', '0.4'))
    FEASIBILITY_WEIGHT = float(os.getenv('FEASIBILITY_WEIGHT', '0.3'))
    IMPACT_WEIGHT = float(os.getenv('IMPACT_WEIGHT', '0.3'))
    
    # Configuration de l'apprentissage
    LEARNING_RATE = float(os.getenv('LEARNING_RATE', '0.001'))
    BATCH_SIZE = int(os.getenv('BATCH_SIZE', '32'))
    EPOCHS = int(os.getenv('EPOCHS', '100'))
    
    # Configuration de la génération
    MAX_IDEAS_PER_REQUEST = int(os.getenv('MAX_IDEAS_PER_REQUEST', '20'))
    MAX_ARTWORKS_PER_REQUEST = int(os.getenv('MAX_ARTWORKS_PER_REQUEST', '10'))
    MAX_CONCEPTS_PER_REQUEST = int(os.getenv('MAX_CONCEPTS_PER_REQUEST', '10'))
    
    # Configuration de la base de données
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///creative_ai.db')
    
    # Configuration des modèles externes
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    HUGGINGFACE_API_KEY = os.getenv('HUGGINGFACE_API_KEY', '')
    
    # Configuration de la sécurité
    SECRET_KEY = os.getenv('SECRET_KEY') or secrets.token_hex(32)
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '*').split(',')
    
    # Configuration du cache
    CACHE_TYPE = os.getenv('CACHE_TYPE', 'simple')
    CACHE_DEFAULT_TIMEOUT = int(os.getenv('CACHE_DEFAULT_TIMEOUT', '300'))
    
    # Configuration des logs
    LOG_FILE = os.getenv('LOG_FILE', 'logs/creative_ai.log')
    LOG_MAX_SIZE = os.getenv('LOG_MAX_SIZE', '10MB')
    LOG_BACKUP_COUNT = int(os.getenv('LOG_BACKUP_COUNT', '5'))
    
    @classmethod
    def get_device(cls) -> str:
        """Détermine le device optimal"""
        if cls.DEVICE == 'auto':
            try:
                import torch
                return 'cuda' if torch.cuda.is_available() else 'cpu'
            except ImportError:
                return 'cpu'
        return cls.DEVICE
    
    @classmethod
    def get_model_config(cls) -> Dict[str, Any]:
        """Retourne la configuration des modèles"""
        return {
            'device': cls.get_device(),
            'precision': cls.MODEL_PRECISION,
            'max_memory_size': cls.MAX_MEMORY_SIZE,
            'learning_rate': cls.LEARNING_RATE,
            'batch_size': cls.BATCH_SIZE,
            'epochs': cls.EPOCHS
        }
    
    @classmethod
    def get_creativity_config(cls) -> Dict[str, float]:
        """Retourne la configuration de créativité"""
        return {
            'creativity_threshold': cls.CREATIVITY_THRESHOLD,
            'novelty_weight': cls.NOVELTY_WEIGHT,
            'feasibility_weight': cls.FEASIBILITY_WEIGHT,
            'impact_weight': cls.IMPACT_WEIGHT
        }
    
    @classmethod
    def get_generation_limits(cls) -> Dict[str, int]:
        """Retourne les limites de génération"""
        return {
            'max_ideas': cls.MAX_IDEAS_PER_REQUEST,
            'max_artworks': cls.MAX_ARTWORKS_PER_REQUEST,
            'max_concepts': cls.MAX_CONCEPTS_PER_REQUEST
        }

class DevelopmentConfig(Config):
    """Configuration pour le développement"""
    DEBUG = True
    API_DEBUG = True
    LOG_LEVEL = 'DEBUG'

class ProductionConfig(Config):
    """Configuration pour la production"""
    DEBUG = False
    API_DEBUG = False
    LOG_LEVEL = 'WARNING'

class TestingConfig(Config):
    """Configuration pour les tests"""
    DEBUG = True
    API_DEBUG = True
    LOG_LEVEL = 'DEBUG'
    DATABASE_URL = 'sqlite:///:memory:'

# Configuration par défaut
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

def get_config(config_name: str = None) -> Config:
    """Retourne la configuration demandée"""
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'default')
    
    return config.get(config_name, config['default'])
