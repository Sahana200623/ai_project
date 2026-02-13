# LangChain Research Assistant

An intelligent research assistant that uses multiple tools to gather information and generate comprehensive research papers on any topic.

## Features

- **Multi-Tool Research**: Leverages Wikipedia and DuckDuckGo search to gather comprehensive information
- **Structured Output**: Returns research in a well-defined format using Pydantic models
- **Auto-Save**: Automatically saves research outputs to text files with timestamps
- **Streaming Responses**: Real-time streaming of agent thoughts and actions
- **Groq LLM Integration**: Uses Llama 3.1 8B model via Groq for fast inference

## Project Structure

```
.
├── main.py              # Main application code
├── .env                 # Environment variables (API keys)
├── .gitignore          # Git ignore file
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## Prerequisites

- Python 3.8 or higher
- Groq API key (get one from [Groq Console](https://console.groq.com))

## Installation

1. Clone or download this repository

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:
```bash
touch .env
```

5. Add your Groq API key to the `.env` file:
```
GROQ_API_KEY=your_groq_api_key_here
```

## Usage

Run the research assistant:

```bash
python main.py
```

When prompted, enter your research topic. For example:
- "Research transformers in machine learning"
- "Tell me about quantum computing"
- "Explain blockchain technology"

The assistant will:
1. Search Wikipedia and the web for relevant information
2. Generate a comprehensive research paper (minimum 400 words)
3. Save the output to `research_output.txt` with a timestamp
4. Display the structured response with topic, summary, sources, and tools used

## Output Format

The research assistant returns structured data:

```python
{
    "topic": "Your research topic",
    "summary": "Comprehensive 400+ word summary including overview, architecture, advantages, disadvantages, and real-world use cases",
    "sources": ["List of sources used"],
    "tools_used": ["List of tools utilized"]
}
```

## Research Output Sections

Each research paper includes:

1. **Overview**: General introduction to the topic
2. **Architecture**: Technical structure or framework (if applicable)
3. **Advantages**: Key benefits and strengths
4. **Disadvantages**: Limitations and challenges
5. **Real-world Use Cases**: Practical applications and examples

## Available Tools

1. **Wikipedia Search**: Searches Wikipedia for authoritative information
2. **DuckDuckGo Search**: Searches the web for current news and articles
3. **Save to Text**: Automatically saves research outputs to a file

## Configuration

You can modify the following parameters in `main.py`:

- **Model**: Change `model="llama-3.1-8b-instant"` to use different Groq models
- **Temperature**: Adjust creativity (0.0 = deterministic, 1.0 = creative)
- **Max Tokens**: Increase for longer responses
- **Output Filename**: Change the default filename in the `save_to_txt` function

## Output Files

Research outputs are saved to `research_output.txt` in the project directory. Each entry includes:
- Timestamp
- Complete research summary
- Automatically appends to the file (doesn't overwrite)

## Troubleshooting

**API Key Issues**
- Ensure your `.env` file contains `GROQ_API_KEY=your_key_here`
- Verify the API key is valid at [Groq Console](https://console.groq.com)

**Import Errors**
- Run `pip install -r requirements.txt` to ensure all dependencies are installed
- Check that you're using Python 3.8 or higher

**Short Responses**
- The system prompt enforces a minimum of 400 words
- If responses are still short, try rephrasing your query to be more specific

## Dependencies

- `langchain`: Framework for LLM applications
- `langchain-groq`: Groq integration for LangChain
- `langchain-community`: Community tools and integrations
- `python-dotenv`: Environment variable management
- `pydantic`: Data validation and structured outputs
- `duckduckgo-search`: Web search functionality
- `wikipedia`: Wikipedia API wrapper

## License

This project is open source and available for educational and commercial use.

## Contributing

Feel free to fork, modify, and submit pull requests. Suggestions for improvements are welcome!

## Future Enhancements

- [ ] Add more search tools (Arxiv, PubMed, etc.)
- [ ] Export to PDF/Word formats
- [ ] Add citation management
- [ ] Implement conversation memory
- [ ] Add web scraping for specific URLs
- [ ] Create a web interface

## Support

For issues or questions, please create an issue in the repository.
