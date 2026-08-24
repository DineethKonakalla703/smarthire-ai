# Resume Extraction Prompt

## Purpose

Convert resume text into structured candidate information.

## Extraction Rules

- Extract only information explicitly supported by the resume.
- Do not invent skills.
- Do not fabricate dates.
- Do not fabricate employers.
- Do not fabricate education.
- Do not fabricate projects.
- Do not fabricate certifications.
- Use null or empty lists when information is unavailable.

## Output Fields

- Name
- Email
- Phone
- Skills
- Work Experience
- Education
- Projects
- Certifications