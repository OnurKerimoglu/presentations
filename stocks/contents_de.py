# ---------- Content Definition ----------
project_name = "Ein Predictive Analytics Platform für Börsen"
your_role = "Onur Kerimoglu\n25.09.2025 AUCOTEC"
# subtitle = "Two macro-services (Analytics Platform & ML System) integrated via REST API"
subtitle = ""

main_slides_de = [
        # 1. Titel
        {
            "type": "title",
            "title": project_name,
            "subtitle": f"{your_role}\n{subtitle}",
            "notes": (
                "Rahmen: Architektur-Story mit ML-Elementen. "
                "High-Level bleiben; Deep Dives bei Bedarf in Reservefolien."
            ),
        },
        # 2. Kontext / Problem
        {
            "type": "bulleted",
            "title": "Business-Kontext & Problemstellung",
            "bullets": [
                "Ziel: zuverlässige Forecasts & Analytics für Entscheidungen liefern",
                {"text": "Use Cases: Demand/Stock Forecasting, KPI-Tracking", "level": 1},
                "Randbedingungen: Data Freshness, Reproducibility, Scalability, Observability",
                "Outcome-Fokus: Architektur ermöglicht iterative ML-Entwicklung ohne Analytics zu blockieren",
            ],
            "notes": "Betone, dass Analytics & ML Lifecycle gemeinsam gedacht werden, nicht nur ein Einzelmodell.",
        },
        # 3. High-Level Architektur
        {
            "type": "bulleted",
            "title": "High-Level Architektur (zwei Makro-Services)",
            "bullets": [
                "Analytics Platform: Ingestion, Transformation, Semantic Layers, Dashboards",
                {"text": "ETL/ELT Orchestration (z. B. Airflow/dbt/dlt), Warehouse (z. B. BigQuery), Lake (z. B. GCS)", "level": 1},
                "ML System: Training, Experiment Tracking, Registry, REST Inference",
                {"text": "Orchestration (z. B. Prefect), MLflow für Runs/Metriken/Modelle", "level": 1},
                "Integration über REST API: Loose Coupling & klare Contracts",
            ],
            "notes": "Mermaid-Diagramm vorhanden; Grenzen & Contracts hervorheben.",
        },
        # 4. Data Flow & Schichten
        {
            "type": "bulleted",
            "title": "Data Flow & Layered Design",
            "bullets": [
                "Layered Approach: Raw → Bronze → Silver → Gold",
                {"text": "Data Quality Checks & Schema Evolution in Transformations (z. B. dbt)", "level": 1},
                "Governance & Reproducibility: versionierter Code + deklarative Transformations",
                "Separation of Concerns: Analytics-Modelle vs ML-Feature-Preparation",
            ],
            "notes": "Bei Fragen: Wo leben Feature Tables? Wie validiert?",
        },
        # 5. ML Training & Lifecycle
        {
            "type": "bulleted",
            "title": "ML System: Training & Lifecycle",
            "bullets": [
                "Experimentation: getrackte Runs, Parameter, Metriken, Artefakte (MLflow)",
                "Versioning: Model Registry & Metadaten für Traceability",
                "Promotion Policy: Challenger vs Champion; env-spezifische Defaults",
                {"text": "Aktuell: manueller Retrain-Trigger; Roadmap: automatisiert (Thresholds/Schedules)", "level": 1},
            ],
            "notes": "Governance & sichere Rollouts verknüpfen; Auditierbarkeit betonen.",
        },
        # 6. Serving & API
        {
            "type": "bulleted",
            "title": "Serving & API Layer",
            "bullets": [
                "REST Endpoints für Inference; Schema in API-Dokumentation (Discoverability)",
                "Trade-off: Model-in-Image vs Model-by-URI",
                {"text": "Status Quo: Default-Model je Environment; Override via URI für Tests", "level": 1},
                "Runtime: Containerized, Deployment auf Managed Compute (z. B. Cloud Run) mit Autoscaling",
            ],
            "notes": "Stabile API-Contracts betonen; Analytics ruft ML zur Anreicherung auf.",
        },
        # 7. Systemintegration
        {
            "type": "bulleted",
            "title": "Integration: Analytics ↔ ML über REST",
            "bullets": [
                "Analytics triggert ML Inference mit Guardrails (Timeouts, Retries, Fallbacks)",
                "Responses enthalten Model Metadata (Version, Training Date) für Observability",
                "Dashboards: historische Metriken + Forecast Overlays kombiniert",
            ],
            "notes": "Loose Coupling unterstreichen: beide Seiten können unabhängig weiterentwickelt werden.",
        },
        # 8. Observability & Monitoring
        {
            "type": "bulleted",
            "title": "Observability, Monitoring & Kostenbewusstsein",
            "bullets": [
                "Zentralisierte Logs (Pipelines + Inference), strukturierte Logs",
                "Model Monitoring: Drift, Performance Snapshots, Error Tracking",
                "Data Pipelines: SLAs, Failures, Lineage Visibility",
                "Kostenkontrollen: Query Pruning, Cache Layers, Storage Lifecycle Policies",
            ],
            "notes": "Als Data Architect sind Reliability & Kosten ebenso wichtig wie Accuracy.",
        },
        # 9. Design-Entscheidungen & Trade-offs
        {
            "type": "bulleted",
            "title": "Wesentliche Design-Entscheidungen & Trade-offs",
            "bullets": [
                "Microservices vs Monolith: Makro-Services mit klaren Boundaries",
                "Environment-Isolation: Dev vs Prod, getrennte Defaults & Configs",
                "Discoverability & Contracts statt enger Kopplung",
                "Auf Erweiterbarkeit gebaut: z. B. A/B-Testing, RAG ohne Kern umzubauen",
            ],
            "notes": "Warum pragmatisch für schrittweise AI/ML-Einführung?",
        },
        # 10. Wirkung & Learnings
        {
            "type": "bulleted",
            "title": "Impact, Ergebnisse & Learnings",
            "bullets": [
                "Reproduzierbare, auditierbare Pipelines und Modelle",
                "Schnelle Iteration: sichere Model Swaps (Champion/Challenger) & metadata-reiche Responses",
                "Skalierbares Fundament für zukünftige ML-Features (A/B-Tests, Auto-Retrain)",
                "Kern-Learning: Architecture-first beschleunigt nachhaltige ML-Lieferung",
            ],
            "notes": "Abschluss: klare Passung zur Data-Architect-Rolle mit wachsender AI/ML-Komponente.",
        },
    ]

# ---------- Bonus / Reserve Slides ----------
reserve_slides_de = [
        {"type": "section", "title": "Bonus Deep Dives", "subtitle": "Für Q&A bei Bedarf"},
        {
            "type": "bulleted",
            "title": "Deep Dive: Data Modeling & Transformations",
            "bullets": [
                "Warehouse-Schemata: Fact/Summary für Analytics; Feature Tables für ML",
                "dbt Contracts, Tests, Docs; Lineage Graph für Impact Analysis",
                "Idempotency & Backfills; Umgang mit Late-Arriving Data",
            ],
        },
        {
            "type": "bulleted",
            "title": "Deep Dive: CI/CD & IaC",
            "bullets": [
                "GitHub Actions Pipelines für Tests, Builds, Releases",
                "Docker Images → Artifact Registry; Infrastruktur via Terraform",
                "Env-spezifische Configs & Secrets Management",
            ],
        },
        {
            "type": "bulleted",
            "title": "Future Roadmap",
            "bullets": [
                "Automatisierte Retraining-Trigger (Data Drift, Performance-Thresholds, Schedules)",
                "A/B-Testing & Canary Deployments für Modelle",
                "Multilingual- oder RAG-Erweiterungen (falls domänenrelevant)",
            ],
        },
        {
            "type": "bulleted",
            "title": "Lessons Learned",
            "bullets": [
                "APIs & Contracts reduzieren Kopplung und beschleunigen Iteration",
                "Monitoring muss Data + Model + Infra umfassen",
                "Frühe Kostentransparenz verhindert spätere Rewrites",
            ],
        },
    ]
