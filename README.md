# SmartHire AI

## Explainable Resume Screening & Candidate Intelligence Platform

SmartHire AI is an AI-assisted recruitment platform designed to help recruiters analyze job descriptions, screen candidate resumes, rank applicants, identify skill gaps, and generate explainable hiring insights.

Instead of relying only on simple keyword matching, SmartHire combines:

- Resume PDF extraction
- Structured resume analysis
- Job description analysis
- Skill normalization
- Exact skill matching
- Semantic skill matching
- Hybrid matching
- Experience matching
- Education matching
- Project relevance
- Weighted candidate scoring
- Candidate ranking
- Explainable recommendations
- Skill-gap analysis
- Candidate strengths
- Interview-question generation
- Candidate comparison

---

# 1. Problem Statement

Recruiters often receive a large number of resumes for a single job opening.

Manually reviewing every resume can be:

- Time consuming
- Inconsistent
- Difficult to scale
- Prone to keyword bias
- Difficult to explain

Traditional Applicant Tracking Systems may also reject candidates when their resumes use terminology different from the job description.

For example:

- AWS vs Amazon Web Services
- Postgres vs PostgreSQL
- PySpark vs Spark
- Kubernetes vs K8s
- NLP vs Natural Language Processing

SmartHire AI solves this using normalization, exact matching, semantic similarity and transparent weighted scoring.

---

# 2. Solution

SmartHire AI allows a recruiter to:

1. Enter a job description.
2. Extract structured job requirements.
3. Create a job in the system.
4. Upload multiple PDF resumes.
5. Extract candidate information.
6. Normalize candidate skills.
7. Compare candidate skills with job requirements.
8. Calculate multiple matching scores.
9. Generate a final candidate score.
10. Produce a hiring recommendation.
11. Rank candidates for the same job.
12. Explain why each candidate received their score.
13. Identify candidate strengths and skill gaps.
14. Generate interview questions.
15. Compare candidates.

---

# 3. Main Features

## Job Description Analysis

SmartHire extracts:

- Job role
- Required skills
- Preferred skills
- Minimum experience
- Education requirements
- Responsibilities
- Keywords

---

## Resume Analysis

SmartHire extracts:

- Candidate name
- Email
- Phone number
- Skills
- Education
- Projects
- Technologies
- Experience information

PDF resumes are converted into clean text before further processing.

---

## Skill Normalization

Different names for the same technology are converted into a standard representation.

Examples:

| Resume Skill | Normalized Skill |
|---|---|
| Postgres | PostgreSQL |
| Amazon Web Services | AWS |
| PySpark | Spark |
| K8s | Kubernetes |
| NLP | Natural Language Processing |

---

## Exact Skill Matching

Normalized candidate skills are first compared directly against the job requirements.

Example:

```text
Required skill: AWS
Candidate skill: Amazon Web Services

Normalized candidate skill: AWS

Result:
EXACT_MATCH