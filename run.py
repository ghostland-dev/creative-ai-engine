#!/usr/bin/env python3
"""
Script de Lancement du Modèle d'IA Créative
===========================================

Script principal pour lancer le système d'IA créative avec différentes options.
"""

import sys
import os
import argparse
import subprocess
from datetime import datetime

def print_banner():
    """Affiche la bannière du système"""
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║              🧠 MODÈLE D'IA CRÉATIVE AVANCÉ                 ║
    ║                                                              ║
    ║        Génération d'idées novatrices, d'art et de           ║
    ║              concepts scientifiques avec une                 ║
    ║           créativité comparable à l'humain                   ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """)

def check_dependencies():
    """Vérifie les dépendances requises"""
    print("🔍 Vérification des dépendances...")
    
    required_packages = [
        'torch', 'numpy', 'flask', 'flask_cors'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} - MANQUANT")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️ Packages manquants: {', '.join(missing_packages)}")
        print("💡 Installez-les avec: pip install -r requirements.txt")
        return False
    
    print("✅ Toutes les dépendances sont installées!")
    return True

def run_demo():
    """Lance la démonstration"""
    print("\n🎬 Lancement de la démonstration...")
    try:
        subprocess.run([sys.executable, "demo.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Erreur lors de la démonstration: {e}")
    except FileNotFoundError:
        print("❌ Fichier demo.py non trouvé")

def run_tests():
    """Lance les tests"""
    print("\n🧪 Lancement des tests...")
    try:
        subprocess.run([sys.executable, "test_system.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Erreur lors des tests: {e}")
    except FileNotFoundError:
        print("❌ Fichier test_system.py non trouvé")

def run_api_server(host="0.0.0.0", port=5000, debug=False):
    """Lance le serveur API"""
    print(f"\n🚀 Lancement du serveur API sur {host}:{port}...")
    print(f"   Mode debug: {'Activé' if debug else 'Désactivé'}")
    print(f"   Interface web: http://{host}:{port}")
    print(f"   API: http://{host}:{port}/api/health")
    print("\n💡 Appuyez sur Ctrl+C pour arrêter le serveur")
    
    try:
        from api_server import app
        app.run(host=host, port=port, debug=debug)
    except ImportError as e:
        print(f"❌ Erreur d'import: {e}")
    except Exception as e:
        print(f"❌ Erreur lors du lancement du serveur: {e}")

def run_interactive_mode():
    """Lance le mode interactif"""
    print("\n🎯 Mode interactif")
    print("=" * 50)
    
    try:
        from creative_ai_model import CreativeAIModel
        from art_generation_module import ArtGenerationModule
        from scientific_innovation_module import ScientificInnovationModule
        
        # Initialisation des modules
        print("🔄 Initialisation des modules...")
        creative_ai = CreativeAIModel()
        art_module = ArtGenerationModule()
        science_module = ScientificInnovationModule()
        print("✅ Modules initialisés!")
        
        while True:
            print("\n" + "=" * 50)
            print("Choisissez une option:")
            print("1. Générer des idées novatrices")
            print("2. Créer une œuvre d'art")
            print("3. Générer un concept scientifique")
            print("4. Quitter")
            
            choice = input("\nVotre choix (1-4): ").strip()
            
            if choice == "1":
                context = input("Contexte/question: ").strip()
                domain = input("Domaine (general/technology/art/science): ").strip() or "general"
                num_ideas = input("Nombre d'idées (1-10): ").strip()
                
                try:
                    num_ideas = int(num_ideas) if num_ideas else 5
                    ideas = creative_ai.generate_innovative_ideas(context, domain, num_ideas)
                    
                    print(f"\n💡 {len(ideas)} idées générées:")
                    for i, idea in enumerate(ideas, 1):
                        print(f"\n{i}. {idea.content}")
                        print(f"   Créativité: {idea.creativity_score:.2f} | "
                              f"Nouveauté: {idea.novelty_score:.2f} | "
                              f"Faisabilité: {idea.feasibility_score:.2f}")
                except Exception as e:
                    print(f"❌ Erreur: {e}")
            
            elif choice == "2":
                prompt = input("Prompt artistique: ").strip()
                art_type = input("Type (visual/textual/musical): ").strip() or "visual"
                
                try:
                    if art_type == "visual":
                        style = input("Style (abstract/realistic/surrealist): ").strip() or "abstract"
                        medium = input("Médium (digital/painting/sculpture): ").strip() or "digital"
                        artwork = art_module.create_artwork(prompt, art_type, style, medium)
                        print(f"\n🎨 {artwork.title}")
                        print(f"   {artwork.description}")
                        print(f"   Créativité: {artwork.creativity_score:.2f}")
                    elif art_type == "textual":
                        genre = input("Genre (poetry/prose/script): ").strip() or "poetry"
                        content = art_module.generate_textual_content(prompt, genre)
                        print(f"\n📝 {content}")
                    elif art_type == "musical":
                        genre = input("Genre (classical/jazz/electronic): ").strip() or "classical"
                        content = art_module.generate_musical_content(prompt, genre)
                        print(f"\n🎵 {content}")
                except Exception as e:
                    print(f"❌ Erreur: {e}")
            
            elif choice == "3":
                research_area = input("Domaine de recherche: ").strip()
                innovation_level = input("Niveau d'innovation (incremental/moderate/breakthrough/revolutionary): ").strip() or "moderate"
                domain = input("Domaine scientifique (physics/biology/chemistry/ai_computer): ").strip() or "physics"
                
                try:
                    concept = science_module.generate_scientific_concept(research_area, innovation_level, domain)
                    print(f"\n🔬 {concept.title}")
                    print(f"   {concept.description}")
                    print(f"   Hypothèse: {concept.hypothesis}")
                    print(f"   Nouveauté: {concept.novelty_score:.2f} | "
                          f"Faisabilité: {concept.feasibility_score:.2f} | "
                          f"Impact: {concept.impact_score:.2f}")
                except Exception as e:
                    print(f"❌ Erreur: {e}")
            
            elif choice == "4":
                print("👋 Au revoir!")
                break
            
            else:
                print("❌ Choix invalide")
    
    except ImportError as e:
        print(f"❌ Erreur d'import: {e}")
    except KeyboardInterrupt:
        print("\n👋 Au revoir!")
    except Exception as e:
        print(f"❌ Erreur: {e}")

def main():
    """Fonction principale"""
    parser = argparse.ArgumentParser(
        description="Lanceur du Modèle d'IA Créative",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples d'utilisation:
  python run.py --demo                    # Lance la démonstration
  python run.py --test                    # Lance les tests
  python run.py --api                     # Lance le serveur API
  python run.py --api --port 8080        # Lance l'API sur le port 8080
  python run.py --interactive             # Mode interactif
  python run.py --check-deps              # Vérifie les dépendances
        """
    )
    
    parser.add_argument('--demo', action='store_true',
                       help='Lance la démonstration du système')
    parser.add_argument('--test', action='store_true',
                       help='Lance les tests du système')
    parser.add_argument('--api', action='store_true',
                       help='Lance le serveur API')
    parser.add_argument('--interactive', action='store_true',
                       help='Lance le mode interactif')
    parser.add_argument('--check-deps', action='store_true',
                       help='Vérifie les dépendances requises')
    parser.add_argument('--host', default='0.0.0.0',
                       help='Adresse IP du serveur API (défaut: 0.0.0.0)')
    parser.add_argument('--port', type=int, default=5000,
                       help='Port du serveur API (défaut: 5000)')
    parser.add_argument('--debug', action='store_true',
                       help='Active le mode debug pour l\'API')
    
    args = parser.parse_args()
    
    print_banner()
    print(f"🕐 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Si aucune option n'est spécifiée, affiche l'aide
    if not any([args.demo, args.test, args.api, args.interactive, args.check_deps]):
        parser.print_help()
        return
    
    # Vérification des dépendances si demandée
    if args.check_deps:
        check_dependencies()
        return
    
    # Vérification des dépendances avant de lancer quoi que ce soit
    if not check_dependencies():
        print("\n❌ Dépendances manquantes. Installez-les d'abord.")
        return
    
    # Exécution des commandes
    if args.demo:
        run_demo()
    
    if args.test:
        run_tests()
    
    if args.api:
        run_api_server(args.host, args.port, args.debug)
    
    if args.interactive:
        run_interactive_mode()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Arrêt demandé par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur inattendue: {e}")
        import traceback
        traceback.print_exc()
