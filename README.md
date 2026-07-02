Projet : Analyse de la Stabilité Numérique et Performance Algorithmique
​Description
​Ce projet a pour objectif d'étudier et de démontrer pratiquement les enjeux de la stabilité numérique en informatique, notamment les limites du standard IEEE 754. À travers différents exercices, nous mettons en évidence :
​L'accumulation des erreurs d'arrondi (Sommation de Kahan).
​La sensibilité des systèmes linéaires au conditionnement des matrices.
​L'importance du choix des algorithmes de résolution (Factorisation directe vs Inversion explicite).
​Structure du projet
air_quality_project/
├── configs/
│   └── config.yaml        # Configuration du projet
├── src/
│   └── main.py            # Orchestrateur principal des expériences
├── tests/
│   └── test_preprocessing.py # Tests unitaires de validation
├── environment.yml        # Dépendances de l'environnement
└── README.md              # Documentation du projet

Installation
​Pour configurer votre environnement, assurez-vous d'avoir conda ou pip installé, puis exécutez les commandes suivantes :
# Installation des dépendances (via pip)
pip install numpy matplotlib pyyaml pytest

Exécution
​Le projet est conçu pour être exécuté via un point d'entrée unique. Pour lancer l'intégralité du pipeline scientifique et observer les résultats des expériences (Stabilité, Conditionnement, Performance), utilisez la commande suivante :
python -m src.main
Pour vérifier l'intégrité du code et la robustesse des fonctions implémentées, lancez les tests unitaires :
python -m pytest tests/

Résultats attendus
​Stabilité Numérique : Démonstration de la supériorité de la sommation de Kahan sur la méthode naïve.
​Conditionnement : Analyse de la réponse des systèmes linéaires face aux perturbations microscopiques.
​Performance : Comparaison du temps d'exécution confirmant que la factorisation directe (solve) est largement plus efficace que l'inversion explicite (inv).