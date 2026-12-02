import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from visualization.plotly_utils import render_chart

from graph.graph import app


st.set_page_config(
    page_title="Evidence-Driven AI Data Analyst",
    page_icon="📊",
    layout="wide",
)


def main() -> None:
    st.title("Evidence-Driven AI Data Analyst")
    st.caption(
        "Ask questions about your dataset and receive analysis supported "
        "by deterministic evidence and validation."
    )

    st.header("1. Upload Dataset")

    uploaded_file = st.file_uploader(
        "Upload a CSV, Excel, or Parquet file",
        type=["csv", "xlsx", "xls", "parquet"],
    )

    if uploaded_file is None:
        st.info("Upload a dataset to begin.")
        return

    st.header("2. Ask a Question")

    user_query = st.text_area(
        "What would you like to know about the dataset?",
        placeholder="Example: Which region has the highest total sales?",
        height=100,
    )

    run_analysis = st.button(
        "Run Analysis",
        type="primary",
        disabled=not user_query.strip(),
    )

    if not run_analysis:
        return

    # Save the uploaded file for the backend.
    upload_path = "data/uploads/" + uploaded_file.name

    try:
        with open(upload_path, "wb") as file:
            file.write(uploaded_file.getbuffer())

        state = {
            "user_query": user_query,
            "dataset_path": upload_path,
        }

        with st.spinner("Analyzing dataset..."):
            result = app.invoke(state)

    except Exception as exc:
        st.error(f"Analysis failed: {exc}")
        return

    st.header("3. Analysis Result")

    final_report = result.get("final_report")

    if final_report:
        st.markdown(final_report)
    else:
        st.warning("No final report was generated.")

    charts = result.get("charts", [])

    if charts:
        st.header("4. Evidence")

        for item in charts:
            chart = item["chart"]

            st.subheader(
                f"Evidence for Insight {item['insight_index'] + 1}"
            )

            st.caption(
                f"{chart['chart_type'].title()} chart — "
                f"{chart['x_column']} vs {chart['y_column']}"
            )

            fig = render_chart(chart)
            st.plotly_chart(
                fig,
                use_container_width=True,
            )

    critic_results = result.get("critic_results", [])

    if critic_results:
        st.header("5. Validation")

        for critic in critic_results:
            status = critic["status"]

            if status == "supported":
                st.success(
                    f"Insight {critic['insight_index'] + 1}: Supported"
                )
            elif status == "questionable":
                st.warning(
                    f"Insight {critic['insight_index'] + 1}: Questionable"
                )
            else:
                st.error(
                    f"Insight {critic['insight_index'] + 1}: Unsupported"
                )

            st.write(critic["reason"])


if __name__ == "__main__":
    main()