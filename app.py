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

import html
import streamlit as st

st.title("Mini Contract Clause Highlighter")

left_column, right_column = st.columns(2)

# The left column will be for the contract text and the right column will be to highlight the clauses in the contract text

user_contract_text = left_column.text_area("Enter Contract Text")
analyze_contract_button = left_column.button("Analyze Contract")

def highlight_clauses(contract_text, highlighted_clauses):
    """Returns HTML string with <mark> highlight around matched lines."""
    highlighted_lines = highlighted_clauses.split("\n") if highlighted_clauses else []
    parts = []
    for clause in contract_text.split("\n"):
        escaped = html.escape(clause)
        if clause in highlighted_lines:
            parts.append(f"<mark>{escaped}</mark>")
        else:
            parts.append(escaped)
    return "<br>".join(parts)

def match_clauses(contract_text, clause_terms):
    """Returns list of full lines that contain any clause term (case-insensitive)."""
    clauses = contract_text.split("\n")
    terms_lower = [t.lower() for t in clause_terms]
    highlighted_clauses = []
    for clause in clauses:
        clause_lower = clause.lower()
        if any(term in clause_lower for term in terms_lower):
            highlighted_clauses.append(clause)
    return "\n".join(highlighted_clauses)

if analyze_contract_button and user_contract_text.strip():
    with st.spinner("Analyzing contract..."):
        matched_clauses = match_clauses(user_contract_text, clause_terms=CLAUSE_TERMS)
        highlighted_contract_text = highlight_clauses(user_contract_text, matched_clauses)
        right_column.markdown("##### Highlighted Clauses")
        right_column.markdown(highlighted_contract_text, unsafe_allow_html=True)
elif analyze_contract_button and not user_contract_text.strip():
    right_column.warning("Please enter contract text to analyze.")
else:
    right_column.info("Enter contract text and click 'Analyze Contract' to see highlighted clauses.")


    
    
