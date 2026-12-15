"""
API Server pour le Modèle d'IA Créative
=======================================

Serveur Flask pour exposer les fonctionnalités du modèle d'IA créative
via une API REST complète avec documentation Swagger.
"""

import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import json
import logging
from datetime import datetime
from typing import Dict, Any, List
import traceback

# Import des modules créatifs
from creative_ai_model import CreativeAIModel, CreativeOutput
from art_generation_module import ArtGenerationModule, Artwork, ArtStyle, ArtMedium
from scientific_innovation_module import ScientificInnovationModule, ScientificConcept, ScientificDomain, InnovationLevel

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialisation de l'application Flask
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')
app = Flask(__name__, static_folder=None)
CORS(app)  # Active CORS pour les requêtes cross-origin

# Initialisation des modules d'IA
try:
    creative_ai = CreativeAIModel()
    art_module = ArtGenerationModule()
    science_module = ScientificInnovationModule()
    logger.info("Creative AI modules loaded")
except Exception as e:
    logger.error(f"Erreur lors de l'initialisation des modules: {e}")
    creative_ai = None
    art_module = None
    science_module = None

@app.route('/')
def index():
    """The web UI (same page as the GitHub Pages demo)."""
    return send_from_directory(SITE, 'index.html')


@app.route('/<path:path>')
def site_files(path):
    return send_from_directory(SITE, path)


@app.route('/api/health', methods=['GET'])
def health_check():
    """Vérification de l'état de l'API"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'modules': {
            'creative_ai': creative_ai is not None,
            'art_module': art_module is not None,
            'science_module': science_module is not None
        }
    })

@app.route('/api/ideas/generate', methods=['POST'])
def generate_ideas():
    """Génère des idées novatrices"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'JSON body required'}), 400
        
        context = data.get('context', '')
        domain = data.get('domain', 'general')
        num_ideas = data.get('num_ideas', 5)
        
        if not context:
            return jsonify({'error': 'context is required'}), 400
        
        if not creative_ai:
            return jsonify({'error': 'Creative AI module not available'}), 503
        
        # Génère les idées (a few extra, then drop duplicates: the untrained networks often repeat themselves)
        ideas = creative_ai.generate_innovative_ideas(context, domain, num_ideas * 3)
        
        # Convertit en format JSON
        ideas_json, seen = [], set()
        for idea in ideas:
            if idea.content in seen or len(ideas_json) >= num_ideas:
                continue
            seen.add(idea.content)
            ideas_json.append({
                'content': idea.content,
                'category': idea.category,
                'creativity_score': idea.creativity_score,
                'novelty_score': idea.novelty_score,
                'feasibility_score': idea.feasibility_score,
                'timestamp': idea.timestamp.isoformat(),
                'metadata': idea.metadata
            })
        
        return jsonify({
            'success': True,
            'ideas': ideas_json,
            'count': len(ideas_json)
        })
        
    except Exception as e:
        logger.error(f"Erreur lors de la génération d'idées: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/art/generate', methods=['POST'])
def generate_art():
    """Génère du contenu artistique"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'JSON body required'}), 400
        
        prompt = data.get('prompt', '')
        art_type = data.get('art_type', 'visual')
        style = data.get('style', 'abstract')
        medium = data.get('medium', 'digital')
        
        if not prompt:
            return jsonify({'error': 'prompt is required'}), 400
        
        if not art_module:
            return jsonify({'error': 'Art module not available'}), 503
        
        # Génère l'œuvre d'art
        artwork = art_module.create_artwork(prompt, art_type, style, medium)
        
        # Convertit en format JSON
        artwork_json = {
            'title': artwork.title,
            'description': artwork.description,
            'style': artwork.style.value,
            'medium': artwork.medium.value,
            'elements': artwork.elements,
            'techniques': artwork.techniques,
            'emotions': artwork.emotions,
            'creativity_score': artwork.creativity_score,
            'originality_score': artwork.originality_score,
            'aesthetic_score': artwork.aesthetic_score,
            'metadata': artwork.metadata
        }
        
        return jsonify({
            'success': True,
            'artwork': artwork_json
        })
        
    except Exception as e:
        logger.error(f"Erreur lors de la génération d'art: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/art/textual', methods=['POST'])
def generate_textual_art():
    """Génère de l'art textuel (poésie, prose, scripts)"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'JSON body required'}), 400
        
        prompt = data.get('prompt', '')
        genre = data.get('genre', 'poetry')
        
        if not prompt:
            return jsonify({'error': 'prompt is required'}), 400
        
        if not art_module:
            return jsonify({'error': 'Art module not available'}), 503
        
        # Génère le contenu textuel
        content = art_module.generate_textual_content(prompt, genre)
        
        return jsonify({
            'success': True,
            'content': content,
            'genre': genre,
            'prompt': prompt
        })
        
    except Exception as e:
        logger.error(f"Erreur lors de la génération d'art textuel: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/art/musical', methods=['POST'])
def generate_musical_art():
    """Génère de l'art musical"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'JSON body required'}), 400
        
        prompt = data.get('prompt', '')
        genre = data.get('genre', 'classical')
        
        if not prompt:
            return jsonify({'error': 'prompt is required'}), 400
        
        if not art_module:
            return jsonify({'error': 'Art module not available'}), 503
        
        # Génère le contenu musical
        content = art_module.generate_musical_content(prompt, genre)
        
        return jsonify({
            'success': True,
            'content': content,
            'genre': genre,
            'prompt': prompt
        })
        
    except Exception as e:
        logger.error(f"Erreur lors de la génération d'art musical: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/science/generate', methods=['POST'])
def generate_scientific_concept():
    """Génère des concepts scientifiques"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'JSON body required'}), 400
        
        research_area = data.get('research_area', '')
        innovation_level = data.get('innovation_level', 'moderate')
        domain = data.get('domain', 'physics')
        
        if not research_area:
            return jsonify({'error': 'research_area is required'}), 400
        
        if not science_module:
            return jsonify({'error': 'Science module not available'}), 503
        
        # Génère le concept scientifique
        concept = science_module.generate_scientific_concept(
            research_area, innovation_level, domain
        )
        
        # Convertit en format JSON
        concept_json = {
            'title': concept.title,
            'description': concept.description,
            'domain': concept.domain.value,
            'innovation_level': concept.innovation_level.value,
            'hypothesis': concept.hypothesis,
            'methodology': concept.methodology,
            'potential_applications': concept.potential_applications,
            'challenges': concept.challenges,
            'novelty_score': concept.novelty_score,
            'feasibility_score': concept.feasibility_score,
            'impact_score': concept.impact_score,
            'evidence_level': concept.evidence_level,
            'metadata': concept.metadata
        }
        
        return jsonify({
            'success': True,
            'concept': concept_json
        })
        
    except Exception as e:
        logger.error(f"Erreur lors de la génération de concept scientifique: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/feedback', methods=['POST'])
def submit_feedback():
    """Soumet un feedback pour améliorer le modèle"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'JSON body required'}), 400
        
        output_id = data.get('output_id')
        feedback_score = data.get('feedback_score')
        feedback_text = data.get('feedback_text', '')
        
        if output_id is None or feedback_score is None:
            return jsonify({'error': 'output_id and feedback_score are required'}), 400
        
        if not 0 <= feedback_score <= 1:
            return jsonify({'error': 'feedback_score must be between 0 and 1'}), 400
        
        if not creative_ai:
            return jsonify({'error': 'Creative AI module not available'}), 503
        
        # Simule l'apprentissage à partir du feedback
        # Dans un vrai système, on récupérerait l'output original et on ferait l'apprentissage
        logger.info(f"Feedback reçu: {feedback_score} pour l'output {output_id}")
        
        return jsonify({
            'success': True,
            'message': 'Feedback saved',
            'output_id': output_id,
            'feedback_score': feedback_score
        })
        
    except Exception as e:
        logger.error(f"Erreur lors de la soumission du feedback: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/domains', methods=['GET'])
def get_domains():
    """Retourne les domaines disponibles"""
    domains = {
        'scientific': [domain.value for domain in ScientificDomain],
        'art_styles': [style.value for style in ArtStyle],
        'art_mediums': [medium.value for medium in ArtMedium],
        'innovation_levels': [level.value for level in InnovationLevel]
    }
    
    return jsonify({
        'success': True,
        'domains': domains
    })

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Retourne les statistiques du système"""
    stats = {
        'total_requests': 0,  # Dans un vrai système, on compterait les requêtes
        'successful_generations': 0,
        'average_creativity_score': 0.0,
        'most_popular_domain': 'general',
        'system_uptime': datetime.now().isoformat()
    }
    
    return jsonify({
        'success': True,
        'stats': stats
    })

@app.errorhandler(404)
def not_found(error):
    """Gestionnaire d'erreur 404"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Gestionnaire d'erreur 500"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Crée le dossier templates s'il n'existe pas
    import os
    os.makedirs('templates', exist_ok=True)
    
    # Lance le serveur
    app.run(debug=os.environ.get('FLASK_DEBUG') == '1', host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
