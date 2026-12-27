# Runbook opérationnel — African Timber Import Agent

## Démarrage rapide

### Prérequis
- Windows PowerShell ou Linux
- Python 3.12+
- `uv` installé
- PostgreSQL 16 et Redis (ou Docker Compose)

### Installation locale

```powershell
# Cloner le dépôt
git clone https://github.com/elyess1980/african-timber-import-agent.git
cd african-timber-import-agent

# Installer les dépendances
uv sync --extra dev

# Configurer l'environnement
Copy-Item .env.example .env
# Éditer .env avec vos clés Groq/OpenAI et URLs DB/Redis

# Initialiser la base de données
uv run python scripts/init_db.py

# Lancer l'API
uv run python -m api.__main__
```

L'API est disponible sur `http://127.0.0.1:8000`.

### Avec Docker

```powershell
docker compose up -d --build
curl http://127.0.0.1:8000/health
```

## Vérifications de santé

| Commande | Ce qu'elle vérifie |
|----------|-------------------|
| `uv run python scripts/check_env.py` | Variables d'environnement |
| `uv run python scripts/check_llm.py` | Accès aux modèles LLM |
| `uv run python scripts/check_db.py` | Connexion PostgreSQL |
| `uv run python scripts/check_cache.py` | Connexion Redis |
| `uv run python scripts/check_rag.py` | Recherche vectorielle |
| `uv run python scripts/check_supervisor.py` | Routage du superviseur |
| `uv run pytest tests/ -q` | Tous les tests unitaires |
| `uv run python -m evals.suites.llm_as_judge` | Évaluations LLM-as-judge |

## Dépannage courant

### L'API ne démarre pas
1. Vérifier que `.env` contient `DATABASE_URL` et `REDIS_URL`
2. Vérifier que PostgreSQL et Redis sont running
3. Vérifier les logs : `docker compose logs`

### Erreur 429 (rate limit LLM)
1. Attendre 1 minute
2. Ou utiliser le modèle de secours (`LLM_FALLBACK_MODEL`)
3. Réduire la fréquence des requêtes

### Pas de réponse EUDR
1. Vérifier que le bois a une origine déclarée
2. Vérifier la connexion pgvector
3. Consulter `docs/business_rules.md` R1

### Erreur de paiement simulé
1. Vérifier la clé d'idempotence (ne pas réutiliser une clé déjà utilisée)
2. Vérifier le solde du wallet (`GET /wallet`)

## Contacts et escalade

- Problème technique : ouvrir une issue GitHub
- Problème de conformité EUDR : consulter un expert juridique
- Clé API compromise : révoquer immédiatement sur le fournisseur (Groq/OpenAI)

## Sauvegarde et restauration

La base de données SQLite/PostgreSQL contient les wallets, transactions et audit logs.

```powershell
# Sauvegarde (PostgreSQL)
pg_dump -U username -d dbname > backup_$(Get-Date -Format 'yyyyMMdd').sql

# Restauration
psql -U username -d dbname < backup_yyyyMMdd.sql
```

Les fichiers `.env` et les clés API ne sont **jamais** sauvegardés dans Git.
