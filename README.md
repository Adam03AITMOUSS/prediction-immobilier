# 🏠 ImmoPredict v2.0

> **Application desktop de prédiction de prix immobiliers**  
> Développée en Python avec Tkinter · Alimentée par 4 modèles de Machine Learning

---

## 📋 Table des matières

1. [Description du projet](#-description-du-projet)
2. [Fonctionnalités](#-fonctionnalités)
3. [Architecture du projet](#-architecture-du-projet)
4. [Stack technique](#-stack-technique)
5. [Dataset](#-dataset)
6. [Modèles de Machine Learning](#-modèles-de-machine-learning)
7. [Installation](#-installation)
8. [Lancement](#-lancement)
9. [Authentification](#-authentification)
10. [Guide d'utilisation](#-guide-dutilisation)
11. [Structure des modules](#-structure-des-modules)
12. [Corrections apportées (v2.0)](#-corrections-apportées-v20)
13. [Résultats & Performances](#-résultats--performances)

---

## 📌 Description du projet

**ImmoPredict** est une application de bureau complète permettant d'**estimer le prix d'un bien immobilier** à partir de ses caractéristiques physiques et fonctionnelles. Elle s'appuie sur des modèles de Machine Learning entraînés sur un dataset de logements pakistanais (prix en PKR — roupies pakistanaises).

L'application offre une interface graphique moderne avec :
- Un **écran de connexion** sécurisé
- Un **formulaire de prédiction** interactif
- Un **tableau de bord de visualisation** avec 5 types de graphiques
- Un **historique des prédictions** exportable en CSV
- Un **mode clair / sombre** commutable à la volée

Ce projet suit une architecture **MVC** claire : la logique ML (`ml_engine.py`) est totalement séparée de l'interface graphique (`app.py`).

---

## ✨ Fonctionnalités

| Fonctionnalité | Description |
|---|---|
| 🔐 Authentification | Login sécurisé avec 3 profils utilisateurs |
| 🔮 Prédiction de prix | Estimation via 4 modèles ML au choix |
| 📊 Visualisations | 5 graphiques interactifs (scatter, distribution, bar, corrélation, évolution) |
| 📝 Historique | Consultation et export CSV des prédictions passées |
| 🌙 Mode sombre | Thème dark/light basculable depuis le header |
| 📂 Import CSV | Chargement d'un dataset personnalisé |
| ℹ️ À propos | Tableau comparatif des performances des modèles |
| ↩️ Déconnexion | Retour à l'écran de login sans redémarrage |

---

## 🗂 Architecture du projet

```
ImmoPredict_FIXED/
│
├── README.md                                  ← Ce fichier
├── Product Backlog.xlsx                       ← Backlog agile du projet
├── Feuille de chronologie du projet.pdf       ← Planning / timeline
│
└── projet/
    ├── Housing.csv                            ← Dataset brut (545 lignes)
    ├── Housing_cleaned.csv                    ← Dataset encodé (numérique)
    ├── data_cleaning.ipynb                    ← Notebook nettoyage des données
    │
    ├── application/
    │   └── app.py                             ← Interface graphique Tkinter (CORRIGÉE)
    │
    └── ml/
        ├── ml_engine.py                       ← Moteur ML — logique pure (CORRIGÉ)
        ├── training.ipynb                     ← Notebook d'entraînement des modèles
        └── models/
            ├── LinearRegression.pkl           ← Modèle régression linéaire
            ├── DecisionTree.pkl               ← Modèle arbre de décision
            ├── KNN.pkl                        ← Modèle K plus proches voisins
            └── RandomForest.pkl               ← Modèle forêt aléatoire ⭐ (défaut)
```

---

## 🛠 Stack technique

| Couche | Technologies |
|---|---|
| **Interface graphique** | Python · Tkinter · ttk |
| **Graphiques** | Matplotlib · TkAgg backend |
| **Machine Learning** | scikit-learn |
| **Données** | pandas · numpy |
| **Sérialisation modèles** | pickle (.pkl) |
| **Environnement** | Python 3.8+ |

---

## 📊 Dataset

**Source** : Dataset immobilier pakistanais — `Housing.csv`

**Taille** : 545 logements

**Variable cible** : `price` (prix en PKR — roupie pakistanaise)

### Variables d'entrée

| Colonne | Type | Description |
|---|---|---|
| `area` | Numérique | Surface du logement (en pieds carrés) |
| `bedrooms` | Entier | Nombre de chambres |
| `bathrooms` | Entier | Nombre de salles de bain |
| `stories` | Entier | Nombre d'étages |
| `mainroad` | Binaire (yes/no) | Accès à une route principale |
| `guestroom` | Binaire (yes/no) | Présence d'une chambre d'amis |
| `basement` | Binaire (yes/no) | Présence d'un sous-sol |
| `hotwaterheating` | Binaire (yes/no) | Chauffage eau chaude |
| `airconditioning` | Binaire (yes/no) | Climatisation |
| `parking` | Entier | Nombre de places de parking |
| `prefarea` | Binaire (yes/no) | Zone résidentielle préférentielle |
| `furnishingstatus` | Catégoriel | `unfurnished` / `semi-furnished` / `furnished` |

### Encodage appliqué

- Colonnes binaires (`yes`/`no`) → `1` / `0`
- `furnishingstatus` → `unfurnished=0`, `semi-furnished=1`, `furnished=2`

---

## 🤖 Modèles de Machine Learning

Quatre modèles sont entraînés et comparables directement dans l'application :

| Modèle | R² Score | Fichier |
|---|---|---|
| **Random Forest** ⭐ | **0.6185** | `RandomForest.pkl` |
| Linear Regression | 0.6495 | `LinearRegression.pkl` |
| KNN | 0.5833 | `KNN.pkl` |
| Decision Tree | 0.4152 | `DecisionTree.pkl` |

> ⭐ **Random Forest** est sélectionné par défaut au démarrage.  
> La **Régression Linéaire** obtient le meilleur R² (0.6495) sur ce dataset.

Chaque fichier `.pkl` contient un dictionnaire sérialisé avec :
```python
{
  'model':               # objet sklearn entraîné
  'r2_score':            # score R²
  'mae':                 # Mean Absolute Error
  'feature_names':       # liste ordonnée des features
  'feature_importances': # dict feature → importance
  'data_stats':          # statistiques descriptives du dataset
}
```

---

## ⚙️ Installation

### Prérequis

- Python **3.8 ou supérieur**
- pip

### Installation des dépendances

```bash
pip install pandas numpy scikit-learn matplotlib
```

### Cloner / Décompresser le projet

```bash
# Décompresser l'archive
unzip ImmoPredict_FIXED.zip
cd ImmoPredict_FIXED
```

---

## 🚀 Lancement

```bash
cd projet/application
python app.py
```

L'application démarre sur l'écran de connexion. Aucune configuration supplémentaire n'est requise — les chemins vers les modèles et le dataset sont résolus **automatiquement** (correction v2.0).

---

## 🔑 Authentification

| Utilisateur | Mot de passe | Profil |
|---|---|---|
| `admin` | `admin123` | Administrateur |
| `user` | `user123` | Utilisateur standard |
| `demo` | `demo` | Démonstration |

---

## 📖 Guide d'utilisation

### 1. Page Prédiction

1. Renseigner les caractéristiques du bien (surface, chambres, options…)
2. Choisir un modèle ML dans la liste déroulante
3. Cliquer sur **Prédire** → le prix estimé s'affiche en PKR
4. Cliquer sur **Réinitialiser** pour effacer le formulaire

### 2. Page Visualisations

5 graphiques disponibles dans la sidebar de visualisation :

| Graphique | Description |
|---|---|
| **Scatter** | Prix vs Surface — nuage de points |
| **Distribution** | Histogramme de la distribution des prix |
| **Bar** | Prix moyen selon les caractéristiques |
| **Corrélation** | Heatmap des corrélations entre variables |
| **Évolution** | Tendance des prix (tri par surface) |

### 3. Page Historique

- Affiche toutes les prédictions réalisées dans la session
- Colonne **Modèle** indique quel algorithme a été utilisé
- Bouton **Exporter CSV** pour sauvegarder l'historique
- Bouton **Effacer** pour vider l'historique

### 4. Fonctions du Header

| Bouton | Action |
|---|---|
| 🌙 / ☀️ | Basculer entre mode sombre et mode clair |
| 📂 Charger CSV | Importer un dataset personnalisé |
| ↩️ Déconnexion | Retourner à l'écran de login |

---

## 🏗 Structure des modules

### `ml_engine.py` — Moteur ML

Classe principale : `MLEngine`

```
MLEngine
├── __init__(models_dir, csv_path)    — Initialisation avec chemins auto-résolus
├── load_models()                     — Charge tous les .pkl du dossier models/
├── load_model()                      — Alias de load_models() (compatibilité)
├── set_model(model_name)             — Sélectionne le modèle actif
├── get_available_models()            — Liste les modèles disponibles
├── load_data(csv_path)               — Charge et encode le dataset
├── load_custom_csv(filepath)         — Charge un CSV externe
├── get_price_data()                  — Retourne le DataFrame brut
├── get_correlation_matrix()          — Matrice de corrélation (données encodées)
├── predict(area, bedrooms, …)        — Prédiction avec le modèle actif
├── predict_with_model(model_name, …) — Prédiction sans changer le modèle courant
├── get_model_info()                  — R², MAE, importances du modèle actif
├── get_prediction_history()          — Historique de session
└── save_predictions_to_csv(path)     — Export CSV de l'historique
```

### `app.py` — Interface Graphique

| Classe | Rôle |
|---|---|
| `Theme` | Constantes de couleurs Light / Dark |
| `LoginWindow` | Fenêtre de connexion avec authentification |
| `MainApplication` | Application principale multi-pages |
| `AppLauncher` | Point d'entrée — vérifie les dépendances |

---

## 🐛 Corrections apportées (v2.0)

### `ml_engine.py`

| Type | Correction |
|---|---|
| 🔴 Bug critique | Chemins absolus résolus automatiquement via `os.path.abspath(__file__)` → plus d'erreur `FileNotFoundError` |
| 🔴 Bug | `load_model()` manquait — ajouté comme alias de `load_models()` |
| 🟡 Bug | `get_available_models()` était dupliqué — doublon supprimé |
| 🟡 Bug | `predict_with_model()` appelait `_prepare_input()` inexistant — logique réécrite |
| 🟡 Bug | `get_price_data()` et `get_correlation_matrix()` manquaient — ajoutés |
| 🟡 Bug | `load_custom_csv()` manquait — implémenté |
| 🟡 Bug | `save_predictions_to_csv()` et `get_prediction_history()` manquaient — implémentés |
| 🔁 Modèles | Tous les `.pkl` réentraînés (anciens incompatibles avec scikit-learn actuel) |

### `app.py`

| Type | Correction |
|---|---|
| 🔴 Bug critique | Import de `ml_engine` échouait (mauvais `sys.path`) — `sys.path.insert()` corrigé |
| 🟡 Bug | `_on_mousewheel()` déclarée comme méthode imbriquée avec `self` invalide — corrigé |
| 🟡 Bug | Choix du modèle non connecté à `engine.set_model()` — liaison ajoutée |
| 🟡 Bug | Déconnexion plantait (destruction de widgets inexistants) — gestion d'erreur ajoutée |
| 🟡 Bug | Page "À propos" créait `tech_card` en double — doublon supprimé |
| ✅ Amélioration | Tableau comparatif des performances des modèles dans "À propos" |
| ✅ Amélioration | Colonne "Modèle" ajoutée dans l'historique des prédictions |
| ✅ Amélioration | Prix affiché avec l'unité **PKR** |

---

## 📈 Résultats & Performances

Les modèles ont été évalués par **validation croisée** sur le dataset Housing (545 lignes) :

```
┌─────────────────────┬──────────┬───────────────┐
│ Modèle              │ R² Score │ Classement    │
├─────────────────────┼──────────┼───────────────┤
│ Linear Regression   │  0.6495  │ 🥇 1er        │
│ Random Forest       │  0.6185  │ 🥈 2ème       │
│ KNN                 │  0.5833  │ 🥉 3ème       │
│ Decision Tree       │  0.4152  │    4ème       │
└─────────────────────┴──────────┴───────────────┘
```

> **Note** : Un R² de ~0.65 est raisonnable pour ce dataset de taille modeste (545 logements). Des scores plus élevés nécessiteraient un dataset plus grand ou des features additionnelles (localisation GPS, année de construction, etc.).

---

*ImmoPredict v2.0 — Projet académique · Python / Tkinter / scikit-learn*
