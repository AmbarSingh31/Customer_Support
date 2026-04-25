from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
import json
import os
from dotenv import load_dotenv
from src.utils.config_loader import ConfigLoader

load_dotenv()

class ResponseDrafter:
    def __init__(self):
        model = ConfigLoader.get_groq_model()
        temp = ConfigLoader.get_temperature()
        self.llm = ChatGroq(model=model, temperature=temp)
        with open("src/data/sops.json", "r") as f:
            self.sops = json.load(f)["response_drafting"]

    def draft_response(self, ticket, analysis, summary, knowledge):
        prompt = PromptTemplate(
            input_variables=["ticket", "analysis", "summary", "knowledge", "sops"],
            template="""
            Draft a professional response to the support ticket based on the analysis, summary, and retrieved knowledge.

            Ticket: {ticket}
            Analysis: {analysis}
            Summary: {summary}
            Knowledge: {knowledge}

            SOPs for Response Drafting:
            {sops}

            Ensure the response:
            - Acknowledges the issue empathetically
            - Provides clear solution or update
            - Offers next steps
            - Maintains professional tone
            - Aligns with enterprise SOPs (aim for 95% alignment)

            Draft the response:
            """
        )

        chain = prompt | self.llm
        response = chain.invoke({
            "ticket": json.dumps(ticket),
            "analysis": json.dumps(analysis),
            "summary": summary,
            "knowledge": json.dumps(knowledge),
            "sops": json.dumps(self.sops, indent=2)
        })
        return response.content.strip()