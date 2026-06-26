from graph import build_graph

if __name__ == "__main__":
    app = build_graph()
    result = app.invoke({
        "input_text": "LangGraph is a framework for building AI agents. It uses nodes and edges to define the flow. Each node is a function that processes the state.",
        "summary": "",
        "output": ""
    })

    print("\n=== RESULT ===")
    print(result["output"])