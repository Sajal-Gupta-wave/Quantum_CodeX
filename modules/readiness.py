
def calculate_order_readiness(specifications):
    """
    Calculate readiness from saved database specifications.

    Only buyer-confirmed or explicitly not-applicable
    critical fields count as resolved.
    """

    critical_fields = [
        spec for spec in specifications
        if spec["critical"]
    ]

    total = len(critical_fields)

    if total == 0:
        return {
            "readiness_percentage": 0,
            "production_status": "Not Assessed",
            "unresolved_count": 0
        }

    resolved = [
        spec for spec in critical_fields
        if spec["status"] in ["confirmed", "not_applicable"]
    ]

    unresolved_count = total - len(resolved)

    percentage = round((len(resolved) / total) * 100)

    if unresolved_count == 0:
        status = "Ready for Production"
    else:
        status = "Pending Clarification"

    return {
        "readiness_percentage": percentage,
        "production_status": status,
        "unresolved_count": unresolved_count
    }

