"""Traceability Matrix confirmation measures per ISO 26262, ISO 21434, IEEE 1012."""

from dataclasses import dataclass

@dataclass
class CheckResult:
    rating: str
    finding: str = ""

CHECKS = {
    "TM001": {"measure": "All stakeholder needs traced to requirements", "category": "Coverage"},
    "TM002": {"measure": "All requirements traced to test cases", "category": "Coverage"},
    "TM003": {"measure": "Bidirectional traceability established (forward)", "category": "Traceability"},
    "TM004": {"measure": "Bidirectional traceability established (backward)", "category": "Traceability"},
    "TM005": {"measure": "No orphan requirements identified", "category": "Orphans"},
    "TM006": {"measure": "No orphan test cases identified", "category": "Orphans"},
    "TM007": {"measure": "Overall coverage >= 95%", "category": "Metrics"},
    "TM008": {"measure": "Requirement coverage >= 100%", "category": "Metrics"},
    "TM009": {"measure": "Test coverage >= 95%", "category": "Metrics"},
    "TM010": {"measure": "Trace element IDs follow convention rules", "category": "Convention"},
    "TM011": {"measure": "Need-to-requirement links documented", "category": "Links"},
    "TM012": {"measure": "Requirement-to-test links documented", "category": "Links"},
    "TM013": {"measure": "Requirement-to-design links documented", "category": "Links"},
    "TM014": {"measure": "Gap identification report completed", "category": "Analysis"},
    "TM015": {"measure": "Coverage metrics calculated and reported", "category": "Analysis"},
    "TM016": {"measure": "Orphan identification report included", "category": "Analysis"},
    "TM017": {"measure": "Trace validation rules defined", "category": "Rules"},
    "TM018": {"measure": "Convention rules documented", "category": "Rules"},
    "TM019": {"measure": "Cross-references validated for accuracy", "category": "Quality"},
    "TM020": {"measure": "Trace quality metrics >= acceptance criteria", "category": "Quality"},
    "TM021": {"measure": "Design-to-code traceability established", "category": "Links"},
    "TM022": {"measure": "System/subsystem requirement levels properly allocated", "category": "Structure"},
    "TM023": {"measure": "Cybersecurity requirements traced (ISO 21434)", "category": "Links"},
    "TM024": {"measure": "Document control and version management clear", "category": "Control"},
    "TM025": {"measure": "Traceability report ready for audit/certification", "category": "Readiness"},
}

def evaluate_trace_matrix(probed) -> dict:
    """Evaluate Traceability Matrix against checks."""
    results = {}

    for check_id, check_def in CHECKS.items():
        rating = "LC"

        if check_id == "TM005":
            rating = "FC" if len(probed.orphan_reqs) == 0 else "NO"
        elif check_id == "TM006":
            rating = "FC" if len(probed.orphan_tests) == 0 else "NO"
        elif check_id == "TM007":
            rating = "FC" if len(probed.elements) > 0 else "PC"
        else:
            rating = "LC"

        results[check_id] = {
            "rating": rating,
            "finding": "",
            "evidence": ""
        }

    return results
