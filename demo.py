#!/usr/bin/env python3
"""
Démonstration du Modèle d'IA Créative
=====================================

Script de démonstration qui montre les capacités du modèle d'IA créative
en générant des exemples dans tous les domaines.
"""

import sys
import os
import time
from datetime import datetime

# Ajoute le répertoire courant au path pour les imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from creative_ai_model import CreativeAIModel
from art_generation_module import ArtGenerationModule, ArtStyle, ArtMedium
from scientific_innovation_module import ScientificInnovationModule, ScientificDomain, InnovationLevel

def print_separator(title: str):
    """Affiche un séparateur avec titre"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80)

def print_section(title: str):
    """Affiche un titre de section"""
    print(f"\n🔹 {title}")
    print("-" * 60)

def demo_ideas_generation():
    """Démonstration de la génération d'idées"""
    print_separator("GÉNÉRATION D'IDÉES NOVATRICES")
    
    creative_ai = CreativeAIModel()
    
    # Exemples de contextes
    contexts = [
        ("Comment révolutionner l'éducation du futur?", "education"),
        ("Solutions innovantes pour la crise climatique", "environment"),
        ("Technologies pour améliorer la santé mentale", "health"),
        ("Nouvelles approches de l'urbanisme durable", "urbanism"),
        ("Méthodes créatives de collaboration à distance", "collaboration")
    ]
    
    for context, domain in contexts:
        print_section(f"Contexte: {context}")
        
        try:
            ideas = creative_ai.generate_innovative_ideas(context, domain, 3)
            
            for i, idea in enumerate(ideas, 1):
                print(f"\n💡 Idée {i}:")
                print(f"   {idea.content}")
                print(f"   📊 Créativité: {idea.creativity_score:.2f} | "
                      f"Nouveauté: {idea.novelty_score:.2f} | "
                      f"Faisabilité: {idea.feasibility_score:.2f}")
                
        except Exception as e:
            print(f"❌ Erreur: {e}")

def demo_art_generation():
    """Démonstration de la génération d'art"""
    print_separator("GÉNÉRATION D'ART CRÉATIF")
    
    art_module = ArtGenerationModule()
    
    # Exemples d'art visuel
    print_section("Art Visuel")
    visual_prompts = [
        ("L'océan et les étoiles", "surrealist", "digital"),
        ("La danse des particules quantiques", "abstract", "digital"),
        ("Forêt urbaine du futur", "futurist", "digital"),
        ("Émotions en mouvement", "impressionist", "painting")
    ]
    
    for prompt, style, medium in visual_prompts:
        print(f"\n🎨 Prompt: {prompt}")
        print(f"   Style: {style} | Médium: {medium}")
        
        try:
            artwork = art_module.create_artwork(prompt, "visual", style, medium)
            print(f"   Titre: {artwork.title}")
            print(f"   Description: {artwork.description}")
            print(f"   Éléments: {', '.join(artwork.elements)}")
            print(f"   📊 Créativité: {artwork.creativity_score:.2f} | "
                  f"Originalité: {artwork.originality_score:.2f} | "
                  f"Esthétique: {artwork.aesthetic_score:.2f}")
                
        except Exception as e:
            print(f"❌ Erreur: {e}")
    
    # Exemples d'art textuel
    print_section("Art Textuel - Poésie")
    poetry_prompts = [
        "La lune dans l'eau",
        "Le silence des machines",
        "L'éternité d'un instant",
        "Les rêves de l'IA"
    ]
    
    for prompt in poetry_prompts:
        print(f"\n📝 Prompt: {prompt}")
        
        try:
            poetry = art_module.generate_textual_content(prompt, "poetry")
            print(f"   Poésie générée:")
            print(f"   {poetry}")
                
        except Exception as e:
            print(f"❌ Erreur: {e}")
    
    # Exemples d'art musical
    print_section("Art Musical")
    musical_prompts = [
        ("Voyage dans l'espace", "electronic"),
        ("Mélancolie urbaine", "jazz"),
        ("Symphonie quantique", "classical"),
        ("Rythmes de la nature", "classical")
    ]
    
    for prompt, genre in musical_prompts:
        print(f"\n🎵 Prompt: {prompt} | Genre: {genre}")
        
        try:
            music = art_module.generate_musical_content(prompt, genre)
            print(f"   Composition:")
            print(f"   {music}")
                
        except Exception as e:
            print(f"❌ Erreur: {e}")

def demo_scientific_innovation():
    """Démonstration de l'innovation scientifique"""
    print_separator("INNOVATION SCIENTIFIQUE")
    
    science_module = ScientificInnovationModule()
    
    # Exemples de concepts scientifiques
    research_areas = [
        ("Intrication quantique dans les systèmes biologiques", "breakthrough", "physics"),
        ("Intelligence artificielle consciente", "revolutionary", "ai_computer"),
        ("Photosynthèse artificielle ultra-efficace", "moderate", "chemistry"),
        ("Thérapie génique personnalisée", "breakthrough", "medicine"),
        ("Matériaux auto-réparants", "moderate", "engineering"),
        ("Modélisation prédictive des évolutions culturelles", "incremental", "psychology")
    ]
    
    for research_area, innovation_level, domain in research_areas:
        print_section(f"Domaine: {research_area}")
        print(f"   Innovation: {innovation_level} | Domaine: {domain}")
        
        try:
            concept = science_module.generate_scientific_concept(
                research_area, innovation_level, domain
            )
            
            print(f"\n🔬 Concept: {concept.title}")
            print(f"   Description: {concept.description}")
            print(f"   Hypothèse: {concept.hypothesis}")
            print(f"   Niveau de preuve: {concept.evidence_level}")
            
            print(f"\n   📊 Scores:")
            print(f"   Nouveauté: {concept.novelty_score:.2f} | "
                  f"Faisabilité: {concept.feasibility_score:.2f} | "
                  f"Impact: {concept.impact_score:.2f}")
            
            print(f"\n   🎯 Applications potentielles:")
            for app in concept.potential_applications[:3]:
                print(f"   • {app}")
            
            print(f"\n   ⚠️ Défis:")
            for challenge in concept.challenges[:2]:
                print(f"   • {challenge}")
            
            print(f"\n   🔬 Méthodologie:")
            for method in concept.methodology[:2]:
                print(f"   • {method}")
                
        except Exception as e:
            print(f"❌ Erreur: {e}")

def demo_creative_techniques():
    """Démonstration des techniques de créativité"""
    print_separator("TECHNIQUES DE CRÉATIVITÉ AVANCÉES")
    
    creative_ai = CreativeAIModel()
    
    print_section("Pensée Divergente")
    print("Génération d'idées multiples et variées...")
    
    try:
        ideas = creative_ai.generate_innovative_ideas(
            "Comment repenser la mobilité urbaine?",
            "transportation",
            5
        )
        
        print(f"   Généré {len(ideas)} idées divergentes:")
        for i, idea in enumerate(ideas, 1):
            print(f"   {i}. {idea.content}")
            
    except Exception as e:
        print(f"❌ Erreur: {e}")
    
    print_section("Raisonnement Analogique")
    print("Recherche d'analogies créatives...")
    
    try:
        # Simulation du raisonnement analogique
        analogies = creative_ai.analogical_reasoning.find_analogies(
            "écosystème", "technologie"
        )
        
        print(f"   Analogies trouvées:")
        for analogy in analogies:
            print(f"   • {analogy}")
            
    except Exception as e:
        print(f"❌ Erreur: {e}")
    
    print_section("Innovation Combinatoire")
    print("Combinaison d'éléments existants...")
    
    try:
        # Simulation de l'innovation combinatoire
        concepts = ["intelligence artificielle", "biologie", "matériaux"]
        print(f"   Concepts de base: {', '.join(concepts)}")
        print(f"   Génération de combinaisons innovantes...")
        
        # Dans un vrai système, on utiliserait le module combinatoire
        combinations = [
            "IA + Biologie = Systèmes biologiques intelligents",
            "Biologie + Matériaux = Matériaux vivants auto-réparants",
            "IA + Matériaux = Matériaux adaptatifs intelligents"
        ]
        
        for i, combo in enumerate(combinations, 1):
            print(f"   {i}. {combo}")
            
    except Exception as e:
        print(f"❌ Erreur: {e}")

def demo_performance_metrics():
    """Démonstration des métriques de performance"""
    print_separator("MÉTRIQUES DE PERFORMANCE")
    
    print_section("Temps de Génération")
    
    # Test de performance pour les idées
    start_time = time.time()
    try:
        creative_ai = CreativeAIModel()
        ideas = creative_ai.generate_innovative_ideas(
            "Test de performance", "general", 10
        )
        end_time = time.time()
        
        print(f"   Génération de 10 idées: {end_time - start_time:.2f} secondes")
        print(f"   Vitesse: {10 / (end_time - start_time):.1f} idées/seconde")
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
    
    print_section("Qualité des Générations")
    
    try:
        # Analyse de la qualité des générations
        ideas = creative_ai.generate_innovative_ideas(
            "Analyse de qualité", "general", 20
        )
        
        creativity_scores = [idea.creativity_score for idea in ideas]
        novelty_scores = [idea.novelty_score for idea in ideas]
        feasibility_scores = [idea.feasibility_score for idea in ideas]
        
        print(f"   Score de créativité moyen: {sum(creativity_scores) / len(creativity_scores):.3f}")
        print(f"   Score de nouveauté moyen: {sum(novelty_scores) / len(novelty_scores):.3f}")
        print(f"   Score de faisabilité moyen: {sum(feasibility_scores) / len(feasibility_scores):.3f}")
        
        # Distribution des scores
        high_creativity = sum(1 for score in creativity_scores if score > 0.8)
        print(f"   Idées très créatives (>0.8): {high_creativity}/{len(ideas)}")
        
    except Exception as e:
        print(f"❌ Erreur: {e}")

def main():
    """Fonction principale de démonstration"""
    print("🧠 DÉMONSTRATION DU MODÈLE D'IA CRÉATIVE")
    print(f"   Heure de début: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # Démonstrations
        demo_ideas_generation()
        demo_art_generation()
        demo_scientific_innovation()
        demo_creative_techniques()
        demo_performance_metrics()
        
        print_separator("DÉMONSTRATION TERMINÉE")
        print("✅ Toutes les démonstrations ont été exécutées avec succès!")
        print(f"   Heure de fin: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
    except KeyboardInterrupt:
        print("\n\n⚠️ Démonstration interrompue par l'utilisateur")
    except Exception as e:
        print(f"\n\n❌ Erreur générale: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
