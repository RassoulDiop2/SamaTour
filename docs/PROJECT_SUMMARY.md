# Résumé du projet SamaTour

Ce document est une synthèse automatique du projet SamaTour (backend Django) — but : fournir une carte du code, responsabilités, points d'entrée et recommandations. Il sert aussi de "mémoire" pour l'assistant et pour les contributeurs.

## Structure générale

- Projet Django principal : `backendst` (module de configuration : `backendst/settings.py`, `asgi.py`, `wsgi.py`, `urls.py`).
- Applications Django :
  - `core` (auth / endpoints d'auth probablement)
  - `services` (logique métier des services)
  - `notifications` (notifications)
- Fichiers d'intérêt trouvés :
  - `docker-compose.yml` : définit les services `db` (Postgres 15) et `redis` (Redis 7). Aucun service `web`/`app` n'est défini dans ce compose.
  - `manage.py` : utilitaire Django standard.

## Contenu important observé

- `backendst/settings.py` :
  - Django 5.2.7 (en-tête généré).
  - `INSTALLED_APPS` inclut `rest_framework` et `rest_framework_simplejwt.token_blacklist`.
  - Authentification par JWT (configuration `SIMPLE_JWT` présente).
  - `DATABASES` configuré pour PostgreSQL en lisant les variables d'environnement :
    - `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST` (par défaut `localhost`), `POSTGRES_PORT` (par défaut `5432`).
  - `DEBUG = True` (dev), `SECRET_KEY` présent en clair dans le dépôt (risque de sécurité).

- `docker-compose.yml` :
  - Services :
    - `db`: image `postgres:15`, variables `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, volume `pgdata`, port 5432 exposé.
    - `redis`: image `redis:7`, port 6379 exposé.
  - Avertissement : le fichier contient la clé `version: '3.8'` (obsolète mais sans impact majeur). Le compose n'inclut pas le service `web` (Django) ni un réseau personnalisé.

- Routes principales : `backendst/urls.py` inclut :
  - `path('admin/', admin.site.urls)`
  - `path('api/auth/', include('core.urls'))`
  - `path('api/services/', include('services.urls'))`
  - Remarque : les fichiers `core/urls.py` et `services/urls.py` ne sont pas présents dans le dépôt. `include('core.urls')` et `include('services.urls')` risquent donc d'induire des erreurs si on démarre le serveur.

- Code des apps : `core`, `services`, `notifications` contiennent pour l'instant surtout des stubs (models/views/admin vides). Le squelette existe, la logique métier semble encore à implémenter.

## Points critiques / problèmes détectés

1. Docker daemon inaccessible (message initial de l'utilisateur) — cause externe au code ; voir étapes de diagnostic recommandées.
2. `docker-compose.yml` n'inclut pas le service Django `web` : le compose ne démarre que la DB et Redis, donc une composition complète est manquante.
3. `settings.py` utilise `POSTGRES_HOST` par défaut `localhost` — si vous conteneurisez Django avec Docker Compose, il faut définir `POSTGRES_HOST=db` (ou configurer via ENV) pour que l'application atteigne le conteneur Postgres.
4. `core.urls` et `services.urls` manquants — lancement du serveur provoquera des ImportError s'ils ne sont pas ajoutés.
5. Secrets en clair : `SECRET_KEY` et le mot de passe Postgres `Sam@tourPass123` sont committés dans les fichiers (risque de sécurité). À migrer vers des variables d'environnement ou un vault.
6. Aucun `requirements.txt` ou `pyproject.toml` détecté — impossible de connaître précisément les dépendances et versions (même si `requirements` peut être absent et géré différemment).

## Recommandations immédiates

- Sécurité : retirer `SECRET_KEY` du dépôt et utiliser variables d'environnement pour les déploiements. Changer la clé si ce dépôt est public.
- Docker/compose : ajouter un service `web` dans `docker-compose.yml` (image construite depuis le Dockerfile du projet ou `build: .`) avec ces points :
  - `environment:` inclure `POSTGRES_HOST=db`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`.
  - `depends_on: - db - redis`.
  - Monter volume ou copy du code selon besoin.
- Compléter les fichiers de routes `core/urls.py` et `services/urls.py` ou modifier `backendst/urls.py` pour pointer vers les modules existants.
- Ajouter un `requirements.txt` (par ex. `Django==5.2.7`, `djangorestframework`, `djangorestframework-simplejwt`, etc.) pour reproductibilité.

## Actions possibles que je peux faire pour vous

- Générer un `docs/PROJECT_SUMMARY.md` (fait — ce fichier)
- Proposer et appliquer une modification minimale du `docker-compose.yml` pour y ajouter un service `web` (je peux créer une variante `docker-compose.dev.yml` si vous préférez ne pas toucher l'original).
- Créer un fichier `core/urls.py` et `services/urls.py` de base pour que `include()` fonctionne pendant le développement (routes vides ou endpoints d'exemple).
- Supprimer la ligne `version:` de `docker-compose.yml` pour éviter l'avertissement.
- Lancer des diagnostics Docker depuis votre machine (vous devez exécuter les commandes) et m'envoyer les sorties ; je pourrai vous aider à démarrer Docker Desktop ou corriger DOCKER_HOST.

## Checklist courte (pour mise en route local/dev)

- [ ] S'assurer que Docker Desktop (ou autre daemon) est démarré.
- [ ] Installer dépendances dans virtualenv: `pip install -r requirements.txt` (ou `pip install Django djangorestframework djangorestframework-simplejwt`).
- [ ] Créer/compléter `core/urls.py` et `services/urls.py`.
- [ ] Lancer `python manage.py migrate` puis `python manage.py runserver`.
- [ ] Si vous voulez tout dockeriser : ajouter `web` dans `docker-compose.yml`, puis `docker compose up -d --build`.

## Notes / remarques finales

Le code source actuel est surtout un squelette Django avec configuration REST/JWT et un compose qui instancie uniquement la base de données et Redis. Le PDF joint (`Projet_SamaTour_Complet.pdf`) a été référencé comme documentation d'architecture — il peut contenir des informations métier importantes; je peux extraire et résumer son texte si vous le souhaitez.

---

Fichier généré automatiquement par l'assistant pour aider la navigation et la découverte du projet.
