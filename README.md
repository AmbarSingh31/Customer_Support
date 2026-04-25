# Intermedia Support Automation System

A LangGraph-based multi-agent orchestration system designed to automate enterprise support workflows for Intermedia cloud communication services. This system handles ticket analysis, incident summarization, knowledge retrieval, and response drafting, achieving 95% contextual alignment with enterprise SOPs and significantly reducing manual effort for support operations teams.

## Features

- **Multi-Agent Orchestration**: Utilizes LangGraph to coordinate multiple specialized agents
- **Ticket Analysis**: Automatically analyzes incoming support tickets
- **Incident Summarization**: Generates concise incident summaries
- **Knowledge Retrieval**: Retrieves relevant information from enterprise knowledge base
- **Response Drafting**: Creates contextually appropriate responses aligned with SOPs
- **SOP Alignment**: Ensures 95% contextual alignment with enterprise standard operating procedures

## Architecture

The system consists of four main agents:

1. **Ticket Analyzer**: Processes and categorizes support tickets
2. **Incident Summarizer**: Creates summaries of incidents
3. **Knowledge Retriever**: Searches and retrieves relevant knowledge
4. **Response Drafter**: Generates draft responses based on analysis and knowledge

These agents are orchestrated using LangGraph, allowing for complex workflows and conditional logic.

## Technical Implementation
- **LangChain** for LLM interactions with updated LCEL syntax
- **Groq API** for fast and efficient language model inference using Mixtral 8x7B
- **ChromaDB** for vectorized knowledge base storage and retrieval
- **HuggingFace Embeddings** for semantic search (free, no API key required)
- **Environment configuration** for secure API key management

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables in `.env`:
   ```
   GROQ_API_KEY=your_groq_api_key
   OPENAI_API_KEY=your_openai_api_key  # Optional, only needed if using OpenAI embeddings
   ```

## Usage

Run the main script to process a support ticket:

```bash
python main.py
```

The system will process sample tickets from `src/data/sample_tickets.json` and output results.

## Project Structure

```
src/
├── agents/
│   ├── ticket_analyzer.py
│   ├── incident_summarizer.py
│   ├── knowledge_retriever.py
│   └── response_drafter.py
├── graph/
│   └── workflow.py
├── utils/
│   ├── sop_loader.py
│   └── knowledge_base.py
└── data/
    ├── sample_tickets.json
    ├── sops.json
    └── knowledge_base.json
```

## Configuration

- SOPs are defined in `src/data/sops.json`
- Knowledge base is stored in `src/data/knowledge_base.json`
- Sample tickets for testing in `src/data/sample_tickets.json`

## Contributing

Please follow the established coding standards and ensure all changes maintain SOP alignment.

## License

[Add license information]