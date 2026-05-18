### synapse/Amazon Redshift     [[[[Data Warehouse + Analytics Engine]
Azure Synapse Analytics is also a cloud-based data warehouse and analytics platform, but it is not a dashboarding tool by itself.
It stores, processes, and queries data — but you need a BI tool like Power BI to create dashboards.

##  Amazon Athena – Query Engine for S3
🔍 What is it?

Amazon Athena is a serverless SQL query service that lets you query data directly from S3 using standard SQL.

## AWS Step Functions
Purpose: Serverless orchestration of AWS services and tasks (like ADF pipelines)

Features:

    Define workflows as a state machine (JSON/YAML)

    Coordinate Glue, Lambda, EMR, ECS, etc.

Use Case: Complex pipelines involving multiple services with retries, branching, error handling

### ADF/ AWS Glue – ETL & Data Integration Service
🔍 What is it?

AWS Glue is a fully managed ETL (Extract, Transform, Load) service used for:

Orchestrate pipelines

Move & transform data

Connect to many data sources

Schedule workflows

🧠 Use Case:

    You want to process raw data from S3, clean it with PySpark, and write the result back to S3 or Redshift.

### S3 Versioning	(visible when creating bucket , properties => enable Versioning && files tab- show versions - version id visible)
Keeps all versions of a file — allows restores and backups

## Lifecycle Rules: 
This is a cost-saving practice that can move your files to AWS Glacier (The AWS Data Archive Service) or to some other S3 storage class for cheaper storage of old data or completely delete the data after the specified time.

# You upload a file data.csv, then upload another file with the same name.

If versioning is enabled, S3 stores both versions:

    data.csv (v1)

    data.csv (v2)

⚠️ Note:

    It can increase storage costs.

    You can permanently delete a version if needed.

## S3 ACL	
Object-level access control (older method, use IAM/Bucket Policy preferred)

## when creating bucket => permissions => create bucket policy => generate policy

### S3 CORS-{{{CROSS ORIGIN RESOURCE SHARING} [add code and policy in s3 to give access to frontend]

## How to Access Amazon S3 Bucket?
You can work and access the Amazon S3 bucket by using any one of the following methods

AWS Management Console
AWS CLI Commands
Programming Scripts ( Using boto3 library of Python )

## ✅ 1. What is an Object in Amazon S3?

An object is the fundamental unit of data stored in S3.

Each object consists of:

Data	    The actual file/content (e.g., CSV, image, video, Parquet, etc.)
Key	        A unique identifier for the object within a bucket (like a file path/name)
Metadata	Additional data about the object (e.g., file type, creation date)
Version ID	If versioning is enabled, each version gets a unique ID

📝 Example:
Storing a file sales.csv in s3://my-bucket/data/2025/ →
It becomes an object with:

    Key: data/2025/sales.csv

    Content: the CSV file

    Metadata: file size, content type (text/csv), etc.

### Buckets (like folders)

    Top-level container for storing data (like folders)

    Each S3 bucket name is globally unique

    [[[You store objects inside buckets]

🧠 Example: s3://company-data-bucket

## Objects //// Files/data stored in a bucket

    Can be anything: CSVs, logs, images, backups, documents

    Identified by a key (like a filepath inside the bucket)

🧠 Example Key: logs/2025/06/summary.json

##  Regions

    AWS has regions like us-east-1, ap-south-1, etc.

    You create buckets in a specific region

    Data is replicated across multiple availability zones within that region for durability

🧠 Why Region Matters:
To reduce latency, meet data residency requirements, and optimize cost.

## ✅ 3. Why Do Industries Prefer S3?

🔁 Scalability	Can store petabytes or more without provisioning
💰 Cost-effective	Pay only for what you use (storage & requests)
🧱 Durability (11 9s)	99.999999999% durability — automatically replicated across zones
🔐 Security	IAM roles, bucket policies, encryption (SSE/KMS), access logs
🔄 High Availability	Designed for 99.99% uptime across multiple AZs
🚀 Integration	Works seamlessly with Glue, Athena, Redshift, Databricks, ADF, EMR, etc.
🔍 Query in-place	Use Athena or Redshift Spectrum without moving data
🌎 Global Access	Access from anywhere using REST API, SDKs, CLI
🗃️ Object Lifecycle	Archive to Glacier or delete based on rules
🔄 Versioning	Keeps history of changes to objects

### ✅ What is IAM?

IAM lets you control who (users, roles) can access which AWS services and what actions they can perform.
🛡️ Key Concepts:

    Users: Actual person or service

    Groups: Collections of users (e.g., Admins, Analysts)

    Roles: Temporary access (used by services like Glue, EMR, etc.)

    Policies: JSON documents defining permissions

## 2️⃣ Bucket Policies (Resource-Based Access)
✅ What are they?

Bucket policies are attached to an S3 bucket and define what actions can be performed by which principals.
🛡️ Used to:

    Allow access to specific IAM roles, AWS accounts, or public users

    Deny access from certain IPs

    Require encryption (SSE)

## 3️⃣ Encryption
✅ Why Encrypt?

To protect data at rest and in transit — required by compliance standards (e.g., GDPR, HIPAA).
🔐 Types of Encryption in S3:
Type	Description
SSE-S3	Server-side encryption with S3-managed keys
SSE-KMS	Uses AWS Key Management Service (KMS) keys
SSE-C	Customer-provided keys
Client-side	Encrypt before uploading (e.g., via SDKs)

## ✅ What is AWS Lake Formation? [[[Row/column-level governance]]

Lake Formation is a data lake governance and security tool that sits on top of S3.
🔧 What it does:

    Fine-grained access control (down to row/column)

    Centralized data catalog

    Manage permissions for services like Athena, Glue, Redshift

    Mask sensitive columns (e.g., PII)

🛠️ Example Use Case:

    Allow analyst to see only columns: id, name, region

    Restrict access to columns like ssn, credit_card_number

###### A bucket is considered public if any user can list the contents of the bucket[by adding full s3 path of file], and private if the bucket's contents can only be listed or written by certain S3 users[need pre-signed url which is generated at backend].

###################
pip install boto3 requests
docker-compose up -d

python upload_data_to_minio.py
spark-submit --packages org.apache.hadoop:hadoop-aws:3.3.1,org.postgresql:postgresql:42.2.18 etl_s3_to_postgres.py

docker exec -it c4c305aa69e0 psql -U postgres -d sparkdemo
SELECT * FROM public.users;

      - "9000:9000"  => Applications connecting to MinIO as an S3 backend
      - "9001:9001" 