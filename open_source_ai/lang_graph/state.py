from typing import TypedDict, Annotated
import operator

class AgentState(TypedDict):
    user_request: str
    html_code: str
    linter_errors: list[str]
    review_notes: str
    asset_prompts: list[str]
    iteration_count: Annotated[int, operator.add]
