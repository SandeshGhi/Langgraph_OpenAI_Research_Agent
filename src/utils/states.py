from typing_extensions import TypedDict, NotRequired, Annotated
from typing import Optional, List
from src.utils.objects import Analyst
from langgraph.graph import MessagesState
import operator

# State
class GenerateAnalystsState(TypedDict):
    topic: str # Research Topic
    max_analysts: int # Number of Analysts
    human_analyst_feedback: NotRequired[Optional[str]] # Human Feedback for what is generated
    analysts: NotRequired[List[Analyst]] # List of all our Analysts

class InterviewState(MessagesState):
    max_num_turns: int # Number turns of conversation
    context: Annotated[List, operator.add] # Source of docs
    analyst: Analyst # Bascically my Analysts 
    interview: str # Interview transcript
    sections: list # Final Key; we going to duplicate in outer state for Send() API

class ResearchGraphState(TypedDict):
    topic: str # Research topic
    max_analysts: int # Number of analysts
    human_analyst_feedback: NotRequired[Optional[str]] # Human feedback
    analysts: List[Analyst] # Analyst asking questions
    sections: Annotated[list, operator.add] # Send() API key
    introduction: str # Introduction for the final report
    content: str # Content for the final report
    conclusion: str # Conclusion for the final report
    final_report: str # Final report