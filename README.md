# Enterprise Data Governance & Analytics Platform

Welcome to the Enterprise Data Governance & Analytics Platform. This system is a highly scalable, microservices-based application built to serve as a single pane of glass for enterprise metadata management, data quality monitoring, business glossaries, and analytics. 

It is designed with an enterprise-grade architecture resembling industry-leading solutions like Microsoft Purview, Collibra, and Alation.

## 🌟 Enterprise Features

### 1. Automatic Metadata Scanner
Eliminates manual dataset entry via automated discovery. Natively connects to AWS S3, PostgreSQL, MySQL, SQL Server, Oracle, MongoDB, Snowflake, CSV, Excel, and Parquet. Automatically discovers and catalogs schemas, tables, columns, relationships, and owners.

### 2. Deep Data Profiling
For every dataset, the platform runs extensive profiling to calculate Null %, Duplicate %, Distinct %, Max, Min, Average, Median, Standard Deviation, inferred data types, and pattern detection (e.g., regex matching for emails or SSNs).

### 3. Advanced Business Rules Engine
Goes beyond basic null checks. Supports complex logical validation:
- `IF Revenue < 0 THEN Fail`
- `IF Salary > 5 Cr THEN Notify HR`
- `IF GST Number Invalid THEN Reject Record`

### 4. Data Steward Workflows
Strict governance pipelines modeling the exact workflows of enterprise tools like Collibra:
`Data Owner → Data Steward → Approver → Published`

### 5. AI Data Assistant (Practical NLP)
A deeply integrated AI assistant. Ask questions in plain English: *"What datasets contain Customer ID?"* 
The AI returns the exact datasets, columns, ownership, quality scores, and lineage graphs, skipping the SQL writing entirely.

### 6. SQL Query Studio
A browser-based SQL Editor featuring saved queries, execution history, explain plans, and immediate CSV export capabilities for analysts.

### 7. Drag-and-Drop KPI Builder
Empower business users with a dynamic dashboard builder. Drag and drop charts, apply filters, and export results directly to PDF or Excel.

### 8. Compliance & Security (GDPR/PII)
Automated PII detection and sensitive data scanners. Enforce data masking, retention policies, and data classification tags (Public, Internal, Highly Restricted). Essential for banking and healthcare.

### 9. Enterprise Version Control
Complete immutability. Supports Metadata Versioning, Glossary Versioning, Dataset Versioning, and Schema Versioning, allowing instant rollbacks to previous states.

### 10. Observability & Monitoring
Never fly blind. Built-in hooks for Prometheus, Grafana, health checks, RED metrics, distributed tracing, and centralized logging.

### 11. Global Search (ElasticSearch)
Instant discovery. Global autocomplete search across glossaries and catalogs with advanced filtering and saved search profiles.

### 12. AI Analytics & Predictive Quality
Explain why data quality dropped, predict future quality degradation, and automatically suggest missing validation rules based on historical data patterns.

---

## Core UI Interfaces

### 1. Executive Dashboard
High-level overview of the data estate, KPI cards, and dataset growth visualizations.
![Executive Dashboard](./docs/screenshots/executive_dashboard.png)

### 2. Data Catalog
Grid of data assets with domain tags, confidentiality badges, and integrated health scores.
![Data Catalog](./docs/screenshots/data_catalog.png)

### 3. Business Glossary
Hierarchical data table of approved and drafted business terms.
![Business Glossary](./docs/screenshots/business_glossary.png)

### 4. Data Quality Monitoring
System health progress bar and real-time validation rule tracking.
![Data Quality Dashboard](./docs/screenshots/data_quality.png)

### 5. Data Lineage (Preview)
Directed graph illustrating source-to-target data lineage and transformation pipelines.
![Data Lineage](./docs/screenshots/data_lineage.png)

---

## 🏛️ Architecture Decisions

The platform uses a distributed microservices architecture, communicating over REST and interacting with a centralized PostgreSQL database. 

### Design Patterns
- **Repository Pattern**: Abstracts data access logic.
- **Service Layer**: Decouples business logic from API routers.
- **Dependency Injection**: Maximizes testability in FastAPI.
- **Event-Driven Architecture**: Designed for async processing (e.g. metadata scanning).
- **CQRS (Optional)**: Separation of read/write models for heavy analytics loads.

### Technology Choices
- **Why FastAPI?** Asynchronous by default, incredible performance, and automatic OpenAPI generation.
- **Why PostgreSQL?** ACID compliant, battle-tested, and supports advanced JSONB querying.
- **Why JSONB?** Allows dynamic schema storage (like dashboard configurations and metadata tags) without sacrificing relational integrity.
- **Why React?** Massive ecosystem, component reusability, and flawless SPA experiences via Vite.

### Security
- **JWT & RBAC**: Stateless authentication with granular Role-Based Access Control.
- **Rate Limiting**: Protects APIs from abuse.
- **Audit Logs**: Immutable tracking of who changed what and when.

### Performance
- **Indexes**: Strategic B-Tree and GIN indexes on DB columns.
- **Caching**: Redis implementation for heavily accessed glossary terms.
- **Pagination & Lazy Loading**: Optimizes frontend rendering and DB queries.

### Testing Strategy
- **Backend**: Pytest, Integration Tests, Mocking.
- **Frontend**: React Testing Library, DOM assertions.
- **E2E**: Playwright scripts simulating user journeys.

---

## 🚀 Quick Start (Local Development)

### Prerequisites
- Docker & Docker Compose
- Node.js (v20+)
- Python (v3.12+)

### Running the Services
1. **Start the Infrastructure (PostgreSQL, Redis, MinIO)**
   ```bash
   cd deployment
   docker-compose up -d
   ```

2. **Start a Microservice** (e.g. Catalog Service)
   ```bash
   cd catalog-service
   pip install -r ../requirements.txt
   uvicorn main:app --reload --port 8001
   ```

3. **Start the Frontend**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

---

## 🗺️ Roadmap & Integrations
Upcoming enterprise data warehouse and lakehouse integrations:
- Snowflake
- Databricks
- Microsoft Fabric
- Google BigQuery
- ElasticSearch (for Global Search)

*This project is highly useful for Enterprise Data Teams, Analytics Engineers, Data Stewards, and Chief Data Officers looking to govern their massive data estates.*
