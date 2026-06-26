from state import SummaryState

def receive_input(state: SummaryState) -> SummaryState:
    print(f"Recevied test: {state['input_text'][:50]}...")
    return state

def summarize(state: SummaryState) -> SummaryState:
    text = state["input_text"]
    sentences = text.split(".")
    summary = ". ".join(sentences[:2]) + "."
    print(f"Summary created")
    return {**state, "summary": summary}

def format_output(state: SummaryState) -> SummaryState:
    summary = state["summary"]
    output = f"Summary: {summary}"
    return {**state, "output":output}