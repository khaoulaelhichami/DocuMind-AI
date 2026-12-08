# DocuMind AI

**Intelligent Document Management System**

Version: 1.0.0

## 1. Project Description

DocuMind AI is an intelligent document management system designed to organize, store, process, and manage documents using modern technologies.

## 2. Technologies Used

- Python 3.12
- FastAPI
- Uvicorn
- SQLAlchemy
- PostgreSQL 17
- Psycopg
- Pydantic Settings

## 3. Project Structure

```text
DocuMind-AI/
│
├── app/
│   ├── __init__.py
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   ├── services/
│   └── core/
│       ├── __init__.py
│       └── config.py
│
├── venv/
├── main.py
├── database.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## 4. Backend Configuration

The project configuration is managed using Pydantic Settings.

The `.env` file contains environment variables such as:

- PROJECT_NAME
- DATABASE_URL

Sensitive information is stored outside the Python source code.

## 5. Database Configuration

- Database Management System: PostgreSQL 17
- Database Name: documind_db
- Database Port: 5432
- ORM: SQLAlchemy
- Database Driver: Psycopg

The database connection was successfully tested using:

```sql
SELECT 1;
```

Result:

```text
PostgreSQL connected: 1
```

## 6. FastAPI Application

The backend application is initialized in `main.py`.

The first API endpoint is:

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Check API status |

Response:

```json
{
    "message": "Welcome to DocuMind AI API",
    "status": "Running"
}
```

## 7. Running the Application

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

## 8. API Documentation

FastAPI Swagger documentation:

http://127.0.0.1:8000/docs

OpenAPI JSON:

http://127.0.0.1:8000/openapi.json

## 9. Security

The `.gitignore` file excludes:

- `.env`
- `venv/`
- `__pycache__/`
- `*.pyc`

This prevents sensitive configuration files and unnecessary generated files from being tracked by Git.

## 10. Completed Tasks

### Task 04 — Environment Setup
- Python environment configured.
- PostgreSQL installed and configured.
- Required dependencies installed.
- Database created.
- Tesseract OCR installed.

### Task 05 — Backend Structure
- Backend folder structure created.
- Configuration management implemented.
- Environment variables configured.
- SQLAlchemy database connection configured.
- PostgreSQL connection tested successfully.
- `.gitignore` configured.
- FastAPI application initialized.
- Swagger API documentation verified.

---

**Project Status:** Backend foundation successfully configured.
## TASK 06 — Développement de l'API REST avec FastAPI

### Description
Développer une API REST avec FastAPI pour assurer la communication entre le frontend React et le backend DocuMind AI.

### Travail réalisé
- Configuration de FastAPI.
- Organisation des routes et des endpoints API.
- Création des endpoints nécessaires.
- Configuration du middleware CORS pour autoriser les requêtes du frontend React.
- Gestion des erreurs HTTP.
- Documentation automatique des endpoints avec Swagger UI.

### Tests effectués
- Démarrage de l'API avec Uvicorn.
- Vérification de l'accès aux endpoints.
- Test de l'endpoint `/`.
- Test de l'endpoint `/api/v1/health`.
- Vérification de la documentation Swagger UI.
- Vérification de la gestion des erreurs HTTP.
- Configuration et vérification de CORS.

### Résultat
L'API REST FastAPI est configurée et accessible. Les endpoints sont documentés et peuvent être testés avec Swagger UI.
## TASK 07 — Développement du module d'importation des documents

### Description
Développer un endpoint permettant l'importation des documents dans le système DocuMind AI.

### Travail réalisé
- Création de l'endpoint `POST /api/v1/documents/upload`.
- Acceptation des fichiers PDF, PNG et JPG.
- Vérification des extensions et des types MIME.
- Vérification de la signature réelle des fichiers.
- Vérification des fichiers vides.
- Limitation de la taille des fichiers à 5 MB.
- Gestion des erreurs d'importation.
- Retour d'une réponse confirmant l'importation.

### Tests effectués
- Importation PDF : 200 OK.
- Importation PNG : 200 OK.
- Importation JPG : 200 OK.
- Refus des fichiers TXT : 400 Bad Request.
- Refus des fichiers vides : 400 Bad Request.
- Refus des fichiers dépassant 5 MB : 413 Request Entity Too Large.
- Refus des fichiers dont le contenu ne correspond pas à l'extension : 400 Bad Request.

### Résultat attendu
L'utilisateur peut importer des documents valides. Les formats non supportés et les fichiers invalides sont refusés avec des messages d'erreur adaptés.
## TASK 08 — Extraction du texte avec OCR

### Description
Développer un module d'extraction automatique de texte à partir des documents PDF et des images en utilisant PyMuPDF et Tesseract OCR.

### Travail réalisé
- Intégration de la bibliothèque PyMuPDF pour extraire le texte des fichiers PDF.
- Installation et configuration de Tesseract OCR.
- Configuration des langues arabe, française et anglaise.
- Développement de l'extraction de texte à partir des images PNG et JPG.
- Prise en charge des PDF contenant plusieurs pages.
- Utilisation de l'OCR pour les pages PDF scannées ne contenant pas de texte extractible.
- Création de l'endpoint `POST /api/v1/documents/extract-text`.
- Retour du texte extrait au Backend au format JSON.
- Gestion des erreurs lorsqu'aucun texte n'est détecté.

### Tests effectués
- Extraction d'un PDF : 200 OK.
- Extraction d'un PDF de plusieurs pages : 200 OK.
- Extraction d'une image PNG : 200 OK.
- Image sans texte : 422 Unprocessable Entity.

### Résultat
Le module OCR permet d'extraire le texte des documents PDF et des images, de traiter les documents multipages et de signaler les erreurs d'extraction.
**TASK 09 — Gestion et stockage des documents**

**Travail réalisé :**

- Mise en place d'un système de stockage local dans `storage/documents`.
- Création du modèle SQLAlchemy `Document`.
- Génération d'un identifiant unique UUID pour chaque document.
- Enregistrement des métadonnées dans PostgreSQL.
- Développement de l'endpoint d'upload avec stockage physique.
- Développement d'un endpoint de récupération des documents.
- Développement d'un endpoint de suppression des documents et de leurs métadonnées.

**Tests effectués :**

- Upload : 200 OK.
- Retrieval : 200 OK.
- Delete : 200 OK.
- Vérification du stockage physique.
- Vérification de l'enregistrement dans PostgreSQL.
- Vérification de la suppression du fichier et de ses métadonnées.

**Résultat :** Tous les tests effectués sont réussis.
## Task 10 – Classification automatique des documents

### Objectif
Développer un système intelligent permettant de classifier automatiquement les documents selon leur contenu.

### Travail réalisé
- Création d'un dataset contenant 51 exemples répartis en 4 catégories : CV, Facture, Contrat et Autre.
- Entraînement d'un modèle de Machine Learning avec TF-IDF et Logistic Regression.
- Évaluation du modèle et sauvegarde du modèle entraîné.
- Intégration du service de classification dans FastAPI.
- Extraction du texte des documents à l'aide du module OCR.
- Ajout de l'endpoint `POST /api/v1/documents/classify`.
- Retour de la catégorie prédite et du score de confiance.

### Tests réalisés

| Document testé | Catégorie obtenue | Score de confiance | Résultat |
|---|---|---:|---|
| CV | CV | 36.21 % | Réussi |
| Facture | Facture | 39.97 % | Réussi |
| Contrat | Contrat | 45.17 % | Réussi |
| TP Spring MVC | Autre | 29.62 % | Réussi |

Tous les tests de l'endpoint ont retourné le code HTTP `200 OK`.

### Critères d'acceptation
- Reconnaissance des catégories CV, Facture et Contrat.
- Classification des documents inconnus dans la catégorie Autre.
- Retour de la catégorie et du score de confiance.
- Intégration fonctionnelle avec l'API FastAPI.

### Statut
**Terminé – Tests fonctionnels réussis.**

**Remarque :** Le dataset contient 51 exemples. Les performances obtenues restent préliminaires et nécessitent une validation sur un dataset plus large.
### Task 12 – Extraction des informations structurées

**Objectif :**
Développer un service permettant d'extraire automatiquement les informations importantes des documents selon leur type et de retourner les résultats sous format JSON.

**Travail réalisé :**
- Définition des champs à extraire selon le type de document : CV, Facture, Contrat et Autre.
- Extraction du prénom et du nom.
- Extraction des adresses e-mail.
- Extraction des dates.
- Extraction des montants financiers (DH, MAD, EUR, etc.).
- Gestion des champs manquants.
- Génération d'un résultat structuré au format JSON.
- Intégration du service dans l'API FastAPI.
- Création de l'endpoint `POST /api/v1/documents/extract-information`.
- Utilisation de l'OCR pour récupérer le texte et du service de classification pour identifier le type du document.

**Tests réalisés :**

1. **Test CV :**
   - Classification correcte : CV.
   - Extraction du prénom et du nom.
   - Extraction de l'adresse e-mail.
   - Retour des dates sous forme de liste.

2. **Test Facture :**
   - Classification correcte : Facture.
   - Extraction de l'adresse e-mail.
   - Extraction des dates.
   - Extraction des montants financiers.

**Résultat :**
Les deux tests effectués via Swagger ont retourné le code HTTP `200 OK` avec les informations extraites au format JSON.

**Critères d'acceptation :**
- Les champs sont sélectionnés selon le type du document.
- Les informations disponibles sont extraites automatiquement.
- Les champs absents sont gérés sans provoquer d'erreur.
- Le résultat est retourné sous format JSON.
- L'endpoint fonctionne correctement via Swagger.

**Statut :** Terminé
### Task 13 — Automatic Document Summarization

**Travail réalisé :**

- Développement d'un service de résumé automatique dans `summarization_service.py`.
- Implémentation d'une méthode de résumé extractif (*Extractive Text Summarization*) basée sur la fréquence des mots et un système de scoring.
- Identification des informations importantes selon le contenu du document (CV, facture, etc.).
- Adaptation du nombre de phrases sélectionnées à la longueur du document.
- Gestion des documents vides ou contenant un texte insuffisant.
- Intégration du service dans FastAPI via l'endpoint `POST /api/v1/documents/summarize`.
- Extraction du texte des fichiers PDF et images à l'aide de l'OCR.

**Tests réalisés :**
- Génération d'un résumé pour un CV : réussi.
- Génération d'un résumé pour une facture : réussi.
- Vérification de l'adaptation de la longueur : implémentée.
- Gestion du texte insuffisant : HTTP 422.
- Vérification du texte vide : réussie au niveau du service Python.
- Test de l'endpoint via Swagger : HTTP 200.

**Résultat :** Service de résumé automatique intégré et testé avec succès.

**Remarque :** La méthode utilisée est extractive et basée sur des règles heuristiques, sans modèle pré-entraîné.


 **Task 14-Conception et développement de l'interface React**
Développement de l’interface utilisateur avec React.js : création des pages Dashboard, Upload, Documents et Results, mise en place de la navigation avec React Router, intégration des API FastAPI et affichage des résultats de classification, extraction d’informations, résumé automatique et analyse NLP.
**Task 15 -Développement du Dashboard et affichage des résultats**
**Objectif :** Développer un tableau de bord permettant de consulter les documents importés et leurs résultats d'analyse.

**Travail réalisé :**
- Création d'un Dashboard dynamique.
- Affichage du nombre total de documents.
- Affichage des documents analysés et en attente.
- Affichage des erreurs de chargement des analyses.
- Présentation des documents récents avec leur nom, type, catégorie, date et statut.
- Création d'une page de détails pour chaque document.
- Affichage des informations extraites automatiquement.
- Affichage du résumé généré par le système.
- Intégration du Frontend React avec les API FastAPI.
- Amélioration de la navigation et de l'interface utilisateur.

**Résultat :** Le Dashboard permet de visualiser les documents importés et de consulter leurs résultats d'analyse.
**Task 16 -Intégration Frontend et Backend**
### Réalisation – Intégration Frontend et Backend

- Intégration du Frontend React avec le Backend FastAPI.
- Configuration des appels HTTP avec Fetch API.
- Connexion de la fonctionnalité d'importation des documents.
- Intégration des endpoints d'analyse : classification, extraction des informations, résumé et analyse NLP.
- Récupération et affichage des résultats depuis le Backend.
- Mise en place des indicateurs de chargement (Loading).
- Gestion des erreurs de communication entre le Frontend et le Backend avec des messages explicites.
- Centralisation des requêtes API dans le fichier `api.js`.

**Tests réalisés :**
- Test d'importation des documents.
- Test des fonctionnalités d'analyse.
- Vérification de l'affichage des résultats.
- Test de gestion des erreurs lorsque le Backend est arrêté.

**Résultat :** Intégration Frontend/Backend fonctionnelle et tests réussis.
### Task 17– Intégration complète des modules IA

- Intégration du module OCR pour l'extraction du texte des documents PDF et images.
- Connexion du module de classification pour identifier automatiquement le type de document.
- Intégration du module d'extraction des informations structurées.
- Intégration des modules de résumé et de traitement NLP : nettoyage, normalisation, segmentation et identification des éléments importants.
- Orchestration des différents modules dans un workflow unique via l'endpoint `POST /api/v1/documents/{document_id}/process`.
- Regroupement des résultats (catégorie, confiance, informations extraites, résumé et résultats NLP) dans une réponse JSON cohérente.
- Sauvegarde des résultats d'analyse dans PostgreSQL.
- Mise en place d'un endpoint permettant de consulter les résultats sauvegardés.
- Gestion des erreurs avec des réponses HTTP appropriées (404, 422 et 500).

**Tests réalisés :**
- Test complet du traitement d'un CV PDF via Swagger.
- Vérification des résultats de classification, d'extraction, de résumé et d'analyse NLP.
- Vérification de la sauvegarde et de la récupération des résultats depuis PostgreSQL.
- Test d'un document inexistant : réponse HTTP 404.

**Résultat :** Workflow complet d'intégration des modules IA fonctionnel et tests principaux réussis.
**Task 18-### Réalisation – Tests fonctionnels et correction des bugs**

- Réalisation des tests fonctionnels des principales fonctionnalités de DocuMind AI.
- Vérification de l'importation des fichiers PDF depuis l'interface Frontend.
- Vérification de l'extraction du texte avec le module OCR.
- Test de la classification automatique des documents.
- Vérification de l'extraction des informations structurées.
- Test de la génération automatique des résumés.
- Vérification de la communication entre le Frontend React et le Backend FastAPI.
- Vérification de l'affichage des résultats d'analyse dans l'interface utilisateur.

**Résultats des tests :**
- Upload : PASS (200 / importation réussie).
- OCR : PASS (200 / texte extrait).
- Classification : PASS (200 / catégorie CV).
- Extraction structurée : PASS (200 / informations récupérées).
- Résumé : PASS (200 / résumé généré).
- Application complète : PASS (résultats affichés correctement).

**Remarques :**
Quelques améliorations non bloquantes ont été identifiées concernant l'extraction des dates et la qualité du résumé.

**Résultat final :** Les fonctionnalités principales ont été testées avec succès et aucun bug bloquant n'a été constaté durant les tests réalisés.
---

## 11. Frontend Installation and Configuration

The frontend is developed using React and Vite.

### Prerequisites
- Node.js
- npm
- Backend configured and running

### Installation

Open a terminal in the frontend directory:

```powershell
cd frontend
npm install
```

### Start the Frontend

```powershell
npm run dev
```

Open the URL displayed by Vite, usually:

`http://localhost:5173`

### Production Build

```powershell
npm run build
```

The generated production files are stored in `frontend/dist`.

## 12. User Guide

### 1. Start the application
- Start PostgreSQL.
- Start the FastAPI backend.
- Start the React frontend.

### 2. Import a document
- Open the application in the browser.
- Navigate to the Upload page.
- Select a PDF, PNG or JPG document.
- Submit the document.
- Wait for the upload confirmation.

### 3. View documents
- Open the Documents page.
- View the documents stored in the application.
- Select a document to access its available operations.

### 4. Analyze a document
The application supports the following processing operations:
- OCR text extraction.
- Automatic document classification.
- Structured information extraction.
- Automatic summarization.
- NLP text analysis.

### 5. View analysis results
- Open the Results page or the relevant document analysis.
- Review the classification, extracted information, summary and NLP results.

### 6. Delete a document
- Select the document from the Documents page.
- Use the delete operation when available.
- Confirm that the document is no longer listed.

## 13. Task 19 — Security, Optimization and Documentation

### File Validation
- Allowed extensions: PDF, PNG, JPG and JPEG.
- MIME type validation.
- MIME type and extension consistency checks.
- File signature validation.
- Empty file rejection.
- Maximum upload size: 5 MB.
- Bounded file reading to avoid loading oversized files entirely into memory.

### Document Storage Protection
- Documents are stored in the backend storage directory.
- UUID-based filenames are used instead of original filenames.
- Original filenames are reduced to their basename before storage.
- Files are created exclusively to avoid overwriting existing files.
- Stored files are not exposed through a public static directory.
- Database failures trigger cleanup of the stored file.

### Error Handling
- A centralized handler manages unexpected server errors.
- Unexpected errors are logged on the server.
- Generic error messages are returned to clients without exposing internal exception details.
- Expected HTTP errors keep their appropriate status codes.

### CORS Configuration
- Cross-Origin Resource Sharing is restricted to the local frontend origins.
- Allowed HTTP methods are limited to GET, POST and DELETE.
- Allowed request headers are restricted to Content-Type.

### Configuration and Sensitive Data
- Environment configuration is kept outside the source code in `.env`.
- `.env`, virtual environments, generated files and stored documents are excluded through `.gitignore`.

### Security Limitations
Authentication and user authorization are not implemented yet. The application is intended for local development and testing and should not be exposed publicly without additional security controls.

### Tests Performed
- Valid PDF upload: PASS (HTTP 200).
- Unsupported file extension: PASS (HTTP 400).
- File exceeding 5 MB: PASS (HTTP 413).
- Upload after storage improvements: PASS (HTTP 200).
- Python syntax checks for modified backend files: PASS.
- Centralized unexpected error handling: PASS (generic HTTP 500 response).

### Result
File validation, safer document storage, centralized error handling, CORS restrictions and project documentation have been implemented and tested.
**Task 19-Réalisation — Sécurisation, optimisation et documentation**

- Renforcement de la validation des fichiers importés : extension, MIME type, signature, taille maximale de 5 MB et rejet des fichiers vides.
- Limitation de la lecture des fichiers pour éviter le chargement de fichiers trop volumineux.
- Amélioration de la sécurité du stockage avec des noms UUID et une protection contre l'écrasement des fichiers.
- Mise en place d'une gestion centralisée des erreurs avec journalisation côté serveur.
- Restriction de la configuration CORS aux origines du frontend local.
- Protection des fichiers sensibles avec `.gitignore`.
- Mise à jour du README avec les instructions d'installation, de configuration et d'exécution.
- Ajout d'un guide utilisateur.
- Vérification du build de production React/Vite.
- Vérification de la syntaxe des principaux fichiers Python.

**Résultats des tests :**
- Upload valide : PASS (200).
- Fichier non autorisé : PASS (400).
- Fichier supérieur à 5 MB : PASS (413).
- Gestion centralisée des erreurs : PASS (500 générique).
- Frontend build : PASS.
- Backend syntax check : PASS.
- Vérification `.gitignore` : PASS.

**Limitation :** L'authentification et l'autorisation des utilisateurs ne sont pas encore implémentées.

**Résultat :** Les principales mesures de sécurisation, d'optimisation et de documentation ont été réalisées et vérifiées.
**Réalisation : Tests fonctionnels et validation de l'application DocuMind AI**

- Vérification du fonctionnement du Dashboard.
- Test de l'importation et du stockage des documents.
- Vérification de l'affichage et de la synchronisation des documents.
- Test de la navigation entre les différentes pages.
- Validation de la classification automatique.
- Test de l'extraction des informations.
- Validation du résumé automatique.
- Test de l'analyse NLP.
- Vérification de l'intégration entre le frontend React et le backend FastAPI.

**Résultat :** Les fonctionnalités testées sont opérationnelles et les résultats attendus sont affichés correctement.


