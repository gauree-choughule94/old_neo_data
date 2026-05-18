duplicate => based on rows

filter => where

## ELT (Can handle huge raw data, Cloud DW / Big Data)

Extract: Copy raw CSV files from Blob Storage → Load into Azure Data Lake or Synapse staging table(DW).

Transform: Use SQL inside Synapse or Databricks notebooks to aggregate and clean data for reporting.

### ETL (Data volume => Smaller, pre-processed, [Traditional DW])

Extract: Pull data from on-prem SQL Server or API.

Transform: Use ADF Mapping Data Flow or Databricks notebook to clean/aggregate data.

Load: Push transformed data into Azure Synapse Analytics.