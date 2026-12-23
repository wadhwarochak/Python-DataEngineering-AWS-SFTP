# Python Data Engineering – AWS SFTP Pipeline

## Project Overview

A Python-based data engineering pipeline that incrementally ingests CSV files from an SFTP server, stores original files in an AWS S3 Landing Zone, converts them into Apache ORC format, and loads partitioned data into an S3 Raw Zone.

## Architecture

```text
SFTP Server
    |
    v
Python File Discovery
    |
    v
New File Identification
    |
    v
AWS S3 - Landing Zone
    |
    v
CSV to ORC Transformation
    |
    v
Date-Based Partitioning
    |
    v
AWS S3 - Raw Zone
```

## Key Features

- SFTP connectivity and file discovery
- Incremental file ingestion
- Duplicate file detection
- AWS S3 integration
- CSV to ORC conversion
- Date-based partitioning
- Error handling and logging
- Automated testing using Pytest

## Technology Stack

| Category | Technology |
|---|---|
| Programming | Python |
| SFTP | Paramiko |
| Cloud | AWS |
| Storage | Amazon S3 |
| AWS SDK | Boto3 |
| Data Processing | Pandas, PyArrow |
| File Format | CSV, ORC |
| Distributed Processing | PySpark |
| Testing | Pytest |

## S3 Data Lake Structure

```text
s3://data-lake/
    landing/
        customers/
        orders/

    raw/
        customers/
            year=YYYY/month=MM/day=DD/
        orders/
            year=YYYY/month=MM/day=DD/
```

## Project Status

- [x] Python environment setup
- [x] Project directory structure
- [x] Dependencies installation
- [x] Initial configuration
- [ ] SFTP connectivity
- [ ] Incremental file discovery
- [ ] S3 Landing Zone
- [ ] CSV to ORC transformation
- [ ] S3 Raw Zone
- [ ] Date partitioning
- [ ] Testing and documentation

## Objective

Build a practical Python Data Engineering POC demonstrating incremental ingestion, cloud storage, data transformation, and data lake architecture using AWS.