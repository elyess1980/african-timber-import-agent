# Décisions d'architecture (ADR)

## ADR-001 — LangGraph + 4 spécialistes

**Date :** 2026-12-12

**Décision :** Utiliser LangGraph avec un superviseur et 4 spécialistes (eudr_compliance, supplier_match, logistics, pricing).

**Raison :** Séparation claire des responsabilités. Chaque spécialiste a une source de données unique et ne peut pas accéder aux outils des autres.

**Options écartées :**
- Superviseur unique qui répond directement : trop risqué, pas de spécialisation.
- Agents autonomes sans superviseur : risque de boucles infinies et coûts non maîtrisés.

**Conséquences :** Complexité accrue du code, mais meilleure maintenabilité et sécurité.

---

## ADR-002 — pgvector + Redis

**Date :** 2026-12-12

**Décision :** Utiliser PostgreSQL 16 avec pgvector pour le RAG, et Redis pour le cache.

**Raison :** pgvector permet la recherche hybride (lexique + vectorielle). Redis réduit les appels LLM répétés.

**Options écartées :**
- Qdrant / Pinecone : dépendance externe, coût supplémentaire.
- Pas de cache : coûts LLM multipliés par 3 sur les requêtes répétées.

**Conséquences :** Nécessite PostgreSQL et Redis en production.

---

## ADR-003 — HITL (Human-in-the-Loop)

**Date :** 2026-12-12

**Décision :** Aucune action d'écriture ou de recommandation finale sans approbation humaine explicite.

**Raison :** Le bois africain implique des enjeux légaux (EUDR). Une erreur de conformité peut coûter des amendes importantes.

**Options écartées :**
- Réponse automatique sans validation : trop risqué pour un contexte réglementaire.

**Conséquences :** Flux plus lent, mais plus sûr.

---

## ADR-004 — Pas de Docker en production immédiate

**Date :** 2026-12-12

**Décision :** Docker est disponible (docker-compose.yml), mais le déploiement initial se fait en local avec PostgreSQL/Redis externes.

**Raison :** Le projet est en phase de validation business avant déploiement cloud.

**Options écartées :**
- Déploiement Render/Railway immédiat : prématuré avant validation des règles métier.

**Conséquences :** L'utilisateur doit installer Docker ou PostgreSQL/Redis manuellement pour le premier déploiement.
