# Skill Normalization

SmartHire AI normalizes different skill names and aliases into canonical skill names before candidate matching.

## Why Skill Normalization Is Needed

A resume and a job description may describe the same technology using different terms.

Examples:

| Raw Skill | Canonical Skill |
|---|---|
| Postgres | PostgreSQL |
| Postgre SQL | PostgreSQL |
| Amazon Web Services | AWS |
| JS | JavaScript |
| PySpark | Spark |
| Apache Spark | Spark |
| K8s | Kubernetes |
| Microsoft Azure | Azure |

Without normalization, equivalent skills may incorrectly appear as missing.

## Processing Flow

Raw Skill

→ Clean Whitespace

→ Alias Detection

→ Canonical Skill Mapping

→ Duplicate Removal

→ Matching Engine

## Example

Input:

```text
Python
Postgres
Amazon Web Services
AWS
PySpark
K8s