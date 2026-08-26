# SmartHire AI

## Explainable Resume Screening & Candidate Intelligence Platform

SmartHire AI is an AI-assisted recruitment platform designed to help recruiters analyze job descriptions, screen candidate resumes, rank applicants, identify skill gaps, and generate explainable hiring insights.

The platform combines deterministic screening logic with semantic matching and structured extraction to provide a more transparent alternative to simple keyword-based resume screening.

SmartHire AI supports:

- Job description analysis
- PDF resume parsing
- Structured resume extraction
- Skill normalization
- Exact skill matching
- Semantic skill matching
- Hybrid matching
- Experience matching
- Education matching
- Project relevance scoring
- Weighted candidate scoring
- SHORTLIST / REVIEW / REJECT recommendations
- Multiple candidates per job
- Candidate ranking
- Screening history
- Candidate strengths
- Skill-gap analysis
- Skill-level evidence
- Interview-question generation
- Candidate comparison
- Recruiter dashboard
- PostgreSQL persistence

---

# 1. Problem Statement

Recruiters often receive a large number of resumes for a single job opening.

Manually reviewing every resume can be:

- Time consuming
- Inconsistent
- Difficult to scale
- Prone to keyword bias
- Difficult to explain
- Hard to compare objectively across candidates

Traditional resume-screening systems may also fail when a resume and job description use different terminology for the same skill.

Examples include:

- AWS vs Amazon Web Services
- Postgres vs PostgreSQL
- PySpark vs Spark
- Kubernetes vs K8s
- NLP vs Natural Language Processing

A candidate may have the required knowledge but still be missed by a strict keyword-based system.

SmartHire AI addresses this by combining:

- Skill normalization
- Exact matching
- Semantic similarity
- Hybrid skill matching
- Transparent weighted scoring
- Explainable recommendations
- Candidate ranking
- Skill-gap analysis

The system is designed to support recruiters rather than replace them.

---

# 2. Solution

SmartHire AI provides an end-to-end workflow for screening multiple candidates against the same job.

The recruiter can:

1. Enter a job description.
2. Analyze and extract structured job requirements.
3. Create a job in the system.
4. Upload multiple candidate resumes in PDF format.
5. Extract structured candidate information.
6. Normalize candidate skills.
7. Compare candidate skills against job requirements.
8. Perform exact and semantic matching.
9. Evaluate experience and education.
10. Evaluate project relevance.
11. Calculate a weighted final score.
12. Generate a recommendation.
13. Store the screening result in PostgreSQL.
14. Rank candidates for the same job.
15. Identify candidate strengths.
16. Identify missing required skills.
17. Generate recruiter-facing interview questions.
18. Compare candidates using scores, strengths and gaps.

---

# 3. Main Features

## 3.1 Job Description Analysis

SmartHire analyzes raw job-description text and converts it into structured requirements.

The extracted information can include:

- Job role
- Required skills
- Preferred skills
- Minimum experience
- Education requirements
- Responsibilities
- Keywords

Example:

```text
Role:
Data Engineer

Required Skills:
Python
AWS
Spark
PostgreSQL




Preferred Skills:
Docker
Kubernetes

Minimum Experience:
3 years

Education:
Bachelor degree in Computer Science


## Demo Video

The complete SmartHire AI demo video is available here:

[Watch SmartHire AI Demo Video](https://drive.google.com/file/d/12W3ye_uf26ITUfIA6HVPLlfmxZEaBbsI/view?usp=sharing)