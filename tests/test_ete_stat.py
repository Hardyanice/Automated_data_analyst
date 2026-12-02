from graph.graph import app


def test_end_to_end_statistics_analysis():
    result = app.invoke(
        {
            "user_query": (
                "Is there a relationship between "
                "Sales_Amount and Cost_of_Goods?"
            ),
            "dataset_path": "data/sample/sales.csv",
        }
    )

    # =========================================================
    # 1. Planner made a decision
    # =========================================================
    assert result.get("analysis_plan")
    assert isinstance(result["analysis_plan"], list)

    # =========================================================
    # 2. Router made a decision
    # =========================================================
    assert result.get("selected_agents")
    assert isinstance(result["selected_agents"], list)

    # The router should only return agents that the graph
    # actually supports.
    assert set(result["selected_agents"]).issubset(
        {"pandas", "statistics"}
    )

    # =========================================================
    # 3. Analysis actually happened
    # =========================================================
    assert result.get("analysis_results")
    assert isinstance(result["analysis_results"], dict)

    # At least one analysis agent should have produced results.
    assert any(
        result["analysis_results"].get(agent)
        for agent in result["selected_agents"]
    )

    # =========================================================
    # 4. Insights were produced
    # =========================================================
    assert result.get("insights")
    assert isinstance(result["insights"], list)

    for insight in result["insights"]:
        assert insight.get("claim")
        assert insight.get("supporting_evidence")
        assert insight.get("analysis_source")
        assert insight.get("confidence")

    # =========================================================
    # 5. Evidence was produced
    # =========================================================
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

    # =========================================================
    # 6. Actual charts were generated
    # =========================================================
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

    # =========================================================
    # 7. Critic evaluated the generated insights/evidence
    # =========================================================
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

    # =========================================================
    # 8. Final report was generated
    # =========================================================
    assert result.get("final_report")
    assert isinstance(result["final_report"], str)

    # =========================================================
    # 9. Display the agent's actual decisions
    #
    # No assertions below dictate what Cohere should choose.
    # This is intentionally observational.
    # =========================================================

    print("\n")
    print("=" * 70)
    print("EVIDENCE-DRIVEN MULTI-AGENT ANALYSIS")
    print("=" * 70)

    print("\nUSER QUESTION")
    print("-" * 70)
    print(
        "Is there a relationship between "
        "Sales_Amount and Cost_of_Goods?"
    )

    print("\nPLANNER DECISION")
    print("-" * 70)
    for step in result["analysis_plan"]:
        print(
            f"Step {step.get('step')}: "
            f"{step.get('description')} "
            f"[agent={step.get('agent')}]"
        )

    print("\nROUTER DECISION")
    print("-" * 70)
    print(result["selected_agents"])

    print("\nANALYSIS RESULTS")
    print("-" * 70)

    for agent_name, agent_results in result[
        "analysis_results"
    ].items():
        print(f"\nAgent: {agent_name}")

        for item in agent_results:
            print(item)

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

    print("\nFINAL REPORT")
    print("-" * 70)
    print(result["final_report"])

    print("\n" + "=" * 70)
    print("END-TO-END TEST PASSED")
    print("=" * 70)