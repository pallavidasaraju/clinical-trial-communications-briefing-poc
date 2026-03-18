import pandas as pd


def build_study_dataset():
    rows = [
        ("CM-101", "Oncology", "Phase II", "Progression-free survival improved", "positive", "scientific congress"),
        ("CM-102", "Immunology", "Phase III", "Primary endpoint met in severe cohort", "positive", "medical affairs"),
        ("CM-103", "Neurology", "Phase II", "Exploratory biomarker signal observed", "mixed", "advisory board"),
        ("CM-104", "Rare Disease", "Phase III", "Patient-reported outcomes improved", "positive", "patient advocacy"),
        ("CM-105", "Cardiology", "Phase II", "Safety profile consistent with prior studies", "supportive", "slide deck"),
        ("CM-106", "Respiratory", "Phase I", "Dose escalation completed with manageable events", "supportive", "internal briefing"),
    ]
    return pd.DataFrame(
        rows,
        columns=["study_id", "therapy_area", "phase", "primary_endpoint", "outcome", "audience"],
    )


def build_trial_message_map(studies: pd.DataFrame):
    headline = studies.iloc[0]["primary_endpoint"]
    return {
        "poster": f"Poster headline: {headline}",
        "manuscript": f"Manuscript focus: {studies.iloc[1]['therapy_area']} evidence and clinical context.",
        "slide_deck": f"Slide narrative: {len(studies)} studies aligned into one communication plan.",
    }


def build_publication_plan_rows(studies: pd.DataFrame):
    deliverable_map = {
        "scientific congress": "Poster",
        "medical affairs": "Slide Deck",
        "advisory board": "Advisory Summary",
        "patient advocacy": "Plain Language Summary",
        "slide deck": "Slide Deck",
        "internal briefing": "Internal Briefing",
    }
    plan = studies.copy()
    plan["deliverable"] = plan["audience"].map(deliverable_map)
    plan["target_audience"] = plan["audience"]
    plan["core_message"] = plan["primary_endpoint"]
    return plan[["study_id", "deliverable", "target_audience", "core_message"]]
