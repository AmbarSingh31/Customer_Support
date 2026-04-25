from langgraph.graph import StateGraph, END
from typing import TypedDict, List
from src.agents.ticket_analyzer import TicketAnalyzer
from src.agents.incident_summarizer import IncidentSummarizer
from src.agents.knowledge_retriever import KnowledgeRetriever
from src.agents.response_drafter import ResponseDrafter

class SupportWorkflowState(TypedDict):
    ticket: dict
    analysis: dict
    summary: str
    knowledge: List[dict]
    response: str

class SupportWorkflow:
    def __init__(self):
        self.analyzer = TicketAnalyzer()
        self.summarizer = IncidentSummarizer()
        self.retriever = KnowledgeRetriever()
        self.drafter = ResponseDrafter()
        self.graph = self._build_graph()

    def _build_graph(self):
        workflow = StateGraph(SupportWorkflowState)

        # Add nodes
        workflow.add_node("analyze_ticket", self._analyze_ticket)
        workflow.add_node("summarize_incident", self._summarize_incident)
        workflow.add_node("retrieve_knowledge", self._retrieve_knowledge)
        workflow.add_node("draft_response", self._draft_response)

        # Define edges
        workflow.set_entry_point("analyze_ticket")
        workflow.add_edge("analyze_ticket", "summarize_incident")
        workflow.add_edge("summarize_incident", "retrieve_knowledge")
        workflow.add_edge("retrieve_knowledge", "draft_response")
        workflow.add_edge("draft_response", END)

        return workflow.compile()

    def _analyze_ticket(self, state: SupportWorkflowState):
        analysis = self.analyzer.analyze_ticket(state["ticket"])
        return {"analysis": analysis}

    def _summarize_incident(self, state: SupportWorkflowState):
        summary = self.summarizer.summarize_incident(state["ticket"], state["analysis"])
        return {"summary": summary}

    def _retrieve_knowledge(self, state: SupportWorkflowState):
        query = f"{state['ticket']['subject']} {state['ticket']['description']}"
        knowledge = self.retriever.retrieve_knowledge(query)
        return {"knowledge": knowledge}

    def _draft_response(self, state: SupportWorkflowState):
        response = self.drafter.draft_response(
            state["ticket"],
            state["analysis"],
            state["summary"],
            state["knowledge"]
        )
        return {"response": response}

    def process_ticket(self, ticket: dict):
        initial_state = {
            "ticket": ticket,
            "analysis": {},
            "summary": "",
            "knowledge": [],
            "response": ""
        }
        result = self.graph.invoke(initial_state)
        return result