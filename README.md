Projet : Analyse de la Stabilité Numérique et Performance Algorithmique
​
Exécution
​Le projet est conçu pour être exécuté via un point d'entrée unique. Pour lancer l'intégralité du pipeline scientifique et observer les résultats des expériences (Stabilité, Conditionnement, Performance), utilisez la commande suivante :
python -m src.main
Pour vérifier l'intégrité du code et la robustesse des fonctions implémentées, lancez les tests unitaires :
python -m pytest tests/

Résultats attendus
​Stabilité Numérique : Démonstration de la supériorité de la sommation de Kahan sur la méthode naïve.
​Conditionnement : Analyse de la réponse des systèmes linéaires face aux perturbations microscopiques.
​Performance : Comparaison du temps d'exécution confirmant que la factorisation directe (solve) est largement plus efficace que l'inversion explicite (inv).
