# Rapport de Projet : Configuration Django - MonProjet

## 1. Étapes suivies
Pour réaliser ce projet, j'ai suivi les étapes suivantes :
* **Environnement** : Création d'un environnement virtuel `venv` et installation de Django.
* **Initialisation** : Création du projet `MonProjet` et de l'application `monapp`.
* **Configuration** : Ajout de l'application dans `settings.py`, configuration des dossiers `templates` et `static`, et réglage de la langue en Français.
* **Développement** :
    * Création des vues dans `views.py` (Accueil, À propos, Contact).
    * Mise en place du système d'URLs (projet et application).
    * Design du layout via l'héritage de templates (`base.html`).
    * Intégration du design CSS personnalisé (thème Rose et Blanc de lait).

## 2. Difficultés rencontrées
* **Héritage de templates** : J'ai rencontré une erreur `TemplateSyntaxError` car j'avais laissé des blocs `{% block content %}` en double (notamment dans les commentaires HTML). J'ai appris que Django ne permet qu'une seule instance de chaque bloc par fichier enfant.
* **CSS** : j'ai eu un probleme de d'affiche. Tous les 3 pages s'affiche de la meme maniere. je n'ai pas pu le regler.


## 3. Fonctionnalités implémentées
* **Navigation dynamique** : Un menu cohérent présent sur toutes les pages via le fichier de base.
* **Design Personnalisé** : 
    * Titre d'accueil géant avec dégradé rose et animation.
    * Utilisation d'émojis stylisés.
    * Formulaire de contact statique élégant.
