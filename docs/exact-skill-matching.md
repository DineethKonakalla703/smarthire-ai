# Exact Skill Matching

SmartHire AI performs deterministic skill matching after skill normalization.

## Purpose

The exact skill matching engine compares normalized skills extracted from a job description with normalized candidate skills.

Each job skill receives an explainable matching status.

## Match Statuses

### EXACT_MATCH

The candidate contains the requested canonical skill.

Example:

Job requirement:

AWS

Resume:

Amazon Web Services

After normalization:

AWS = AWS

Result:

EXACT_MATCH

### MISSING

The candidate does not contain the requested skill.

Example:

Job requirement:

Kubernetes

Candidate skills:

Docker

Result:

MISSING

## Required Skill Coverage

Required skill coverage is calculated as:

Matched Required Skills / Total Required Skills × 100

Example:

3 required skills are matched out of 4.

3 / 4 × 100 = 75%

Required Skill Coverage = 75%

## Preferred Skill Coverage

Preferred skill coverage is calculated using the same method.

Example:

1 preferred skill is matched out of 2.

1 / 2 × 100 = 50%

Preferred Skill Coverage = 50%

## Deterministic Skill Score

SmartHire AI currently combines required and preferred coverage using:

- Required skills: 80%
- Preferred skills: 20%

Example:

Required coverage = 75%

Preferred coverage = 50%

Calculation:

75 × 0.80 = 60

50 × 0.20 = 10

Skill Score = 70%

## Explainability

Unlike a single opaque AI score, SmartHire provides the recruiter with:

- Skills that matched
- Skills that are missing
- Required skill coverage
- Preferred skill coverage
- Skill score

This makes the matching process easier to understand and review.

## Future Matching Layers

The skill score represents only one component of the final candidate score.

Later stages can combine it with:

- Experience matching
- Education matching
- Semantic similarity
- Project relevance
- Confidence scoring