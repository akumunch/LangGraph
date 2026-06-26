from typing import TypedDict

#State - the dict passed between all the nodes
class SummaryState(TypedDict):
    input_text: str
    summary: str
    output: str  