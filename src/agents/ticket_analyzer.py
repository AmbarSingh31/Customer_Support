from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
import json
import os
from dotenv import load_dotenv
from src.utils.config_loader import ConfigLoader

load_dotenv()

class TicketAnalyzer:
    def __init__(self):
        model = ConfigLoader.get_groq_model()
        temp = ConfigLoader.get_temperature()
        self.llm = ChatGroq(model=model, temperature=temp)
        with open("src/data/sops.json", "r") as f:
            self.sops = json.load(f)["ticket_analysis"]

    def analyze_ticket(self, ticket):
        prompt = PromptTemplate(
            input_variables=["ticket", "sops"],
            template="""
            Analyze the following support ticket according to the Standard Operating Procedures.
            IMPORTANT: Return ONLY valid JSON, no markdown code blocks.

            Ticket: {ticket}

            SOPs for Ticket Analysis: {sops}

            Return analysis as JSON with these EXACT keys:
            {{
              "confirmed_category": "string",
              "assessed_priority": "High|Medium|Low",
              "affected_systems": ["string"],
              "escalation_required": true|false,
              "analysis_summary": "string"
            }}
            """
        )

        chain = prompt | self.llm
        result = chain.invoke({"ticket": json.dumps(ticket), "sops": json.dumps(self.sops, indent=2)})
        
        # Clean up the response to extract JSON
        content = result.content.strip()
        # Remove markdown code blocks if present
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
            content = content.strip()
        
        return json.loads(content)