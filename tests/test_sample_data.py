from sample_data import (
    build_publication_plan_rows,
    build_study_dataset,
    build_trial_message_map,
)


def test_build_study_dataset_has_expected_columns():
    studies = build_study_dataset()

    assert {"study_id", "therapy_area", "phase", "primary_endpoint", "outcome", "audience"} <= set(studies.columns)
    assert len(studies) >= 6


def test_trial_message_map_returns_multiple_formats():
    studies = build_study_dataset()
    messages = build_trial_message_map(studies)

    assert {"poster", "manuscript", "slide_deck"} <= set(messages.keys())
    assert all(messages[key] for key in ("poster", "manuscript", "slide_deck"))


def test_publication_plan_rows_align_to_source_studies():
    studies = build_study_dataset()
    plan = build_publication_plan_rows(studies)

    assert len(plan) == len(studies)
    assert {"study_id", "deliverable", "target_audience", "core_message"} <= set(plan.columns)
