# ---------- Content Definition ----------
project_name = "A Predictive Analytics Platform for Market Stocks"
your_role = "Onur Kerimoglu\n25.09.2025 AUCOTEC"
# subtitle = "Two macro-services (Analytics Platform & ML System) integrated via REST API"
subtitle = ""

main_slides_en = [
    # 1. Title
    {
        "type": "title",
        "title": project_name,
        "subtitle": f"{subtitle}\n{your_role}",
        "notes": (
            "Goal: frame this as a data architecture story with ML elements.\n"
            "Keep it high level; promise deep dives if needed."
        ),
    },
    # 2. Problem / Business Context
    {
        "type": "bulleted",
        "title": "Business Context & Problem",
        "bullets": [
            "Objective: deliver reliable forecasts & analytics for decision-making",
            {"text": "Use case examples: demand/stock forecasting, KPI tracking", "level": 1},
            "Constraints: data freshness, reproducibility, scalability, observability",
            "Outcome focus: architecture enabling iterative ML without blocking analytics",
        ],
        "notes": "Make it clear you’re solving for both analytics & ML lifecycle, not a one-off model.",
    },
    # 3. High-Level Architecture
    {
        "type": "bulleted",
        "title": "High-Level Architecture (Two Macro-Services)",
        "bullets": [
            "Analytics Platform: ingestion, transformation, semantic layers, dashboards",
            {"text": "ETL/ELT orchestration (e.g., Airflow/dbt/dlt), warehouse (e.g., BigQuery), lake (e.g., GCS)", "level": 1},
            "ML System: training, experiment tracking, registry, REST inference",
            {"text": "Orchestration (e.g., Prefect), MLflow for runs/metrics/models", "level": 1},
            "Integration via REST API: loose coupling & clear contracts",
        ],
        "notes": "Mention you have a diagram and can show it. Emphasize clear boundaries & contracts.",
    },
    # 4. Data Flow & Layers
    {
        "type": "bulleted",
        "title": "Data Flow & Layered Design",
        "bullets": [
            "Layered approach: raw → bronze → silver → gold",
            {"text": "Data quality checks and schema evolution managed in transformations (e.g., dbt)", "level": 1},
            "Governance & reproducibility: versioned code + declarative transformations",
            "Separation of concerns: analytics models vs ML feature preparation",
        ],
        "notes": "If asked, explain where feature tables live and how they’re validated.",
    },
    # 5. ML Training & Lifecycle
    {
        "type": "bulleted",
        "title": "ML System: Training & Lifecycle",
        "bullets": [
            "Experimentation: tracked runs, parameters, metrics, artifacts (MLflow)",
            "Versioning: model registry & metadata for traceability",
            "Promotion policy: challenger vs champion; environment-specific defaults",
            {"text": "Manual retrain trigger now; roadmap to automate (thresholds/schedules)", "level": 1},
        ],
        "notes": "Connect this to governance and safe rollout; highlight auditability.",
    },
    # 6. Serving & API
    {
        "type": "bulleted",
        "title": "Serving & API Layer",
        "bullets": [
            "REST endpoints for inference; schema described in API docs (discoverability)",
            "Model-in-image vs model-by-URI trade-off",
            {"text": "Current: default model baked per env; override via URI for testing", "level": 1},
            "Runtime: containerized, deployed on managed compute (e.g., Cloud Run) for autoscaling",
        ],
        "notes": "Stress API contract stability; highlight how analytics calls ML for enrichment.",
    },
    # 7. System Integration Pattern
    {
        "type": "bulleted",
        "title": "Integration: Analytics ↔ ML via REST",
        "bullets": [
            "Analytics triggers ML inference with guardrails (timeouts, retries, fallbacks)",
            "Responses include model metadata (version, training date) for observability",
            "Dashboards: combine historical metrics with forecast overlays",
        ],
        "notes": "Underscore loose coupling: either side can evolve independently.",
    },
    # 8. Observability & Monitoring
    {
        "type": "bulleted",
        "title": "Observability, Monitoring & Cost Awareness",
        "bullets": [
            "Centralized logs (pipelines + inference), structured logging",
            "Model monitoring: drift, performance snapshots, error tracking",
            "Data pipelines: SLAs, failures, and lineage visibility",
            "Cost controls: query pruning, cache layers, storage lifecycle policies",
        ],
        "notes": "Data architect angle: reliability & cost matter as much as accuracy.",
    },
    # 9. Key Design Choices & Trade-offs
    {
        "type": "bulleted",
        "title": "Key Design Choices & Trade-offs",
        "bullets": [
            "Microservices vs Monolith: chose macro-services with clean boundaries",
            "Environment isolation: dev vs prod, separate defaults & configs",
            "Discoverability & contracts over tight coupling",
            "Build for extendability: add tasks (e.g., A/B testing, RAG) without reshaping core",
        ],
        "notes": "Explain why these choices are pragmatic for phased AI/ML adoption.",
    },
    # 10. Impact & Learnings
    {
        "type": "bulleted",
        "title": "Impact, Results & Learnings",
        "bullets": [
            "Reproducible, auditable pipelines and models",
            "Fast iteration: safe model swaps (champion/challenger) and metadata-rich responses",
            "Scalable foundation for future ML features (AB tests, auto-retrain)",
            "Key learning: architecture-first accelerates ML delivery sustainably",
        ],
        "notes": "Close with how this maps to their Data Architect role expectations.",
    },
]

# ---------- Bonus / Reserve Slides ----------
reserve_slides_en = [
    {
        "type": "section",
        "title": "Bonus Deep Dives",
        "subtitle": "Use as needed in Q&A",
        "notes": "Transition to deep dives if they ask.",
    },
    {
        "type": "bulleted",
        "title": "Deep Dive: Data Modeling & Transformations",
        "bullets": [
            "Warehouse schemas: fact/summary tables for analytics; feature tables for ML",
            "dbt contracts, tests, docs; lineage graph for impact analysis",
            "Idempotency & backfills; handling late-arriving data",
        ],
        "notes": "Be prepared to sketch a table or two if asked.",
    },
    {
        "type": "bulleted",
        "title": "Deep Dive: CI/CD & IaC",
        "bullets": [
            "GitHub Actions pipelines for tests, builds, releases",
            "Docker images to Artifact Registry; infra via Terraform",
            "Environment-specific configs & secrets management",
        ],
        "notes": "Mention promotion strategy and rollback safety.",
    },
    {
        "type": "bulleted",
        "title": "Future Roadmap",
        "bullets": [
            "Automated retraining triggers (data drift, performance thresholds, schedules)",
            "A/B testing & canary deployments for models",
            "Multilingual or RAG-based extensions (if relevant to domain)",
        ],
        "notes": "Show you think in phases with measurable milestones.",
    },
    {
        "type": "bulleted",
        "title": "Lessons Learned",
        "bullets": [
            "APIs & contracts reduce coupling and speed iteration",
            "Monitoring needs to include data + model + infra",
            "Cost visibility early prevents painful rewrites later",
        ],
        "notes": "Keep this crisp; end on a confident note.",
    },
]