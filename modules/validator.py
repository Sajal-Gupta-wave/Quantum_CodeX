
from models.schema import Specification, TechpackAnalysis


def validate_specifications(extracted_data):
    """
    Validate Gemini's extracted specifications.
    Converts extraction results into structured records.
    """

    analysis = TechpackAnalysis(
        specifications=extracted_data.get("specifications", [])
    )

    validated = []

    for spec in analysis.specifications:

        # A field marked found must contain a value.
        if spec.status == "found" and not spec.value:
            spec.status = "missing"
            spec.issue = "Specification has no extracted value."

            if not spec.clarification_question:
                spec.clarification_question = (
                    f"Please provide {spec.field_name}."
                )

        validated.append(spec)

    return validated


def calculate_readiness(specifications):
    """
    Calculate production readiness using unresolved critical fields.
    """

    critical_fields = [
        spec for spec in specifications if spec.critical
    ]

    unresolved = [
        spec for spec in critical_fields
        if spec.status not in ["confirmed", "not_applicable"]
    ]

    total = len(critical_fields)

    if total == 0:
        return {
            "readiness_percentage": 0,
            "production_status": "Not Assessed",
            "unresolved_count": 0
        }

    readiness = round(
        ((total - len(unresolved)) / total) * 100
    )

    if len(unresolved) == 0:
        status = "Ready for Production"
    else:
        status = "Pending Clarification"

    return {
        "readiness_percentage": readiness,
        "production_status": status,
        "unresolved_count": len(unresolved)
    }

