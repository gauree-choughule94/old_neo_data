##         │
        ▼
   [Raw Zone/Bronze – source data]   ← ADF Copy activity (as-is ingestion)
        │
        ▼
   [Staged Zone/Silver – cleaned & transformed] ← ADF Data Flow / Databricks (clean + transform) 
        │
        ▼
   [Curated Zone/Gold – business-ready data] ← ADF pipelines (business-ready, reporting layer)  

######
| Concept              | Lives In           |
| -------------------- | ------------------ |
| Raw / Bronze         | ADLS Gen2          |
| Staged / Silver      | ADLS Gen2          |
| Curated / Gold       | ADLS Gen2          |
| Hot / Cool / Archive | ADLS Gen2 / Blob   |
| ADF                  | Orchestration only |
| Synapse              | Query & processing |

ADF = Moves data
ADLS = Stores data (layers + tiers)
Synapse = Queries & processes data

### ADF  [ADF is an orchestration & movement tool, not storage.]
1. Azure Data Factory (ADF) is a cloud-based ETL and data integration service that helps you [[[ETL] move and transform data from various sources to destinations.
2. It provides pipelines, dataflows, and activities, triggers =>  to orchestrate and automate data workflows.
3. ADF supports on-premises, cloud, and SaaS data sources, enabling modern data engineering and analytics solutions.

******* Azure Data Factory (ADF) is a cloud-native ETL/ELT service used to:

-Ingest data from multiple sources
-Moves data
-Transform data                                # "home" tab
-Schedules pipelines
-Orchestrate workflows

## What is Azure Synapse Analytics?

Azure Synapse is a unified analytics platform combining:

-Data Warehousing (Dedicated SQL Pool)
-Big Data Analytics (Spark)
-Data Integration (Pipelines)

Used for: Enterprise Data Warehousing, Advanced analytics, BI workloads

## Explain ADF pipeline architecture.

Linked Services – connection info
Datasets – data structure reference
pipeline/Activities – Copy, Data Flow, Notebook
Triggers – Schedule/Event-based
Integration Runtime – compute layer

## How do you handle incremental loads in ADF?
1. Check Row Count Difference [source vs target]

If target has fewer rows but matches last + new changes → incremental load worked.

2. Check Audit / Watermark Columns

Look for last_modified_date, created_date, or incremental key (e.g., auto-increment ID).

See if only records greater than last watermark exist in target.

Example: SELECT MAX(last_modified_date) FROM target_table, should match the last loaded timestamp.

3. Lookup activity to fetch last processed value (Last processed timestamp or ID, Pipeline name, Table name, Load status- Store it in a pipeline variable (e.g., lastWatermark).)

4. Check CDC / Change Tables (if used)

If CDC (Change Data Capture) is enabled, verify only the captured changes have been loaded.

5. Check Logs / Metadata Table

In ADF/ETL pipelines, usually a control/audit table stores last load timestamp or batch ID.

Verify current run picked up only data after that timestamp.

6. Sample Record Verification

Pick a few records created/updated after last load time in source and check if they exist in target.

Ensure old records are not reloaded (avoiding duplicates).

## What is Azure Event Hubs? => Azure Event Hubs is a big data streaming platform used for:

Real-time data ingestion

Millions of events per second

IoT & log streaming

### Example end-to-end Azure Data Architecture

Source Systems
   ↓
Azure Data Factory
   ↓
ADLS Gen2 (Bronze/Silver/Gold)
   ↓
Azure Synapse Analytics
   ↓
Power BI / ML Models

## How do you optimize Azure Synapse performance?

1. Proper distribution (Hash / Round Robin)
-In Synapse, data is distributed across 60 compute nodes (distributions).
✅ Hash Distribution

Rows are distributed based on a hash key column

Ensures related data lands on the same node

**** Why it improves performance: => Minimizes data shuffling during joins

************ When to use: Large fact tables

⚠️ Round Robin Distribution

Data is distributed evenly without a key

🚫 Replicated Tables (Extra Tip)

Copies table to all nodes

Best for small dimension tables

Eliminates join movement

2. Partition large tables => fast performance, Parallel Processing

3. Use materialized views => A pre-computed and stored query result, unlike a regular view.

🔹 Why It Improves Performance

✔ Avoids recalculating complex joins & aggregations
✔ Reduces query execution time
✔ Automatically updated when base tables change

4. Avoid small files

## How do you manage cost in Azure data platforms?

1. Pause Synapse when not in use => In Azure Synapse Dedicated SQL Pool, compute and storage are billed separately:

Compute (DWUs) → expensive

Storage → relatively cheap

When you pause Synapse:

Compute billing stops

Data remains stored

2. Use Serverless SQL for ad-hoc

3. Optimize data storage tiers => Azure Blob / ADLS Gen2 provides:

Hot – frequently accessed 

Cool – infrequently accessed

Archive – rarely accessed

4. Monitor with Azure Cost Management => A built-in Azure service for:

Cost tracking

Budget alerts

Forecasting

## Bronze, Silver, and Gold represent data quality layers, while Hot, Cool, and Archive represent storage cost tiers.
In practice, Gold and Silver are stored in Hot tier for performance, while Bronze starts in Hot and is later moved to Cool or Archive to reduce cost.

## How do you handle client presentations?

Simple architecture diagrams

Business outcome focus

Cost & ROI explanation

Live demos when possible

## How do you mentor junior team members?

Design reviews

Coding best practices

Azure Well-Architected Framework

Hands-on walkthroughs

Knowledge-sharing sessions

## How do you align architecture with business objectives?

Understand KPIs 
-KPI stands for Key Performance Indicator.
-KPIs are measurable values that show how well a business, team, or system is achieving its goals.
-KPIs = “How do we know we are doing well?”

Examples: Data pipeline success rate, Data latency (ingestion → report), Query response time, Data freshness

Design SLA-based pipelines

Enable self-service analytics

Optimize cost vs performance