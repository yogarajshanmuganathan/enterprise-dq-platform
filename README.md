Enterprise Data Quality Platform
Airflow + dbt + PostgreSQL (Dockerized)

Designed and implemented a containerized data platform with incremental ingestion,
Bronze-Silver-Gold modeling, metadata-driven pipeline logging, and automated
data quality testing using dbt.


• Incremental ingestion with watermark logic
• Bronze → Silver → Gold architecture
• Airflow orchestration
• dbt transformation and testing
• Metadata-driven monitoring
• Dockerized environment

2️⃣ FINAL ARCHITECTURE
                   ┌────────────────────────┐
                   │        User / BI       │
                   │     (Power BI / SQL)   │
                   └────────────┬───────────┘
                                │
                                ▼
                        ┌────────────────┐
                        │   GOLD Layer   │
                        │ Aggregations   │
                        └────────┬───────┘
                                 │
                                 ▼
                        ┌────────────────┐
                        │   SILVER Layer │
                        │ Cleaned Models │
                        │ dbt transforms │
                        └────────┬───────┘
                                 │
                                 ▼
                        ┌────────────────┐
                        │   BRONZE Layer │
                        │ Raw Ingested   │
                        │ Incremental    │
                        └────────┬───────┘
                                 │
                                 ▼
                       ┌──────────────────┐
                       │ Ingestion Script │
                       │ Watermark Logic  │
                       └────────┬─────────┘
                                │
                                ▼
                        ┌────────────────┐
                        │  Airflow DAG   │
                        │ Orchestration  │
                        └────────┬───────┘
                                 │
                                 ▼
                        ┌────────────────┐
                        │ PostgreSQL DB  │
                        │ + Metadata     │
                        └────────────────┘

3️⃣ FOLDER STRUCTURE (FINAL DESIGN)
enterprise-dq-platform/
│
├── dags/
│   └── enterprise_dq_pipeline.py
│
├── ingestion/
│   └── incremental_loader.py
│
├── dq_dbt/
│   ├── models/
│   │   ├── silver_orders.sql
│   │   ├── gold_sales_summary.sql
│   │   └── schema.yml
│   ├── dbt_project.yml
│
├── data/
│   └── raw/orders_batch1.csv
│
├── monitoring/
│
├── powerbi/
│
├── docker-compose.yml
├── Dockerfile
└── README.md
