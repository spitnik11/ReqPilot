import streamlit as st
import pandas as pd

from loader import load_document
from engine import analyze_text
from exporter import to_markdown


st.set_page_config(
    page_title="ReqPilot",
    page_icon="🛫",
    layout="wide",
)

st.title("ReqPilot")
st.caption("An AI requirements and workflow analyzer for turning messy requests into structured system proposals.")

left, right = st.columns([1, 2])

with left:
    st.header("Input")
    uploaded_file = st.file_uploader("Upload a PDF, DOCX, or TXT file", type=["pdf", "docx", "txt"])

    business_goal = st.text_area(
        "Business goal or context notes",
        placeholder="Example: Improve intake workflow for IT support requests.",
    )

    use_sample = st.checkbox("Use sample document instead")

    analyze_button = st.button("Analyze document", type="primary")

sample_text = """
The campus IT team receives support requests through email, phone calls, and walk-ins.
Staff members manually copy request details into a spreadsheet, which causes delays and missing information.
Managers need to track request status, identify bottlenecks, and export weekly summaries.
The system should allow users to submit requests, categorize issues, assign owners, and view status updates.
The tool must protect student and staff privacy.
Open question: Who approves priority changes?
"""

if analyze_button:
    try:
        if use_sample:
            document_text = sample_text
        elif uploaded_file:
            document_text = load_document(uploaded_file)
        else:
            st.warning("Upload a document or use the sample document.")
            st.stop()

        if business_goal:
            document_text = f"Business goal: {business_goal}\n\n{document_text}"

        result = analyze_text(document_text)
        markdown_output = to_markdown(result)

        with right:
            st.header("Analysis")

            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "Requirements",
                "Risks",
                "Questions",
                "Workflow",
                "Export",
            ])

            with tab1:
                st.subheader("Stakeholders")
                st.write(result.stakeholders or ["Not identified"])

                st.subheader("Pain Points")
                st.write(result.pain_points or ["Not identified"])

                st.subheader("Functional Requirements")
                st.dataframe(pd.DataFrame([r.model_dump() for r in result.functional_requirements]), use_container_width=True)

                st.subheader("Nonfunctional Requirements")
                st.dataframe(pd.DataFrame([r.model_dump() for r in result.nonfunctional_requirements]), use_container_width=True)

            with tab2:
                st.subheader("Risk Flags")
                st.dataframe(pd.DataFrame([r.model_dump() for r in result.risks]), use_container_width=True)

            with tab3:
                st.subheader("Open Questions")
                for question in result.open_questions:
                    st.markdown(f"- {question}")

                st.subheader("Draft Acceptance Criteria")
                for item in result.acceptance_criteria:
                    st.markdown(f"- {item}")

            with tab4:
                st.subheader("Mermaid Workflow")
                st.code(result.workflow_mermaid, language="mermaid")
                st.info("Copy this Mermaid code into GitHub Markdown, Mermaid Live Editor, or your README.")

            with tab5:
                st.subheader("Markdown Export")
                st.download_button(
                    label="Download Markdown Summary",
                    data=markdown_output,
                    file_name="reqpilot_analysis.md",
                    mime="text/markdown",
                )
                st.code(markdown_output, language="markdown")

    except Exception as error:
        st.error(f"Something went wrong: {error}")
else:
    with right:
        st.header("Demo Output")
        st.write("Upload a document or use the sample document, then click **Analyze document**.")
