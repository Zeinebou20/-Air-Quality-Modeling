import sys
import os
import random
import yaml
import numpy as np
import matplotlib
import time

# Basculer matplotlib sur le backend non-interactif 'Agg'
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# ==========================================
# 1. Fonctions Utilitaires
# ==========================================

def load_config(config_path):
    """Charge le fichier de configuration externe YAML."""
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)

def set_seed(seed):
    """Fixation universelle des graines pour la reproductibilité."""
    random.seed(seed)
    np.random.seed(seed)
    os.environ['PYTHONHASHSEED'] = str(seed)

# ==========================================
# 2. Exercice 6.1 : Sommation de Kahan
# ==========================================

def sommation_naive(tableau):
    somme = 0.0
    for x in tableau:
        somme += x
    return somme

def sommation_kahan(tableau):
    somme = 0.0
    c = 0.0  
    for x in tableau:
        y = x - c
        t = somme + y
        c = (t - somme) - y  
        somme = t
    return somme

# ==========================================
# 3. Exercice 6.2 : Sensibilité au Conditionnement
# ==========================================

def analyser_conditionnement():
    print("\n--- Exercice 6.2 : Sensibilité au Conditionnement (Ax = b) ---")
    
    # 1. Génération d'une matrice mal conditionnée (Ex: Matrice de Hilbert modifiée)
    A = np.array([[1.0, 1.0/2.0, 1.0/3.0],
                  [1.0/2.0, 1.0/3.0, 1.0/4.0],
                  [1.0/3.0, 1.0/4.0, 1.0/5.0]])
    
    b = np.array([1.0, 0.5, 0.3333])
    
    # 2. Calcul du nombre de conditionnement
    cond_A = np.linalg.cond(A)
    print(f"Nombre de conditionnement de la matrice A : {cond_A:.4f}")
    
    # 3. Résolution du système exact
    x_exact = np.linalg.solve(A, b)
    print(f"Solution exacte x : {x_exact}")
    
    # 4. Introduction d'une infime perturbation (bruit machine de 10^-14)
    b_perturbe = b + np.array([1e-14, -1e-14, 1e-14])
    x_perturbe = np.linalg.solve(A, b_perturbe)
    print(f"Solution perturbée x_pert : {x_perturbe}")
    
    # 5. Calcul de l'erreur relative induite sur la solution
    erreur_relative = np.linalg.norm(x_perturbe - x_exact) / np.linalg.norm(x_exact)
    print(f"Erreur relative induite sur la solution : {erreur_relative:.6e}")

# ==========================================
# 4. Orchestrateur Principal
# ==========================================

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(base_dir, 'configs', 'config.yaml')
    
    config = load_config(config_path)
    set_seed(config['project']['random_seed'])
    
    print("[RUN] Execution du pipeline scientifique...")
    
    # Exécution de la première partie (Sommation)
    print("\n--- Exercice 6.1 : Stabilité Numérique (IEEE 754) ---")
    epsilon_machine = np.finfo(float).eps
    valeurs = [1.0] + [epsilon_machine / 2.0] * 10000
    
    print(f"Somme Naïve : {sommation_naive(valeurs)}")
    print(f"Somme Kahan : {sommation_kahan(valeurs)}")
    
    # Exécution de la deuxième partie (Conditionnement)
    analyser_conditionnement()



# Exécution de la troisième partie (Inversion vs Solve)
def analyser_inversion():
    print("\n--- Exercice 6.3 : Inversion Explicite vs Factorisation Directe ---")
    n = 4000
    rng = np.random.RandomState(42)
    A = rng.rand(n, n)
    b = rng.rand(n)

    # 1. Approche A : Inversion explicite (Mauvaise pratique)
    t0 = time.time()
    A_inv = np.linalg.inv(A)
    x1 = A_inv.dot(b)
    t1 = time.time()
    print(f"Temps inversion explicite : {t1 - t0:.4f}s")

    # 2. Approche B : Factorisation directe (Bonne pratique)
    t0 = time.time()
    x2 = np.linalg.solve(A, b)
    t1 = time.time()
    print(f"Temps factorisation directe (solve) : {t1 - t0:.4f}s")

    # 3. Comparaison de la précision
    residu = np.linalg.norm(A.dot(x2) - b)
    print(f"Norme du résidu ||Ax - b|| : {residu:.6e}")

if __name__ == "__main__":
    main()