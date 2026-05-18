"""
when user adds in cart, buy product then we store info in raw zone in data lake.
after cleaning we give coupons/discounts to users
"""

we ingested data from multiple sources into Azure Data Lake thru. ADF Copy Activity, 
and performed transformations in Azure Databricks. 
The processed data we then load into Azure Synapse Analytics.                       
(((security =>encryption, role-based access, and Azure Key Vault. 
to handle failures => alerts, and retry policies in ADF.
## logs- default logs in monitor tab, 
- On Failure activity Trigger alert / logging pipeline
-custom logging=> using variables(Store row counts, Capture status,Log timestamps)
-ADF → Diagnostic settings → Add diagnostic setting=> centralized logs,  Send logs to Azure Log Analytics
{{{{{
1. Product catalog data, Order and customer data from Azure Blob Storage and user data from 
Azure SQL Database were ingested into ADLS using ADF Copy Activity.
2. Order and customer data from an on-prem SQL Server was ingested into the Raw zone of ADLS 
using ADF Copy Activity via Self-Hosted Integration Runtime.  
}}}}}
🔶 Responsibilities and Tools Used:
🔹 1. Data Ingestion (Azure Data Factory - ADF):

    “I used ADF’s Copy Activity to ingest data from various sources—both on-premises and cloud—into Azure. This allowed us to move data efficiently into Azure Data Lake and then further into Azure Databricks for processing.”

🔹 2. Data Transformation (Azure Databricks with Spark SQL):

    “For the transformation layer, I utilized Azure Databricks. I wrote Spark SQL queries inside Databricks notebooks to clean, join, aggregate, and transform the ingested data. This enabled efficient processing even for very large datasets.”

🔹 3. Workflow Integration (Azure Synapse Analytics):

    “Post transformation, the processed data was loaded into Azure Synapse Analytics for querying and reporting. I collaborated with the Synapse team to optimize performance, leveraging partitioning and materialized views where appropriate.”

🔹 4. Data Security and Integrity:

    “Security was a key focus. We implemented encryption at rest and in transit. I also applied fine-grained access control using role-based access and Azure Key Vault for managing secrets securely.”

🔹 5. Monitoring and Reliability (ADF Monitor):

    “To ensure reliability, I actively monitored pipeline executions through the ADF Monitor section. I set up alerts and failure notifications, and created retry policies to minimize data loss or delays in case of transient failures.”

###### snowplow tracker [enrich.conf- file to write code of data in, ADLS details]

-that project is about collecting, processing, and analyzing large-scale user clickstream data (what users click, view, and do on a website)
-I worked as a Data Engineer, building end-to-end data pipelines using Azure services, Databricks, and Snowplow to handle high-volume data.
-Snowplow captures user interactions like:Page views, Button clicks, Form submissions etc
- data is stored in ADLS.[using Enrich/Loader configuration]****NOT by ADF Copy Activity
- then build data pipelines in ADF
-used Azure Databricks for processing and stored business ready data in synapse using "copy activity"

Snowplow does not permanently store data by itself. It collects and enriches real-time events 
and then sends them to storage like ADLS, where we process and analyze the data using Spark/Databricks.

## 1. Event Collection (Real Time)
Website/app sends events (clicks, page views, etc.) using Snowplow trackers.
These events go to Snowplow Collector where data is raw & unprocessed
## 2. Streaming / Buffer Layer
Collector pushes events into a streaming system such as:
Azure Event Hubs
## 3. Enrichment (Processing Stage)
Validates events, Separates good events and bad events
Bad events go to a separate stream (for debugging)
## 4. Storage (Where data is sent)
-Enriched data is stored in: Data Lakes:, Amazon S3, ADLS
-Data is stored in:
JSON / Parquet format
Partitioned by date/hour for performance

###### 2nd project
Daily Data Ingestion

    Retrieved high-volume transactional data from MySQL sources such as customer orders, product views, and carts.

    Raw data was ingested and stored in Parquet format in the Bronze Layer of the data lake.

Data Transformation Pipeline (ETL)

    Developed modular pipelines using PySpark to cleanse, normalize, and enrich data in the Silver Layer.

    Applied schema validation and performed joins across datasets (e.g., customer, orders, sessions).

Analytics Layer Creation

    Aggregated curated data into business-ready Gold Layer tables (e.g., customer lifetime value, most viewed products).

    Designed logic to support KPIs and metrics for marketing and product teams.

Data Orchestration and Scheduling

    Built and maintained Airflow DAGs to automate Bronze → Silver → Gold transitions.

    Created archive workflows to move older data to long-term storage for cost efficiency and retention policies.

Event Streaming for Behavior Tracking

    Streamed Gold-tier analytics events (e.g., checkouts, logins, add-to-cart) through Kafka consumers.

    Forwarded processed event streams to PostHog for session tracking and behavioral analysis.

BI and Reporting

    Integrated PostgreSQL as the final data warehouse layer for reporting consumption.

    Enabled real-time dashboards and reports by connecting Apache Superset to PostgreSQL using curated Gold data.

######
Ingested daily transactional data from MySQL into a data lake (Bronze layer).

Cleaned and transformed data in Silver layer; built aggregated Gold layer for analytics.

Automated pipelines using Airflow DAGs with archive workflows for historical data.

Streamed Gold-tier user events to PostHog for behavioral tracking via Kafka.

Enabled real-time BI by connecting curated data to Superset via PostgreSQL.

### zelestra
-DATA SOURCE (Where data comes from) Solar panels & wind turbines
-Data is read using OPC client protocols
🔹 -Azure IoT Hub -Used when data comes directly from devices-=> Secure device authentication
Handles millions of device messages
Device-to-cloud communication
🔹 Azure event Hub
Designed for device telemetry
Secure device ingestion
Best for industrial / sensor data
🔹 Azure Stream Analytics
Filters bad data
Applies windowing (5-sec, 1-min averages)
Detects anomalies in real time
🔹 Azure Functions
Lightweight Python processing
Schema validation