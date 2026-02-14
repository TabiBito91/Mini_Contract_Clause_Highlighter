import html
from os import linesep

CLAUSE_TERMS = [
    "Indemn",
    "Warranty",
    "Termination",
    "Limitation of Liability",
    "Governing Law",
    "Dispute Resolution",
    "Severability",
    "Waiver",
    "Force Majeure",
    "Assignment",
    "Successors and Assigns",
    "Entire Agreement",
    "Amendment"
]


def lines_matching_term(numbered_lines,term):
    """Returns list of line numbers that contain the term"""
    t = term.lower()
    return [(i,line) for i,line in numbered_lines if t in line.lower()]

def bucket_matches(contract_text, clause_terms):
    """Returns list of full lines that contain any clause term (case-insensitive)."""
    lines = contract_text.splitlines("\n")
    numbered = list(enumerate(lines,start=1))
    buckets = {term: lines_matching_term(numbered,term) for term in clause_terms}

    return buckets


def highlight_clauses(contract_text, highlighted_line_numbers):
    """Returns HTML string with <mark> highlight around highlight lines """
    parts = []
    lines = contract_text.split("\n")
    for line_number, line in enumerate(lines,start=1):
        escaped = html.escape(line)
        if line_number in highlighted_line_numbers:
            parts.append(f"<mark>{escaped}</mark>")
        else:
            parts.append(escaped)
    return "<br>".join(parts)


