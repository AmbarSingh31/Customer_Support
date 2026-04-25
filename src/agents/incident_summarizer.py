from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
import json
import os
from dotenv import load_dotenv
from src.utils.config_loader import ConfigLoader

load_dotenv()

class IncidentSummarizer:
    def __init__(self):
        model = ConfigLoader.get_groq_model()
        temp = ConfigLoader.get_temperature()
        self.llm = ChatGroq(model=model, temperature=temp)
        with open("src/data/sops.json", "r") as f:
            self.sops = json.load(f)["incident_summarization"]

    def summarize_incident(self, ticket, analysis):
        prompt = PromptTemplate(
            input_variables=["ticket", "analysis", "sops"],
            template="""
            Create a concise incident summary based on the ticket and analysis.

            Ticket: {ticket}
            Analysis: {analysis}

            SOPs for Incident Summarization: {sops}

            Write a clear summary that includes:
            - What happened
            - When it occurred
            - Impact on users/services
            - Current status
            - Next steps

            Keep it under 200 words.
            """
        )

        chain = prompt | self.llm
        summary = chain.invoke({"ticket": json.dumps(ticket), "analysis": json.dumps(analysis), "sops": json.dumps(self.sops, indent=2)})
        return summary.content.strip()