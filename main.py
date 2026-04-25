import json
from src.graph.workflow import SupportWorkflow

def main():
    # Load sample tickets
    with open("src/data/sample_tickets.json", "r") as f:
        tickets = json.load(f)

    # Initialize workflow
    workflow = SupportWorkflow()

    # Process each ticket
    for ticket in tickets:
        print(f"Processing ticket: {ticket['id']}")
        result = workflow.process_ticket(ticket)

        print("Analysis:", json.dumps(result["analysis"], indent=2))
        print("Summary:", result["summary"])
        print("Retrieved Knowledge:", len(result["knowledge"]), "items")
        print("Draft Response:", result["response"])
        print("-" * 50)

if __name__ == "__main__":
    main()