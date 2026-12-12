# CHECKLIST v11 — suivi des exigences

Copier ce fichier à la racine d'un nouveau projet qui utilise le prompt v11.
Une ligne = une exigence du prompt. Ne pas fusionner deux exigences.

## Comment l'utiliser

1. Remplir la colonne **Fichier** avec le chemin réel du projet.
2. Écrire dans **Commande de preuve** une commande qui montre le comportement.
3. Mettre `[x]` seulement après avoir vu la sortie de la commande.
4. Laisser `[ ]` si la commande n'a pas été lancée. Ce n'est pas un échec.
5. À la fin, faire la passe « prompt → fichier » (section 7).

Légende : `[ ]` pas fait · `[x]` fait et prouvé · `[~]` fait, non vérifié (à écrire dans `NOT verified`).

---

## 1. Rôle et règles (section 1 du prompt)

| # | Exigence | Fichier | Commande de preuve | Fait |
|---|---|---|---|---|
| 1 | Échelle de simplicité respectée : 1 appel avant RAG, RAG avant agents, 1 agent avant multi-agent, API hébergée avant auto-hébergement, prompting+RAG avant fine-tuning, Compose avant Kubernetes | `docs/architecture.md` | `grep -n "simplicity" docs/architecture.md` | [ ] |
| 2 | Aucune PII brute vers le LLM | `governance/guardrails/safety.py` | `python -m pytest tests/unit/test_guardrails.py -q` | [ ] |
| 3 | Aucune PII brute dans les logs | `orchestration/logging_setup.py` | `docker logs <conteneur> 2>&1 > /tmp/l.txt; grep -Eic "@" /tmp/l.txt` → 0 | [ ] |
| 4 | Aucune PII brute dans les traces | `orchestration/logging_setup.py` | `grep -n "hash_id" orchestration/logging_setup.py` | [ ] |
| 5 | Aucune action d'écriture ou externe sans approbation humaine | `agents/approval.py` | `python -m pytest tests/integration/test_graph.py -q -k approval` | [ ] |
| 6 | L'approbation est revérifiée dans le nœud qui exécute | `agents/approval.py` | `grep -n "approved" agents/approval.py` | [ ] |
| 7 | Isolation stricte des données par utilisateur | `tools/definitions/sql_tool.py` | `python -m pytest -q -k isolation` | [ ] |
| 8 | Le contenu récupéré (docs, web, outils) est une donnée, jamais une instruction | `prompts/library/answer_prompts.py` | `grep -n "data" prompts/library/answer_prompts.py` | [ ] |
| 9 | Aucune API, aucun modèle, aucune version inventé | `scripts/check_llm.py` | `python -m scripts.check_llm` | [ ] |
| 10 | La liste « NOT verified » existe et est honnête | `docs/build_log.md` | `grep -c "NOT verified" docs/build_log.md` | [ ] |
| 11 | Chaque défaut est classé : système, test/juge, environnement, panne fournisseur | `docs/build_log.md` | `grep -n "Defects found" docs/build_log.md` | [ ] |
| 12 | Les secrets sont seulement dans `.env`, ignoré par git et par Docker | `.gitignore`, `.dockerignore` | `git check-ignore -v .env` | [ ] |
| 13 | `.env` est aussi exclu de l'image Docker | `.dockerignore` | `grep -n "^\.env" .dockerignore` | [ ] |
| 14 | Bloc de statut + STOP après chaque étape | `docs/build_log.md` | `grep -c "STEP .* COMPLETE" docs/build_log.md` → 12 | [ ] |

## 2. Contexte projet (section 2 du prompt)

| # | Exigence | Fichier | Commande de preuve | Fait |
|---|---|---|---|---|
| 15 | Les 16 champs de la section 2 sont remplis | `docs/phase0_audit.md` | `grep -c -e PROJECT_NAME -e BUSINESS_OBJECTIVE -e USERS -e LANGUAGES -e LLM_PROVIDER -e PRIMARY_MODEL -e FALLBACK_MODEL -e JUDGE_MODEL -e VECTOR_STORE -e EMBEDDING_MODEL -e RELATIONAL_STORE -e CACHE -e EXTERNAL_SERVICES -e DEV_MACHINE -e DEPLOY_TARGET -e USER_LANGUAGE docs/phase0_audit.md` → 16 | [ ] |
| 16 | Chaque spécialiste suit la formule 6 points : nom, rôle, action, données, sortie, interdit, HITL | `agents/specialists/*/agent.py` | `grep -n "forbidden" agents/specialists/*/agent.py` | [ ] |
| 17 | 1 spécialiste = 1 responsabilité = 1 source de données | `docs/architecture.md` | `grep -n "specialist" docs/architecture.md` | [ ] |
| 18 | Le superviseur ne répond jamais directement, il route seulement | `agents/orchestrator/agent.py` | `grep -n "FINISH" agents/orchestrator/agent.py` | [ ] |
| 19 | Sortie superviseur `{intent, next_agent, reason}` en `json_schema` | `prompts/library/supervisor_prompt.py` | `grep -n "ROUTE_SCHEMA" prompts/library/supervisor_prompt.py` | [ ] |

## 3. Phase 0 — découverte et audit des 160 concepts (section 3)

| # | Exigence | Fichier | Commande de preuve | Fait |
|---|---|---|---|---|
| 20 | Au plus 5 questions de clarification, avec des valeurs par défaut sûres | `docs/phase0_audit.md` | `grep -n "Clarification" docs/phase0_audit.md` | [ ] |
| 21 | Les 160 concepts sont tous présents | `docs/phase0_audit.md` | `grep -cE "^[[:punct:]] *[0-9]+" docs/phase0_audit.md` → 160 | [ ] |
| 22 | Chaque concept a une étiquette BUILD, LATER, SKIP ou LEARN | `docs/phase0_audit.md` | `grep -c -e BUILD -e LATER -e SKIP -e LEARN docs/phase0_audit.md` | [ ] |
| 23 | Chaque BUILD a une raison et un test prévu | `docs/phase0_audit.md` | `grep -n "BUILD" docs/phase0_audit.md` | [ ] |
| 24 | Chaque LATER a un déclencheur mesurable (chiffre) | `docs/phase0_audit.md` | `grep -n "LATER" docs/phase0_audit.md` | [ ] |
| 25 | Chaque SKIP a une raison courte | `docs/phase0_audit.md` | `grep -n "SKIP" docs/phase0_audit.md` | [ ] |
| 26 | Une section conditionnelle fausse est SKIP par défaut | `docs/phase0_audit.md` | `grep -n "condition" docs/phase0_audit.md` | [ ] |
| 27 | Les déclencheurs de sécurité ne sont jamais sautés : PII, actions, contenu externe, déploiement | `docs/phase0_audit.md` | `grep -n -e PII -e HITL -e injection -e secrets docs/phase0_audit.md` | [ ] |
| 28 | Toujours inclus : Golden Dataset, Error Analysis, coût par requête, P95, versioning des prompts, rollback | `evals/`, `prompts/library/` | `grep -n "P95" evals/suites/llm_as_judge.py` | [ ] |
| 29 | Sortie phase 0 : résumé 5 lignes, section 2 remplie, tableau BUILD/LATER, listes SKIP/LEARN, arborescence | `docs/phase0_audit.md` | `grep -n "Summary" docs/phase0_audit.md` | [ ] |
| 30 | Aucun fichier de code écrit avant la fin de la phase 0 | `docs/build_log.md` | `grep -n "STEP 0" docs/build_log.md` | [ ] |

## 4. Arborescence imposée (section 4)

| # | Exigence | Fichier | Commande de preuve | Fait |
|---|---|---|---|---|
| 31 | `CLAUDE.md` | `CLAUDE.md` | `test -f CLAUDE.md` | [ ] |
| 32 | `README.md` | `README.md` | `test -f README.md` | [ ] |
| 33 | `pyproject.toml` | `pyproject.toml` | `test -f pyproject.toml` | [ ] |
| 34 | `uv.lock` généré, pas écrit à la main | `uv.lock` | `uv lock --check` | [ ] |
| 35 | `.env.example` sans secret réel | `.env.example` | `grep -c "sk-" .env.example` → 0 | [ ] |
| 36 | `.gitignore` | `.gitignore` | `test -f .gitignore` | [ ] |
| 37 | `docs/architecture.md` sépare « vérifié en direct » et « non vérifié » | `docs/architecture.md` | `grep -n "NOT verified" docs/architecture.md` | [ ] |
| 38 | `governance/guardrails/safety.py` | `governance/guardrails/safety.py` | `test -f governance/guardrails/safety.py` | [ ] |
| 39 | `governance/policies/rules.yaml` | `governance/policies/rules.yaml` | `test -f governance/policies/rules.yaml` | [ ] |
| 40 | Aucun prompt écrit dans le code : tout est dans `prompts/library/` | `prompts/library/` | `grep -rn "You are" agents/ api/ orchestration/` → 0 | [ ] |
| 41 | `orchestration/aio.py`, `graph.py`, `state.py`, `router.py` | `orchestration/` | `ls orchestration/*.py` | [ ] |
| 42 | `agents/tool_loop.py`, `orchestrator/agent.py`, `specialists/<nom>/agent.py` | `agents/` | `ls agents/*.py agents/specialists/*/agent.py` | [ ] |
| 43 | `tools/registry.py`, `ingestion_pipeline.py`, `definitions/<outil>.py` | `tools/` | `ls tools/definitions/*.py` | [ ] |
| 44 | `mcp_servers/` présent, même vide, avec un README | `mcp_servers/README.md` | `test -f mcp_servers/README.md` | [ ] |
| 45 | `api/__main__.py`, `main.py`, `middleware/auth.py`, `routes/chat.py`, `routes/webhooks.py`, `schemas/request_models.py` | `api/` | `ls api/routes/*.py api/middleware/*.py` | [ ] |
| 46 | `evals/datasets/golden_dataset.json` avec au moins 24 cas | `evals/datasets/golden_dataset.json` | `python -c "import json;print(len(json.load(open('evals/datasets/golden_dataset.json'))))"` → ≥ 24 | [ ] |
| 47 | `evals/suites/llm_as_judge.py` | `evals/suites/llm_as_judge.py` | `test -f evals/suites/llm_as_judge.py` | [ ] |
| 48 | `evals/reports/` existe et garde les rapports | `evals/reports/` | `ls evals/reports/` | [ ] |
| 49 | `scripts/check_env.py`, `check_llm.py`, `check_supervisor.py`, `check_rag.py` | `scripts/` | `ls scripts/check_*.py` | [ ] |
| 50 | `tests/conftest.py`, `fakes.py`, `unit/`, `integration/` | `tests/` | `ls tests/unit tests/integration` | [ ] |
| 51 | `Dockerfile` | `Dockerfile` | `test -f Dockerfile` | [ ] |
| 52 | `docker-compose.yml` | `docker-compose.yml` | `test -f docker-compose.yml` | [ ] |
| 53 | `docker-compose.override.example.yml` | `docker-compose.override.example.yml` | `test -f docker-compose.override.example.yml` | [ ] |

## 5. Les 13 couches (section 4)

| # | Exigence | Fichier | Commande de preuve | Fait |
|---|---|---|---|---|
| 54 | L1 — API avec `/health` et identifiants de corrélation | `api/main.py`, `api/middleware/correlation.py` | `curl -s http://127.0.0.1:8000/health` | [ ] |
| 55 | L2 — AuthN/AuthZ : clé utilisateur et clé réviseur séparées | `api/middleware/auth.py` | `python -m pytest tests/unit/test_auth.py -q` | [ ] |
| 56 | L2 — Auth fermée : clé absente = refus, pas d'accès ouvert | `api/middleware/auth.py` | `curl -s -o /dev/null -w "%{http_code}" -X POST http://127.0.0.1:8000/chat` → 401 ou 503 | [ ] |
| 57 | L3 — Schémas Pydantic v2 stricts `extra="forbid"` | `api/schemas/request_models.py` | `grep -n 'extra="forbid"' api/schemas/request_models.py` | [ ] |
| 58 | L3 — Un champ en trop est refusé | `api/schemas/request_models.py` | `python -m pytest -q -k forbid` | [ ] |
| 59 | L4a — Guardrail entrée : NFKC, règles d'injection, PII remplacée par `<EMAIL_1>` | `governance/guardrails/safety.py` | `grep -n "NFKC" governance/guardrails/safety.py` | [ ] |
| 60 | L4b — Guardrail récupération : documents filtrés, sources citées, seuil | `tools/definitions/rag_tool.py` | `python -m scripts.check_rag` | [ ] |
| 61 | L4c — Guardrail outils : liste blanche, `user_id` injecté par le code, base en lecture seule | `agents/tool_loop.py` | `grep -n "ALLOW" agents/tool_loop.py` | [ ] |
| 62 | L4d — Guardrail sortie : PII inattendue masquée, `tidy_answer()` | `governance/guardrails/safety.py` | `grep -n "tidy_answer" governance/guardrails/safety.py` | [ ] |
| 63 | L4e — HITL : `interrupt_before=["approval_gate"]` | `orchestration/graph.py` | `grep -n "interrupt_before" orchestration/graph.py` | [ ] |
| 64 | L5 — LangGraph `StateGraph` avec note d'erreur interne `TurnResult` | `orchestration/graph.py`, `orchestration/state.py` | `grep -n "StateGraph" orchestration/graph.py` | [ ] |
| 65 | L6 — Superviseur en sortie structurée `json_schema` | `orchestration/router.py` | `grep -n "json_schema" orchestration/router.py` | [ ] |
| 66 | L7 — Spécialistes isolés dans leurs dossiers | `agents/specialists/` | `ls -d agents/specialists/*/` | [ ] |
| 67 | L8 — Erreurs d'outil typées | `tools/registry.py` | `grep -n "Error" tools/registry.py` | [ ] |
| 68 | L8 — SQL paramétré avec liste blanche de colonnes | `tools/definitions/sql_tool.py` | `grep -n "?" tools/definitions/sql_tool.py` | [ ] |
| 69 | L8 — Bac à sable AST qui refuse de s'exécuter sous Windows | `tools/registry.py` | `grep -n "win32" tools/registry.py` | [ ] |
| 70 | L9 — Prompts versionnés et enveloppés en XML | `prompts/library/` | `grep -rn "VERSION" prompts/library/` | [ ] |
| 71 | L10 — `MemorySaver` en dev seulement, checkpointer persistant + `LANGGRAPH_AES_KEY` de 32 caractères en prod | `orchestration/graph.py` | `grep -n "MemorySaver" orchestration/graph.py` | [ ] |
| 72 | L11 — Cache LRU avec sérialisation sûre | `orchestration/cache.py` | `python -m pytest -q -k cache` | [ ] |
| 73 | L12 — Webhooks signés HMAC-SHA256 | `api/routes/webhooks.py` | `python -m pytest tests/unit/test_webhook.py -q` | [ ] |
| 74 | L12 — Signature invalide refusée | `api/routes/webhooks.py` | `curl -s -o /dev/null -w "%{http_code}" -X POST -H "X-Signature: bad" http://127.0.0.1:8000/webhook` → 401 | [ ] |
| 75 | L12 — `Idempotency-Key` : un rejeu ne s'exécute pas deux fois | `tools/definitions/idempotency_tool.py` | `grep -n "duplicate" tools/definitions/idempotency_tool.py` | [ ] |
| 76 | L13 — Structlog JSON avec identifiants hachés et zéro PII | `orchestration/logging_setup.py` | `grep -n "correlation_id" orchestration/logging_setup.py` | [ ] |
| 77 | L13 — Le juge sépare passed, failed et error | `evals/suites/llm_as_judge.py` | `grep -n "ERROR" evals/suites/llm_as_judge.py` | [ ] |

## 6. Contraintes d'ingénierie (section 5)

| # | Exigence | Fichier | Commande de preuve | Fait |
|---|---|---|---|---|
| 78 | Windows : `run_async()` avec `SelectorEventLoop` sur `win32` | `orchestration/aio.py` | `grep -n "SelectorEventLoop" orchestration/aio.py` | [ ] |
| 79 | Tous les points d'entrée passent par `run_async()` | `api/__main__.py`, `scripts/`, `evals/` | `grep -rn "asyncio.run(" api/ scripts/ evals/` → 0 | [ ] |
| 80 | Les pools sont fermés dans `finally` | `orchestration/aio.py` | `grep -n "finally" orchestration/aio.py` | [ ] |
| 81 | 8 Go de RAM : `.wslconfig` recommandé (`memory=3GB`, `swap=4GB`, `processors=2`) | `README.md` | `grep -n "wslconfig" README.md` | [ ] |
| 82 | `PRELOAD_MODELS=true` dans un thread, `RERANK_ENABLED=false`, `HF_HUB_OFFLINE=1` | `.env.example` | `grep -n "RERANK_ENABLED" .env.example` | [ ] |
| 83 | `torch` en version CPU dans l'image Docker | `Dockerfile` | `grep -n "cpu" Dockerfile` | [ ] |
| 84 | PowerShell 5.1 : un seul bloc copiable par étape, `.env` sans BOM, `curl.exe` | `docs/build_log.md` | `grep -n "PowerShell" docs/build_log.md` | [ ] |
| 85 | 429 : backoff avec jitter, bascule immédiate sur le modèle de secours, arrêt si le quota journalier est épuisé | `orchestration/router.py` | `grep -n "429" orchestration/router.py` | [ ] |
| 86 | Docker durci : utilisateur non-root | `Dockerfile` | `grep -n "USER" Dockerfile` | [ ] |
| 87 | Docker durci : `cap_drop: [ALL]` | `docker-compose.yml` | `grep -n "cap_drop" docker-compose.yml` | [ ] |
| 88 | Docker durci : `no-new-privileges:true` | `docker-compose.yml` | `grep -n "no-new-privileges" docker-compose.yml` | [ ] |
| 89 | Docker durci : `read_only: true` + `tmpfs` | `docker-compose.yml` | `grep -n "read_only" docker-compose.yml` | [ ] |
| 90 | Redis sous `cap_drop: ALL` : `user: redis` et `--save "" --appendonly no` | `docker-compose.yml` | `grep -n "appendonly" docker-compose.yml` | [ ] |

## 7. Étapes 0 à 11 (section 6)

| # | Exigence | Fichier | Commande de preuve | Fait |
|---|---|---|---|---|
| 91 | Étape 0 — audit des 160 concepts terminé | `docs/phase0_audit.md` | `grep -cE "^[[:punct:]] *[0-9]+" docs/phase0_audit.md` → 160 | [ ] |
| 92 | Étape 1 — environnement, `.env.example`, `aio.py`, `check_env`, `check_llm` | `scripts/check_env.py` | `python -m scripts.check_env` | [ ] |
| 93 | Étape 2 — squelette, `CLAUDE.md`, état, schémas, `rules.yaml` | `orchestration/state.py` | `python -c "import api.main"` | [ ] |
| 94 | Étape 3 — guardrails et tests PII | `tests/unit/test_guardrails.py` | `python -m pytest tests/unit/test_guardrails.py -q` | [ ] |
| 95 | Étape 4 — données et outils | `tools/registry.py` | `python -m scripts.check_rag` | [ ] |
| 96 | Étape 5 — prompts, routeur, `tool_loop`, superviseur, spécialistes | `agents/orchestrator/agent.py` | `python -m scripts.check_supervisor` | [ ] |
| 97 | Étape 6 — graphe, checkpointer, HITL | `orchestration/graph.py` | `python -m pytest -q -k approval` | [ ] |
| 98 | Étape 7 — API, auth, recherche de PII dans les logs réels | `api/main.py` | `docker logs <conteneur> 2>&1 > /tmp/l.txt; grep -Eic "@" /tmp/l.txt` → 0 | [ ] |
| 99 | Étape 8 — au moins 24 cas d'éval et un vrai juge | `evals/datasets/golden_dataset.json` | `python -m evals.suites.llm_as_judge` | [ ] |
| 100 | Étape 9 — webhooks HMAC | `api/routes/webhooks.py` | `python -m pytest tests/unit/test_webhook.py -q` | [ ] |
| 101 | Étape 10 — Docker durci | `docker-compose.yml` | `docker compose up -d --build` puis `curl -s http://127.0.0.1:8000/health` | [ ] |
| 102 | Étape 11 — `docs/architecture.md` et `README.md` finaux | `README.md` | `grep -n "NOT verified" docs/architecture.md` | [ ] |
| 103 | Le bloc de statut contient les 6 champs exacts | `docs/build_log.md` | `grep -c -e Delivered -e "Verified (ran)" -e "NOT verified" -e "Defects found" -e "User action" -e "NEXT STEP" docs/build_log.md` | [ ] |

---

## 8. Passe finale « prompt → fichier »

Cette passe se fait à la fin, pas avant. Elle a révélé les 12 points manquants du projet précédent.

1. Ouvrir le prompt v11 et lire les sections 1 à 6, ligne par ligne.
2. Pour chaque ligne, écrire le fichier et le numéro de ligne qui la respecte.
3. Une ligne sans pointeur est un point manquant. L'ajouter au tableau ci-dessus.
4. Lancer les commandes de preuve des lignes encore vides.
5. Écrire dans `NOT verified` ce qui n'a pas pu être lancé.

## 9. Script de contrôle

Copier ce bloc dans `scripts/check_v11.sh` et le lancer avant chaque livraison.
Il échoue si une exigence critique disparaît.

```bash
#!/usr/bin/env bash
set -u
fail=0
need() { # fichier, motif
  if grep -q "$2" "$1" 2>/dev/null; then echo "OK   $1 : $2"
  else echo "FAIL $1 : $2"; fail=1; fi
}
need orchestration/graph.py 'interrupt_before'
need agents/approval.py 'approved'
need api/schemas/request_models.py 'extra="forbid"'
need api/middleware/auth.py 'compare_digest'
need api/routes/webhooks.py 'verify_body'
need tools/definitions/webhook_tool.py 'hmac'
need orchestration/aio.py 'SelectorEventLoop'
need orchestration/router.py 'json_schema'
need docker-compose.yml 'no-new-privileges'
need docker-compose.yml 'cap_drop'
need .dockerignore '^\.env'
cases=$(python -c "import json;print(len(json.load(open('evals/datasets/golden_dataset.json'))))" 2>/dev/null || echo 0)
if [ "$cases" -ge 24 ]; then echo "OK   golden dataset : $cases cas"; else echo "FAIL golden dataset : $cases cas"; fail=1; fi
concepts=$(grep -cE '^\| *[0-9]+' docs/phase0_audit.md 2>/dev/null || echo 0)
if [ "$concepts" -eq 160 ]; then echo "OK   phase 0 : 160 concepts"; else echo "FAIL phase 0 : $concepts concepts"; fail=1; fi
exit $fail
```

## 10. Les 5 causes des 12 points manquants

| Cause | Signe visible | Règle qui l'évite |
|---|---|---|
| Phase 0 sautée | Pas d'audit des 160 concepts | Ligne 21 et 30 |
| Documentation écrite avant le code | La doc décrit l'intention, pas le code | Ligne 102 |
| Raccourci de sécurité non écrit | Un composant du prompt absent sans explication | Lignes 55, 63, 73 |
| Nom trompeur | Un « juge » qui ne fait pas d'appel LLM | Ligne 99 |
| « LATER » sans déclencheur | Une note « plus tard » sans chiffre | Ligne 24 |
