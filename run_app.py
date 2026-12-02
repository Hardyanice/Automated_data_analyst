from graph.graph import app

result = app.invoke({
    "user_query": "Which region has the highest total sales?",
    "dataset_path": "data/sample/sales.csv",
})

print(result)