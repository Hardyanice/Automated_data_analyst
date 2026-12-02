PLANNER_SCHEMA = {
    "type": "object",
    "required": [
        "question_type",
        "analysis_goal",
        "steps",
    ],
    "properties": {
        "question_type": {
            "type": "string",
        },
        "analysis_goal": {
            "type": "string",
        },
        "steps": {
            "type": "array",
            "items": {
                "type": "object",
                "required": [
                    "step",
                    "description",
                    "agent",
                ],
                "properties": {
                    "step": {
                        "type": "integer",
                    },
                    "description": {
                        "type": "string",
                    },
                    "agent": {
                        "type": "string",
                        "enum": [
                            "pandas",
                            "statistics",
                        ],
                    },
                },
            },
        },
        "visualization_needed": {
            "type": "boolean",
        },
    },
}


ROUTER_SCHEMA = {
    "type": "object",
    "required": [
        "selected_agents",
    ],
    "properties": {
        "selected_agents": {
            "type": "array",
            "items": {
                "type": "string",
                "enum": [
                    "pandas",
                    "statistics",
                ],
            },
        },
    },
}


PANDAS_ANALYSIS_SCHEMA = {
    "type": "object",
    "required": [
        "operations",
    ],
    "properties": {
        "operations": {
            "type": "array",
            "items": {
                "type": "object",
                "required": [
                    "operation",
                    "group_by",
                    "aggregation_column",
                    "aggregation",
                ],
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": [
                            "group_aggregate",
                        ],
                    },
                    "group_by": {
                        "type": "string",
                    },
                    "aggregation_column": {
                        "type": "string",
                    },
                    "aggregation": {
                        "type": "string",
                        "enum": [
                            "sum",
                            "mean",
                            "median",
                            "min",
                            "max",
                            "count",
                        ],
                    },
                },
            },
        },
    },
}


STATISTICS_ANALYSIS_SCHEMA = {
    "type": "object",
    "required": [
        "operations",
    ],
    "properties": {
        "operations": {
            "type": "array",
            "items": {
                "type": "object",
                "required": [
                    "operation",
                    "column_x",
                    "column_y",
                    "method",
                ],
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": [
                            "correlation",
                        ],
                    },
                    "column_x": {
                        "type": "string",
                    },
                    "column_y": {
                        "type": "string",
                    },
                    "method": {
                        "type": "string",
                        "enum": [
                            "pearson",
                            "spearman",
                        ],
                    },
                },
            },
        },
    },
}


INSIGHT_SYNTHESIS_SCHEMA = {
    "type": "object",
    "required": [
        "insights",
    ],
    "properties": {
        "insights": {
            "type": "array",
            "items": {
                "type": "object",
                "required": [
                    "claim",
                    "supporting_evidence",
                    "analysis_source",
                    "confidence",
                ],
                "properties": {
                    "claim": {
                        "type": "string",
                    },
                    "supporting_evidence": {
                        "type": "string",
                    },
                    "analysis_source": {
                        "type": "string",
                        "enum": [
                            "pandas",
                            "statistics",
                            "pandas_and_statistics",
                        ],
                    },
                    "confidence": {
                        "type": "string",
                        "enum": [
                            "high",
                            "medium",
                            "low",
                        ],
                    },
                },
            },
        },
    },
}


EVIDENCE_SCHEMA = {
    "type": "object",
    "required": [
        "evidence_items",
    ],
    "properties": {
        "evidence_items": {
            "type": "array",
            "items": {
                "type": "object",
                "required": [
                    "insight_index",
                    "evidence_type",
                    "chart_type",
                    "x_column",
                    "y_column",
                    "aggregation",
                ],
                "properties": {
                    "insight_index": {
                        "type": "integer",
                    },
                    "evidence_type": {
                        "type": "string",
                        "enum": [
                            "categorical_comparison",
                            "time_trend",
                            "numeric_relationship",
                            "distribution",
                        ],
                    },
                    "chart_type": {
                        "type": "string",
                        "enum": [
                            "bar",
                            "line",
                            "scatter",
                            "histogram",
                        ],
                    },
                    "x_column": {
                        "type": "string",
                    },
                    "y_column": {
                        "type": "string",
                    },
                    "aggregation": {
                        "type": "string",
                        "enum": [
                            "none",
                            "sum",
                            "mean",
                            "median",
                            "count",
                        ],
                    },
                },
            },
        },
    },
}


CRITIC_SCHEMA = {
    "type": "object",
    "required": ["critic_results"],
    "properties": {
        "critic_results": {
            "type": "array",
            "items": {
                "type": "object",
                "required": [
                    "insight_index",
                    "status",
                    "reason",
                ],
                "properties": {
                    "insight_index": {
                        "type": "integer",
                    },
                    "status": {
                        "type": "string",
                        "enum": [
                            "supported",
                            "questionable",
                            "unsupported",
                        ],
                    },
                    "reason": {
                        "type": "string",
                    },
                },
            },
        },
    },
}


REPORT_SCHEMA = {
    "type": "object",
    "required": ["report"],
    "properties": {
        "report": {
            "type": "string",
        },
    },
}