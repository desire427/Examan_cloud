# 🏠 ImmoScan — Système de Prédiction Immobilière IA sur AWS

[![AWS Academy](https://img.shields.io/badge/AWS-Academy%20Cloud%20Foundations-orange?logo=amazon-aws)](https://aws.amazon.com/training/awsacademy/)
[![Django](https://img.shields.io/badge/Backend-Django%20REST-green?logo=django)](https://www.djangoproject.com/)
[![Scikit-Learn](https://img.shields.io/badge/ML-Random%20Forest-blue?logo=scikitlearn)](https://scikit-learn.org/)

## Présentation du Projet (P-02)
Dans le cadre du module **AWS Academy Cloud Foundations** à l'ISI Dakar, ce projet vise à résoudre le manque de transparence du marché immobilier en Afrique subsaharienne. 

**ImmoScan** est une application web de bout en bout qui utilise un modèle de Machine Learning (**Random Forest**) pour estimer la valeur des biens immobiliers à Dakar en XOF. L'architecture est entièrement déployée sur AWS, respectant les piliers du *Well-Architected Framework*.

---

## Architecture Cloud
L'infrastructure a été conçue pour séparer strictement les couches de présentation, de calcul et de données.

*   **Réseau (VPC) :**
    *   CIDR : `10.0.0.0/16`
    *   **Subnet Public (`10.0.1.0/24`) :** Héberge l'instance EC2 (Serveur API).
    *   **Subnet Privé (`10.0.2.0/24`) :** Héberge la base de données RDS MySQL (Inaccessible depuis Internet).
*   **Calcul :** Instance Amazon EC2 `t3.micro` sous Ubuntu Server.
*   **Stockage :** 
    *   Amazon S3 pour le modèle sérialisé (`.pkl`) et les fichiers statiques.
    *   Amazon RDS MySQL pour l'historique des prédictions.
*   **Sécurité :** Utilisation de **IAM Roles** pour l'accès EC2 vers S3 (zéro credential hardcodé).

---

## Stack Technique

| Composant | Technologie |
| :--- | :--- |
| **Backend** | Python 3.12 / Django REST Framework |
| **Frontend** | HTML5 / Tailwind CSS (Hébergé sur S3) |
| **Machine Learning** | Scikit-Learn (Random Forest Regressor) |
| **Base de Données** | Amazon RDS MySQL 8.0 |
| **Monitoring** | AWS CloudWatch (Logs & Metrics) |

---

## 🧠 Modèle de Machine Learning
*   **Dataset :** Ames Housing / Kaggle House Prices (adapté au marché local).
*   **Algorithme :** Random Forest Regressor.
*   **Caractéristiques (8 colonnes) :**
    1. `surface_m2` : Surface habitable.
    2. `qualite` : Note de 1 à 10.
    3. `annee_construction`.
    4. `surface_sous_sol`.
    5. `nb_salles_bain`.
    6. `nb_parking`.
    7. `nb_pieces`.
    8. `surface_terrain`.
*   **Performance :** $R^2 \approx 0.82$ | MAE calibré pour le marché dakarois.

---