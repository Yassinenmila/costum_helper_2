# SDMS — Smart Delivery Management System

API de gestion de livraisons : utilisateurs, clients, livreurs, zones, destinataires, colis et historique.

**Stack :** Python 3.12 · FastAPI · SQLAlchemy 2.0 Async · PostgreSQL · Alembic · Docker Compose

---

## 1. Architecture

Chaque module suit le même chemin, du plus simple au plus bas niveau :

```mermaid
graph LR
    Client[Requête HTTP] --> Router[router.py : reçoit la requête]
    Router --> Service[service.py : logique métier]
    Service --> Repository[repository.py : requêtes SQL]
    Repository --> DB[(PostgreSQL via AsyncSession)]
    Service --> Mapper[mapper.py : modèle → réponse JSON]
    Mapper --> Router
```

| Couche | Responsabilité | Exemple |
|---|---|---|
| `router.py` | Définit l'URL, reçoit les données, appelle le service | `GET /api/v1/zones/1` |
| `service.py` | Vérifie les règles métier, lève les erreurs HTTP | « Zone introuvable », « Le poids doit être positif » |
| `repository.py` | Parle à la base avec `select` / `add` / `commit` | `get_by_id`, `get_all`, `create`, `update`, `delete` |
| `mapper.py` | Convertit un modèle SQLAlchemy en schéma Pydantic | `ZoneResponse.model_validate(zone)` |
| `models.py` | Définit la table SQLAlchemy | `class Zone(Base)` |
| `schemas.py` | Définit les données entrantes et sortantes | `ZoneCreate`, `ZoneUpdate`, `ZoneResponse` |

**Fichiers de base (`app/core/`) :**

| Fichier | Rôle |
|---|---|
| `config.py` | Lit `.env` (`Settings`), convertit `+psycopg` en `+asyncpg`, clés JWT |
| `database.py` | `engine`, `SessionLocal`, `Base`, `get_db()` |
| `dependencies.py` | `get_current_user`, `require_roles` (définis mais non utilisés, voir §5) |
| `security.py` | Hachage Argon2 (`pwdlib`), création et décodage des tokens JWT |
| `exceptions.py` | `AppException`, `NotFoundException`, `ConflictException`, `BadRequestException`, `UnauthorizedException`, `ForbiddenException` |
| `exception_handlers.py` | Transforme ces exceptions en réponses JSON |
| `logger_config.py` | Configuration des logs |

---

## 2. Démarrage

1. Copier `.env.example` vers `.env` (déjà présent) et renseigner `POSTGRES_*`, `DATABASE_URL`, `JWT_SECRET_KEY`.
   - `DATABASE_URL` peut rester en `postgresql+psycopg://...` : `config.py` le convertit automatiquement en `postgresql+asyncpg://` au démarrage. `.env` n'a pas besoin d'être modifié.
2. Lancer la stack :
   ```bash
   docker compose up --build
   ```
3. Documentation interactive : `http://localhost:8000/swagger` (Redoc : `/redoc`, schéma : `/openapi.json`).

**Base de données :** PostgreSQL 17 dans le conteneur `sdms_db`, accessible à l'hôte `db:5432` depuis le conteneur `api`.
En dehors de Docker, l'hôte `db` ne se résout pas : le démarrage de l'API fonctionne, mais les requêtes SQL échouent jusqu'à ce que la base soit joignable.

**Migration existante :** `alembic/versions/801092b1b510_create_sdms_tables.py` crée les 7 tables (`users`, `zones`, `clients`, `livreurs`, `destinataires`, `colis`, `historiques`). `alembic/env.py` est configuré en mode async ; aucune migration n'a été lancée automatiquement.

**Dépendances à installer en local :** `pip install -r requirements.txt` (dans un environnement virtuel).

---

## 3. Fonctionnalités principales

### 3.1 Routes disponibles (20 chemins)

| Module | Routes |
|---|---|
| Accueil | `GET /` |
| Authentification | `POST /api/v1/auth/login` |
| Utilisateurs | `GET/POST /api/v1/users/`, `GET/PUT/DELETE /api/v1/users/{user_id}` |
| Zones | `GET/POST /api/v1/zones/`, `GET/PUT/DELETE /api/v1/zones/{zone_id}` |
| Clients | `GET/POST /api/v1/clients/`, `GET/PUT/DELETE /api/v1/clients/{client_id}` |
| Livreurs | `GET/POST /api/v1/livreurs/`, `GET/PUT/DELETE /api/v1/livreurs/{livreur_id}` |
| Destinataires | `GET/POST /api/v1/destinataires/`, `GET/PUT/DELETE /api/v1/destinataires/{destinataire_id}` |
| Colis | `GET/POST /api/v1/colis/`, `GET /api/v1/colis/client/{client_id}`, `GET /api/v1/colis/livreur/{livreur_id}`, `GET /api/v1/colis/zone/{zone_id}`, `GET/PUT/DELETE /api/v1/colis/{colis_id}` |
| Historique | `GET/POST /api/v1/historiques/`, `GET /api/v1/historiques/colis/{colis_id}`, `GET /api/v1/historiques/{historique_id}` |

### 3.2 Exemple : création d'un colis

```mermaid
sequenceDiagram
    participant C as Client
    participant R as colis/router.py
    participant S as colis/service.py
    participant Repo as repositories
    participant DB as PostgreSQL
    C->>R: POST /api/v1/colis/
    R->>S: create_colis(data)
    S->>Repo: vérifie client, destinataire, zone (get_by_id)
    Repo->>DB: SELECT
    S->>Repo: ColisRepository.create(colis_data)
    Repo->>DB: INSERT + COMMIT
    S-->>R: ColisResponse
    R-->>C: 201 JSON
```

Règles métier dans `ColisService` :
- `poids <= 0` → **400** « Le poids doit être positif ».
- `client_id`, `destinataire_id` ou `zone_id` inexistant → **404** « Client introuvable » / « Destinataire introuvable » / « Zone introuvable ».
- À la modification, `livreur_id` et `zone_id` sont vérifiés seulement s'ils sont fournis ; `livreur_id: null` désassigne le livreur.
- `statut` par défaut `"CREE"`, `priorite` par défaut `"NORMALE"` (valeurs aussi définies par la base).

### 3.3 Exemple : connexion

`POST /api/v1/auth/login` avec un formulaire OAuth2 (`username` = email, `password`) :

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -d "username=admin@sdms.com&password=secret"
```

Réponse : `{"access_token": "...", "token_type": "bearer"}`.
Le token JWT (HS256, 30 minutes par défaut) contient `sub` (id), `role` et `exp`.
Mot de passe haché avec Argon2 via `pwdlib` (`get_password_hash` / `verify_password`).

### 3.4 Exemple : lecture d'une ressource

```mermaid
sequenceDiagram
    participant C as Client
    participant R as zones/router.py
    participant S as zones/service.py
    participant Repo as zones/repository.py
    participant DB as PostgreSQL
    C->>R: GET /api/v1/zones/1
    R->>S: get_zone(1)
    S->>Repo: get_by_id(1)
    Repo->>DB: SELECT zones WHERE id = 1
    DB-->>Repo: Zone ou None
    Repo-->>S: Zone
    S-->>R: ZoneResponse (mapper)
    R-->>C: 200 {"id": 1, "nom": "...", "code_postal": "..."}
```

### 3.5 Relations entre les tables

```mermaid
erDiagram
    User ||--o| Client : "1 profil"
    User ||--o| Livreur : "1 profil"
    Zone ||--o{ Livreur : "affecte"
    Client ||--o{ Colis : "expédie"
    Destinataire ||--o{ Colis : "reçoit"
    Livreur ||--o{ Colis : "livre"
    Zone ||--o{ Colis : "couvre"
    Colis ||--o{ Historique : "trace"
```

---

## 4. Gestion des erreurs

Toutes les erreurs passent par `app/core/exception_handlers.py`, enregistré dans `app/main.py`.

**Format JSON commun :**
```json
{
  "success": false,
  "message": "Zone introuvable",
  "path": "/api/v1/zones/99"
}
```
La réponse 422 ajoute `"details"` avec la liste des champs invalides.

| Code | Origine | Message / cas |
|---|---|---|
| **400** | `BadRequestException` | « Le poids doit être positif » |
| **401** | `AuthService.login` | « Email ou mot de passe incorrect » |
| **401** | `get_current_user` | « Token invalide ou expiré » (non branché, voir §5) |
| **403** | `require_roles` | « Vous n'avez pas les permissions nécessaires » (non branché) |
| **404** | `NotFoundException` | « Utilisateur introuvable », « Zone introuvable », « Client introuvable », « Livreur introuvable », « Destinataire introuvable », « Colis introuvable », « Historique introuvable » |
| **404** | `StarletteHTTPException` | Route inexistante (`Not Found`) |
| **405** | `StarletteHTTPException` | Méthode non autorisée (`Method Not Allowed`) |
| **409** | `ConflictException` | « Cet email est déjà utilisé » (création ou modification d'un utilisateur) |
| **422** | `RequestValidationError` | « Erreur de validation des données » + `details` |
| **500** | `global_exception_handler` | « Une erreur interne est survenue » (loggée avec la trace complète) |

**Chemin d'une erreur métier :**

```mermaid
graph LR
    Service[service.py : raise NotFoundException] --> Handler[exception_handlers.py : app_exception_handler]
    Handler --> Reponse[JSON 404 success=false]
```

`app/core/exceptions.py` définit aussi `UnauthorizedException` (401) et `ForbiddenException` (403), disponibles mais non utilisées pour l'instant.

---

## 5. Erreurs connues et points à améliorer

Classés par priorité (état actuel du projet) :

### Priorité 1 — Sécurité
1. **Aucune authentification sur les routes CRUD.** `get_current_user` et `require_roles` existent dans `app/core/dependencies.py` mais ne sont utilisés par aucun endpoint : toutes les données sont lisibles et modifiables sans token. Seul `/api/v1/auth/login` est actif.
2. **Suppressions avec clés étrangères.** Supprimer un `User`, une `Zone`, un `Client`, un `Destinataire` ou un `Livreur` encore référencé provoque une `IntegrityError` PostgreSQL → **500** (pas de `ondelete="CASCADE"`, pas de vérification préalable).
3. **Créations dans les autres modules.** `clients.user_id`, `livreurs.user_id`, `livreurs.zone_id` et `historiques.colis_id` ne sont pas vérifiés avant insertion : un ID inexistant donne **500** (seul `colis` est vérifié aujourd'hui).

### Priorité 2 — Simplicité / duplication
4. **Code répété 7 fois.** Les 7 `repository.py` (CRUD identique), les 7 `mapper.py` (`model_validate`) et les 7 `router.py` sont quasi identiques (~900 lignes sur 2 578).
5. **Code inutile dans `ColisService`.** `colis_data.setdefault("statut", "CREE")` et `setdefault("priorite", "NORMALE")` ne font rien : `ColisCreate` n'a pas `statut`, a toujours `priorite`, et la base a déjà `server_default`.
6. **Pas de pagination** sur les `GET /` : toutes les lignes sont renvoyées (`app/shared/pagination.py` est vide).

### Priorité 3 — Propreté
7. `app/main.py` renvoie un message de test sur `/` : `"Smart Delivery Management System API tatatatatatatattaattaatta"`.
8. `shemas.sql` est obsolète et ne correspond pas à la migration Alembic (`historiques_livraison` au lieu de `historiques`, `email VARCHAR(150)` au lieu de 255).
9. Dossiers et fichiers vides : `app/modules/chatbot/`, `app/shared/pagination.py`.
10. Noms : dossier `app/modules/livreures` vs modèle `Livreur`, `colis_to_schemas` vs `zones_to_schema`, commentaire `# app/core/logger_config.py`, espacement `id:Mapped [int]` dans `users/models.py`.
11. `User.password` pourrait s'appeler `hashed_password` (nécessiterait une migration).
12. Aucune suite de tests automatisée : seul `test_db.py` (script de vérification de connexion `SELECT 1`, à lancer dans l'environnement Docker).

---

## 6. Historique des améliorations déjà appliquées

- **P0** : `get_db`, URL async automatique dans `config.py`, clés JWT centralisées dans `Settings`, renommage `auth/shemas.py` → `schemas.py`, inclusion du router auth, dépendances Python complétées, `alembic/env.py` et `test_db.py` en async, `role` par défaut `"CLIENT"` à la création d'utilisateur.
- **P1.1** : `ValueError` remplacés par `NotFoundException` (404), `ConflictException` (409), `BadRequestException` (400) dans les 7 modules ; suppression des `try/except` dans les routers.
- **P1.2** : `UserService(db)` simplifié, `get_password_hash` importé directement dans le service.
- **P1.4** : vérification des clés étrangères avant création et modification d'un colis.
