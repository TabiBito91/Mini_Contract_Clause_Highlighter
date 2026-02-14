import streamlit as st

from engine import CLAUSE_TERMS, lines_matching_term, bucket_matches, highlight_clauses

st.title("Mini Contract Clause Highlighter")

left_column, right_column = st.columns(2)

# The left column will be for the contract text and the right column will be to highlight the clauses in the contract text
user_contract_text = left_column.text_area("Enter Contract Text")
analyze_contract_button = left_column.button("Analyze Contract")


if analyze_contract_button and user_contract_text.strip():
    with st.spinner("Analyzing contract..."):
        progress_bar = st.progress(0)
        processed_buckets = bucket_matches(user_contract_text, CLAUSE_TERMS)
        progress_bar.progress(0.5)
        highlight_lines = processed_buckets.values()
        highlight_line_numbers = [line_number for line in highlight_lines for line_number, _ in line]
        highlighted_contract_text = highlight_clauses(user_contract_text, highlight_line_numbers)
        progress_bar.progress(1.0)
        right_column.markdown("##### Highlighted Clauses")
        right_column.markdown(highlighted_contract_text, unsafe_allow_html=True)
elif analyze_contract_button and not user_contract_text.strip():
    right_column.warning("Please enter contract text to analyze.")
else:
    right_column.info("Enter contract text and click 'Analyze Contract' to see highlighted clauses.")


    
    
