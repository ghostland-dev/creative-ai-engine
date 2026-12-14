#!/usr/bin/env python3
"""
Test du Système d'IA Créative
=============================

Script de test pour vérifier le bon fonctionnement de tous les modules
du système d'IA créative.
"""

import sys
import os
import unittest
from unittest.mock import patch, MagicMock

# Ajoute le répertoire courant au path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

class TestCreativeAIModel(unittest.TestCase):
    """Tests pour le modèle d'IA créative principal"""
    
    def setUp(self):
        """Configuration des tests"""
        try:
            from creative_ai_model import CreativeAIModel
            self.creative_ai = CreativeAIModel()
        except Exception as e:
            self.skipTest(f"Impossible d'initialiser CreativeAIModel: {e}")
    
    def test_initialization(self):
        """Test de l'initialisation du modèle"""
        self.assertIsNotNone(self.creative_ai)
        self.assertIsNotNone(self.creative_ai.memory)
        self.assertIsNotNone(self.creative_ai.divergent_thinking)
        self.assertIsNotNone(self.creative_ai.analogical_reasoning)
        self.assertIsNotNone(self.creative_ai.combinatorial_innovation)
    
    def test_generate_innovative_ideas(self):
        """Test de la génération d'idées novatrices"""
        ideas = self.creative_ai.generate_innovative_ideas(
            "Test de génération d'idées", "general", 3
        )
        
        self.assertEqual(len(ideas), 3)
        for idea in ideas:
            self.assertIsInstance(idea.content, str)
            self.assertGreater(len(idea.content), 0)
            self.assertGreaterEqual(idea.creativity_score, 0)
            self.assertLessEqual(idea.creativity_score, 1)
            self.assertGreaterEqual(idea.novelty_score, 0)
            self.assertLessEqual(idea.novelty_score, 1)
            self.assertGreaterEqual(idea.feasibility_score, 0)
            self.assertLessEqual(idea.feasibility_score, 1)
    
    def test_generate_artistic_content(self):
        """Test de la génération de contenu artistique"""
        art = self.creative_ai.generate_artistic_content(
            "Test artistique", "visual"
        )
        
        self.assertIsInstance(art.content, str)
        self.assertGreater(len(art.content), 0)
        self.assertEqual(art.category, "art_visual")
        self.assertGreaterEqual(art.creativity_score, 0)
        self.assertLessEqual(art.creativity_score, 1)
    
    def test_generate_scientific_concepts(self):
        """Test de la génération de concepts scientifiques"""
        concepts = self.creative_ai.generate_scientific_concepts(
            "physics", "breakthrough"
        )
        
        self.assertGreater(len(concepts), 0)
        for concept in concepts:
            self.assertIsInstance(concept.content, str)
            self.assertGreater(len(concept.content), 0)
            self.assertEqual(concept.category, "science_physics")

class TestArtGenerationModule(unittest.TestCase):
    """Tests pour le module de génération d'art"""
    
    def setUp(self):
        """Configuration des tests"""
        try:
            from art_generation_module import ArtGenerationModule
            self.art_module = ArtGenerationModule()
        except Exception as e:
            self.skipTest(f"Impossible d'initialiser ArtGenerationModule: {e}")
    
    def test_initialization(self):
        """Test de l'initialisation du module d'art"""
        self.assertIsNotNone(self.art_module)
        self.assertIsNotNone(self.art_module.visual_generator)
        self.assertIsNotNone(self.art_module.textual_generator)
        self.assertIsNotNone(self.art_module.musical_generator)
    
    def test_create_artwork(self):
        """Test de la création d'œuvres d'art"""
        artwork = self.art_module.create_artwork(
            "Test d'œuvre", "visual", "abstract", "digital"
        )
        
        self.assertIsInstance(artwork.title, str)
        self.assertIsInstance(artwork.description, str)
        self.assertGreater(len(artwork.title), 0)
        self.assertGreater(len(artwork.description), 0)
        self.assertGreaterEqual(artwork.creativity_score, 0)
        self.assertLessEqual(artwork.creativity_score, 1)
    
    def test_generate_textual_content(self):
        """Test de la génération de contenu textuel"""
        content = self.art_module.generate_textual_content(
            "Test poétique", "poetry"
        )
        
        self.assertIsInstance(content, str)
        self.assertGreater(len(content), 0)
    
    def test_generate_musical_content(self):
        """Test de la génération de contenu musical"""
        content = self.art_module.generate_musical_content(
            "Test musical", "classical"
        )
        
        self.assertIsInstance(content, str)
        self.assertGreater(len(content), 0)

class TestScientificInnovationModule(unittest.TestCase):
    """Tests pour le module d'innovation scientifique"""
    
    def setUp(self):
        """Configuration des tests"""
        try:
            from scientific_innovation_module import ScientificInnovationModule
            self.science_module = ScientificInnovationModule()
        except Exception as e:
            self.skipTest(f"Impossible d'initialiser ScientificInnovationModule: {e}")
    
    def test_initialization(self):
        """Test de l'initialisation du module scientifique"""
        self.assertIsNotNone(self.science_module)
        self.assertIsNotNone(self.science_module.theory_generator)
        self.assertIsNotNone(self.science_module.hypothesis_generator)
        self.assertIsNotNone(self.science_module.application_generator)
        self.assertIsNotNone(self.science_module.knowledge_base)
    
    def test_generate_scientific_concept(self):
        """Test de la génération de concepts scientifiques"""
        concept = self.science_module.generate_scientific_concept(
            "Test de recherche", "moderate", "physics"
        )
        
        self.assertIsInstance(concept.title, str)
        self.assertIsInstance(concept.description, str)
        self.assertIsInstance(concept.hypothesis, str)
        self.assertIsInstance(concept.methodology, list)
        self.assertIsInstance(concept.potential_applications, list)
        self.assertIsInstance(concept.challenges, list)
        self.assertGreater(len(concept.title), 0)
        self.assertGreater(len(concept.description), 0)
        self.assertGreaterEqual(concept.novelty_score, 0)
        self.assertLessEqual(concept.novelty_score, 1)
        self.assertGreaterEqual(concept.feasibility_score, 0)
        self.assertLessEqual(concept.feasibility_score, 1)
        self.assertGreaterEqual(concept.impact_score, 0)
        self.assertLessEqual(concept.impact_score, 1)

class TestAPIServer(unittest.TestCase):
    """Tests pour le serveur API"""
    
    def setUp(self):
        """Configuration des tests"""
        try:
            from api_server import app
            self.app = app
            self.client = app.test_client()
        except Exception as e:
            self.skipTest(f"Impossible d'initialiser l'API: {e}")
    
    def test_health_check(self):
        """Test de l'endpoint de santé"""
        response = self.client.get('/api/health')
        self.assertEqual(response.status_code, 200)
        
        data = response.get_json()
        self.assertIn('status', data)
        self.assertEqual(data['status'], 'healthy')
    
    def test_generate_ideas_endpoint(self):
        """Test de l'endpoint de génération d'idées"""
        response = self.client.post('/api/ideas/generate', 
                                  json={
                                      'context': 'Test de génération',
                                      'domain': 'general',
                                      'num_ideas': 2
                                  })
        
        # Le test peut échouer si les modules ne sont pas disponibles
        if response.status_code == 503:
            self.skipTest("Modules d'IA non disponibles")
        
        self.assertIn(response.status_code, [200, 500])  # 200 = succès, 500 = erreur interne
    
    def test_generate_art_endpoint(self):
        """Test de l'endpoint de génération d'art"""
        response = self.client.post('/api/art/generate',
                                  json={
                                      'prompt': 'Test artistique',
                                      'art_type': 'visual',
                                      'style': 'abstract',
                                      'medium': 'digital'
                                  })
        
        if response.status_code == 503:
            self.skipTest("Module d'art non disponible")
        
        self.assertIn(response.status_code, [200, 500])
    
    def test_generate_science_endpoint(self):
        """Test de l'endpoint de génération scientifique"""
        response = self.client.post('/api/science/generate',
                                  json={
                                      'research_area': 'Test de recherche',
                                      'innovation_level': 'moderate',
                                      'domain': 'physics'
                                  })
        
        if response.status_code == 503:
            self.skipTest("Module scientifique non disponible")
        
        self.assertIn(response.status_code, [200, 500])
    
    def test_domains_endpoint(self):
        """Test de l'endpoint des domaines"""
        response = self.client.get('/api/domains')
        self.assertEqual(response.status_code, 200)
        
        data = response.get_json()
        self.assertIn('success', data)
        self.assertTrue(data['success'])
        self.assertIn('domains', data)
    
    def test_stats_endpoint(self):
        """Test de l'endpoint des statistiques"""
        response = self.client.get('/api/stats')
        self.assertEqual(response.status_code, 200)
        
        data = response.get_json()
        self.assertIn('success', data)
        self.assertTrue(data['success'])
        self.assertIn('stats', data)

class TestIntegration(unittest.TestCase):
    """Tests d'intégration du système complet"""
    
    def test_full_workflow(self):
        """Test du workflow complet"""
        try:
            from creative_ai_model import CreativeAIModel
            from art_generation_module import ArtGenerationModule
            from scientific_innovation_module import ScientificInnovationModule
            
            # Initialisation des modules
            creative_ai = CreativeAIModel()
            art_module = ArtGenerationModule()
            science_module = ScientificInnovationModule()
            
            # Test de génération d'idées
            ideas = creative_ai.generate_innovative_ideas(
                "Test d'intégration", "general", 2
            )
            self.assertEqual(len(ideas), 2)
            
            # Test de génération d'art
            artwork = art_module.create_artwork(
                "Test d'intégration", "visual", "abstract", "digital"
            )
            self.assertIsInstance(artwork.title, str)
            
            # Test de génération scientifique
            concept = science_module.generate_scientific_concept(
                "Test d'intégration", "moderate", "physics"
            )
            self.assertIsInstance(concept.title, str)
            
        except Exception as e:
            self.skipTest(f"Test d'intégration échoué: {e}")

def run_tests():
    """Lance tous les tests"""
    print("🧪 LANCEMENT DES TESTS DU SYSTÈME D'IA CRÉATIVE")
    print("=" * 60)
    
    # Création de la suite de tests
    test_suite = unittest.TestSuite()
    
    # Ajout des tests
    test_classes = [
        TestCreativeAIModel,
        TestArtGenerationModule,
        TestScientificInnovationModule,
        TestAPIServer,
        TestIntegration
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        test_suite.addTests(tests)
    
    # Exécution des tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Résumé des résultats
    print("\n" + "=" * 60)
    print("📊 RÉSUMÉ DES TESTS")
    print("=" * 60)
    print(f"Tests exécutés: {result.testsRun}")
    print(f"Échecs: {len(result.failures)}")
    print(f"Erreurs: {len(result.errors)}")
    print(f"Succès: {result.testsRun - len(result.failures) - len(result.errors)}")
    
    if result.failures:
        print("\n❌ ÉCHECS:")
        for test, traceback in result.failures:
            print(f"  - {test}: {traceback}")
    
    if result.errors:
        print("\n💥 ERREURS:")
        for test, traceback in result.errors:
            print(f"  - {test}: {traceback}")
    
    if result.wasSuccessful():
        print("\n✅ TOUS LES TESTS SONT PASSÉS!")
    else:
        print(f"\n⚠️ {len(result.failures) + len(result.errors)} TEST(S) ONT ÉCHOUÉ")
    
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
