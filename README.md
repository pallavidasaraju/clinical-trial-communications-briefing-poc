# Clinical Trial Communications Briefing

This proof-of-concept demonstrates how study-level clinical trial outputs can be turned into publication-style messages, communication deliverables, and audience-aware briefing plans.

## What it shows

- A synthetic study dataset spanning multiple therapy areas and trial phases
- Poster, manuscript, and slide-deck message framing generated from study outcomes
- A publication-planning table that maps each study to a likely deliverable and target audience
- A simple dashboard for exploring outcome mix and communication workload

## Why it fits Costello Medical

The Costello Medical Analyst/Medical Writer role centers on analysing clinical trial data and presenting findings in formats such as posters, slide decks, and publications. This POC mirrors that workflow with a lightweight communications-planning tool.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
pytest tests/ -q
```
