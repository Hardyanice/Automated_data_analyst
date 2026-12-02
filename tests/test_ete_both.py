from graph.graph import app


def test_ete_pandas_and_statistics():
    user_query = (
        "Which region has the highest total Sales_Amount, "
        "and is Sales_Amount strongly correlated with Cost_of_Goods?"
    )

    result = app.invoke(
        {
            "user_query": user_query,
            "dataset_path": "data/sample/sales.csv",
        }
    )

    # ---------------------------------------------------------
    # 1. Planner
    # ---------------------------------------------------------
    assert result.get("analysis_plan")
    assert isinstance(result["analysis_plan"], list)

    # ---------------------------------------------------------
    # 2. Router
    # ---------------------------------------------------------
    assert result.get("selected_agents")
    assert isinstance(result["selected_agents"], list)

    assert set(result["selected_agents"]).issubset(
        {"pandas", "statistics"}
    )

    # This question genuinely requires both types of analysis.
    assert "pandas" in result["selected_agents"]
    assert "statistics" in result["selected_agents"]

    # ---------------------------------------------------------
    # 3. Both analysis agents produced results
    # ---------------------------------------------------------
    assert result.get("analysis_results")
    assert isinstance(result["analysis_results"], dict)

    assert result["analysis_results"].get("pandas")
    assert result["analysis_results"].get("statistics")

    # ---------------------------------------------------------
    # 4. Insights
    # ---------------------------------------------------------
    assert result.get("insights")
    assert isinstance(result["insights"], list)

    for insight in result["insights"]:
        assert insight.get("claim")
        assert insight.get("supporting_evidence")
        assert insight.get("analysis_source")
        assert insight.get("confidence")

    # ---------------------------------------------------------
    # 5. Evidence
    # ---------------------------------------------------------
    assert result.get("evidence")
    assert isinstance(result["evidence"], list)

    for evidence in result["evidence"]:
        assert "insight_index" in evidence
        assert "chart_id" in evidence
        assert evidence.get("evidence_type")
        assert evidence.get("chart_type")
        assert evidence.get("x_column")
        assert evidence.get("y_column")
        assert evidence.get("aggregation")

    # ---------------------------------------------------------
    # 6. Charts
    # ---------------------------------------------------------
    assert result.get("charts")
    assert isinstance(result["charts"], list)

    for chart_entry in result["charts"]:
        assert chart_entry.get("chart_id")
        assert "insight_index" in chart_entry
        assert chart_entry.get("chart")

        chart = chart_entry["chart"]

        assert chart.get("chart_type")
        assert chart.get("x_column")
        assert chart.get("y_column")
        assert chart.get("aggregation")

        assert isinstance(chart.get("data"), list)
        assert len(chart["data"]) > 0

    # ---------------------------------------------------------
    # 7. Critic
    # ---------------------------------------------------------
    assert result.get("critic_results")
    assert isinstance(result["critic_results"], list)

    for critic in result["critic_results"]:
        assert "insight_index" in critic
        assert critic.get("status")

        assert critic["status"] in {
            "supported",
            "questionable",
            "unsupported",
        }

    # ---------------------------------------------------------
    # 8. Final report
    # ---------------------------------------------------------
    assert result.get("final_report")
    assert isinstance(result["final_report"], str)

    # =========================================================
    # DISPLAY AGENT DECISIONS
    # =========================================================

    print("\n")
    print("=" * 70)
    print("EVIDENCE-DRIVEN MULTI-AGENT ANALYSIS")
    print("=" * 70)

    print("\nUSER QUESTION")
    print("-" * 70)
    print(user_query)

    # ---------------------------------------------------------
    # Planner
    # ---------------------------------------------------------
    print("\nPLANNER DECISION")
    print("-" * 70)

    for step in result["analysis_plan"]:
        print(
            f"Step {step.get('step')}: "
            f"{step.get('description')} "
            f"[agent={step.get('agent')}]"
        )

    # ---------------------------------------------------------
    # Router
    # ---------------------------------------------------------
    print("\nROUTER DECISION")
    print("-" * 70)
    print(result["selected_agents"])

    # ---------------------------------------------------------
    # Analysis results
    # ---------------------------------------------------------
    print("\nANALYSIS RESULTS")
    print("-" * 70)

    for agent_name, agent_results in result["analysis_results"].items():
        print(f"\nAgent: {agent_name}")

        for item in agent_results:
            print(item)

    # ---------------------------------------------------------
    # Insights
    # ---------------------------------------------------------
    print("\nINSIGHTS")
    print("-" * 70)

    for index, insight in enumerate(result["insights"]):
        print(f"\nInsight {index}:")
        print(f"Claim: {insight['claim']}")
        print(
            f"Supporting evidence: "
            f"{insight['supporting_evidence']}"
        )
        print(
            f"Analysis source: "
            f"{insight['analysis_source']}"
        )
        print(
            f"Confidence: "
            f"{insight['confidence']}"
        )

    # ---------------------------------------------------------
    # Evidence decisions
    # ---------------------------------------------------------
    print("\nEVIDENCE DECISIONS")
    print("-" * 70)

    for evidence in result["evidence"]:
        print(
            {
                "insight_index": evidence["insight_index"],
                "chart_id": evidence["chart_id"],
                "evidence_type": evidence["evidence_type"],
                "chart_type": evidence["chart_type"],
                "x_column": evidence["x_column"],
                "y_column": evidence["y_column"],
                "aggregation": evidence["aggregation"],
            }
        )

    # ---------------------------------------------------------
    # Generated charts
    # ---------------------------------------------------------
    print("\nGENERATED CHARTS")
    print("-" * 70)

    for chart_entry in result["charts"]:
        chart = chart_entry["chart"]

        print(
            {
                "chart_id": chart_entry["chart_id"],
                "insight_index": chart_entry["insight_index"],
                "chart_type": chart["chart_type"],
                "x_column": chart["x_column"],
                "y_column": chart["y_column"],
                "aggregation": chart["aggregation"],
                "data_points": len(chart["data"]),
            }
        )

    # ---------------------------------------------------------
    # Critic
    # ---------------------------------------------------------
    print("\nCRITIC")
    print("-" * 70)

    for critic in result["critic_results"]:
        print(
            {
                "insight_index": critic["insight_index"],
                "status": critic["status"],
                "reason": critic.get("reason", ""),
            }
        )

    # ---------------------------------------------------------
    # Final report
    # ---------------------------------------------------------
    print("\nFINAL REPORT")
    print("-" * 70)
    print(result["final_report"])

    print("\n" + "=" * 70)
    print("PANDAS + STATISTICS END-TO-END TEST PASSED")
    print("=" * 70)