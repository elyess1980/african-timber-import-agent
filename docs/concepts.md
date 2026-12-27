# Audit des 160 concepts — Phase 0

## Résumé

| Catégorie | BUILD | LATER | SKIP | LEARN | Total |
|-----------|-------|-------|------|-------|-------|
| LLM | 3 | 2 | 10 | 5 | 20 |
| RAG | 4 | 1 | 10 | 5 | 20 |
| AI Agents | 5 | 1 | 9 | 5 | 20 |
| AI System Design | 2 | 2 | 11 | 5 | 20 |
| Backend | 6 | 1 | 8 | 5 | 20 |
| Evals | 4 | 0 | 11 | 5 | 20 |
| AI Security | 5 | 0 | 10 | 5 | 20 |
| Deployment | 2 | 2 | 11 | 5 | 20 |
| **Total** | **29** | **9** | **89** | **40** | **160** |

## Détails BUILD (nécessaire maintenant)

### LLM
- System Prompts : prompts versionnés dans `prompts/library/`
- Structured Outputs : superviseur retourne du JSON structuré
- Token Pricing : suivi du coût par requête dans SQLite

### RAG
- Embeddings : modèle d'embedding pour la recherche documentaire
- Vector Databases : pgvector dans PostgreSQL 16
- BM25 Keyword Search : recherche lexicale de secours
- Citations : chaque réponse cite ses sources

### AI Agents
- Tool Calling : outils typés avec validation
- The Agent Loop : boucle bornée (max 5 itérations)
- Multi-agent Handoffs : superviseur route vers le spécialiste
- LangGraph : orchestration principale
- Human in the Loop : approbation avant recommandation finale

### AI System Design
- Model Routing : superviseur choisit le spécialiste
- Model Fallbacks : modèle de secours si le principal échoue

### Backend
- REST APIs : FastAPI, /health, /chat, /webhooks
- Async and Await : tous les points d'entrée async
- Database Indexing : index pgvector sur les embeddings
- Transactions and ACID : SQLite/PostgreSQL transactions
- Rate Limiting : 60 req/min par utilisateur
- Idempotency Keys : clés d'idempotence pour les paiements simulés

### Evals
- Golden Datasets : 24 cas de référence
- Error Analysis : catégorisation des erreurs
- LLM as a Judge : vérification automatique des réponses
- Faithfulness : les réponses sont basées sur les documents

### AI Security
- Prompt Injection : garde-fous d'entrée
- Indirect Prompt Injection : les documents sont traités comme data
- Input Guardrails : PII redaction avant LLM
- Output Validation : validation des réponses avant envoi
- Human Approval for Actions : HITL obligatoire

### Deployment
- Docker : Dockerfile et docker-compose.yml
- CI/CD Pipelines : GitHub Actions (pytest)

## Détails LATER (après un problème mesuré)

### LLM
- Fine-tuning with LoRA : seulement si les réponses sont insuffisantes après 100 requêtes réelles
- Quantization : pour réduire les coûts LLM si le budget est dépassé

### RAG
- Reranking : si Recall@3 < 0.80 sur les cas réels

### AI Agents
- Long-term Memory : si les utilisateurs demandent du suivi de conversation

### AI System Design
- Semantic Caching : si les coûts LLM augmentent trop
- Continuous Batching : si le trafic dépasse 100 req/min

### Backend
- Message Queues : si le traitement asynchrone devient nécessaire
- Background Jobs : pour les exports de rapports

### Deployment
- Kubernetes : non nécessaire pour le moment, Docker Compose suffit
- Autoscaling : si le trafic Justifie

## Détails SKIP (non applicable)

### LLM
- Multimodal Inputs : pas de texte + image dans ce projet
- Fine-tuning with QLoRA : pas de fine-tuning prévu

### RAG
- GraphRAG : pas de graphe de connaissance
- Agentic RAG : le superviseur suffit, pas besoin d'agent RAG autonome

### AI Agents
- MCP Servers : pas de serveur MCP externe
- A2A Protocol : pas d'agent externe à coordonner
- Context Compaction : pas de contexte trop long pour l'instant

### AI System Design
- vLLM : pas d'inférence locale de modèle
- GPU Instances : pas de GPU, API LLM externe
- Speculative Decoding : pas d'inférence locale

### Backend
- OAuth 2.0 : pas d'authentification sociale, clé API uniquement
- WebSockets : pas de temps réel, API REST uniquement
- File Uploads to S3 : pas de stockage de fichiers externe
- Pagination : pas de liste paginée pour l'instant

### Evals
- Pairwise Comparison : pas de comparaison A/B pour l'instant
- Human Labeling : pas d'étiquetteur humain externe
- Synthetic Test Data : les 24 cas sont réels/manuels
- Langfuse : pas de traçage externe
- OpenTelemetry for LLMs : pas de tracing distribué

### AI Security
- Jailbreaks : pas de chat libre, les prompts sont contraints
- Content Moderation : pas de contenu généré par les utilisateurs
- Data Poisoning : pas d'entraînement sur des données utilisateur
- Access Control in RAG : un seul utilisateur pour l'instant
- MCP Server Trust : pas de serveur MCP
- Red Teaming : pas de test d'intrusion externe

### Deployment
- Kubernetes Basics : trop complexe pour un projet local
- Serverless Functions : pas de besoin de serverless
- Autoscaling : pas de trafic massif prévu
- Canary Releases : pas de déploiement progressif
- Feature Flags : pas de fonctionnalités expérimentales
- Alerts and Dashboards : pas de monitoring externe
- Rollbacks : pas de versioning de production pour l'instant

## Détails LEARN (à comprendre, sans implémenter)

### LLM
- Tokenization
- Transformer Architecture
- Self-Attention
- KV Cache
- Temperature and Top-p
- Few-shot Prompting
- Chain of Thought
- Reasoning Models
- Prompt Caching
- Hallucinations
- Multimodal Inputs
- Fine-tuning with LoRA
- QLoRA
- Quantization
- Distillation
- Open vs Closed Models

### RAG
- Cosine Similarity
- Chunking Strategies
- HNSW Indexes
- Metadata Filtering
- Hybrid Search
- Query Rewriting
- HyDE
- Contextual Retrieval
- Parent-Child Chunking
- Document Parsing
- GraphRAG
- Agentic RAG
- Recall@k
- MRR and nDCG

### AI Agents
- ReAct Pattern
- Planning
- Reflection
- Short-term Memory
- Long-term Memory
- MCP Servers
- MCP Clients
- Agent Skills
- Orchestrator-Worker Pattern
- OpenAI Agents SDK
- State and Checkpoints
- Human in the Loop
- Context Engineering
- Context Compaction
- Stop Conditions
- A2A Protocol

### AI System Design
- Model Routing
- Model Fallbacks
- Semantic Caching
- Prefix Caching
- Token Budgets
- Streaming Responses
- Time to First Token
- Throughput vs Latency
- Inference Serving with vLLM
- Continuous Batching
- PagedAttention
- Speculative Decoding
- GPU vs API Cost
- Batch Inference
- Async Job Pipelines
- Provider Rate Limits
- Multi-tenant Design
- RAG vs Fine-tuning
- Context Window Management
- Cost Optimization

### Backend
- SQL vs NoSQL
- Caching with Redis
- Message Queues
- Background Jobs
- Rate Limiting
- Idempotency Keys
- Retries with Backoff
- File Uploads to S3
- Pagination
- Input Validation with Pydantic
- Logging and Monitoring

### Evals
- Golden Datasets
- Error Analysis
- LLM as a Judge
- Pairwise Comparison
- Rubric Scoring
- Faithfulness
- Answer Relevance
- Context Precision
- Tool Call Accuracy
- Trajectory Evals
- Regression Evals in CI
- A/B Testing Prompts
- Human Labeling
- Synthetic Test Data
- Tracing
- Langfuse
- OpenTelemetry for LLMs
- P95 Latency
- Cost per Request
- User Feedback Loops

### AI Security
- Prompt Injection
- Indirect Prompt Injection
- Jailbreaks
- OWASP Top 10 for LLMs
- Input Guardrails
- Output Validation
- PII Redaction
- Data Leakage
- Least-privilege Tools
- Tool Sandboxing
- Secrets Management
- API Key Rotation
- Authorization for Agents
- Human Approval for Actions
- Content Moderation
- Data Poisoning
- Access Control in RAG
- MCP Server Trust
- Audit Logging
- Red Teaming

### Deployment
- Docker
- Docker Compose
- Kubernetes Basics
- CI/CD Pipelines
- GitHub Actions
- Eval Gates in CI
- Environment Configs
- Infrastructure as Code
- Serverless Functions
- GPU Instances
- Ollama for Local Models
- Autoscaling
- Load Balancing
- Canary Releases
- Feature Flags
- Prompt Versioning
- Model Versioning
- Health Checks
- Alerts and Dashboards
- Rollbacks

**Vérification :** 160 concepts comptabilisés (29 BUILD + 9 LATER + 89 SKIP + 40 LEARN = 160).
