# Product Review Analyzer

An AI-powered product review analyzer built with LangChain and OpenAI's GPT models. This tool automatically analyzes product reviews to extract sentiment, key features mentioned, and provides concise summaries.

## Features

- 🎯 **Sentiment Analysis**: Automatically detects if reviews are positive, negative, or neutral
- 📝 **Feature Extraction**: Identifies key product features mentioned in reviews
- 📊 **Summary Generation**: Creates concise one-sentence summaries of reviews
- ⚡ **LangChain Integration**: Uses LangChain's powerful chain composition for efficient processing
- 🔄 **Batch Processing**: Analyze multiple reviews in sequence

## Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

## Installation

1. **Clone the repository** (or navigate to the project directory):
   ```bash
   cd product-review-analyzer
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**:
   - macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**:
   - Open the `.env` file in the project root
   - Replace `<your_api_key_here>` with your actual OpenAI API key:
     ```
     OPENAI_API_KEY=sk-proj-...your-actual-key...
     ```

## Usage

Run the analyzer:
```bash
python review-analyzer.py
```

The script will analyze the sample reviews included in the code and output:
- The formatted prompt
- Sentiment classification
- Key features mentioned
- A summary of each review

### Example Output

```
Format promting step
Analyze the following product review:
"I love this smartphone! The camera quality is exceptional and the battery lasts all day. The only downside is that it heats up a bit during gaming."

Provide your analysis in the following format:
- Sentiment: (positive, negative, or neutral)
- Key Features Mentioned: (list the product features mentioned)
- Summary: (one-sentence summary)

- Sentiment: positive
- Key Features Mentioned: camera quality, battery life, heating during gaming
- Summary: Great smartphone with excellent camera and battery, but heats up during gaming.
```

## Project Structure

```
product-review-analyzer/
├── .env                    # Environment variables (API keys)
├── .gitignore             # Git ignore rules
├── requirements.txt       # Python dependencies
├── review-analyzer.py     # Main application script
├── test_setup.py          # Setup test script
├── LICENSE                # License file
└── README.md             # This file
```

## How It Works

1. **Environment Setup**: Loads OpenAI API key from `.env` file
2. **LLM Initialization**: Creates a ChatOpenAI instance with GPT-3.5-turbo
3. **Prompt Template**: Defines a structured prompt for review analysis
4. **Chain Creation**: Builds a LangChain processing chain:
   - `RunnableLambda`: Formats the prompt with review text
   - `llm`: Processes the prompt through OpenAI's model
   - `StrOutputParser`: Extracts the string output
5. **Batch Processing**: Iterates through reviews and generates analysis

## Customization

### Change the AI Model

Edit the `model_id` variable in `review-analyzer.py`:
```python
model_id = 'gpt-4'  # or 'gpt-4-turbo', 'gpt-3.5-turbo', etc.
```

### Adjust Model Parameters

Modify temperature and max_tokens:
```python
llm: ChatOpenAI = ChatOpenAI(
    model=model_id,
    temperature=0.2,  # Lower = more focused, Higher = more creative
    max_tokens=512    # Maximum response length
)
```

### Add Your Own Reviews

Add reviews to the `reviews` list:
```python
reviews = [
    "Your review text here...",
    "Another review...",
]
```

### Customize the Analysis Format

Edit the `prompt_template` to change what information is extracted:
```python
prompt_template = """
Analyze the following product review:
"{review}"

Your custom analysis format here...
"""
```

## Dependencies

- **langchain**: Framework for building LLM applications
- **langchain-openai**: OpenAI integration for LangChain
- **langchain-core**: Core LangChain components
- **openai**: Official OpenAI Python client
- **python-dotenv**: Environment variable management

## Troubleshooting

### "The api_key client option must be set" Error

Make sure you've:
1. Created the `.env` file
2. Added your OpenAI API key to the `.env` file
3. The key format is correct: `OPENAI_API_KEY=sk-...`

### Import Errors

Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Virtual Environment Issues

Make sure your virtual environment is activated before running the script.

## License

This project is licensed under the terms specified in the LICENSE file.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## Future Enhancements

- [ ] Add support for multiple AI models (Anthropic, Google, etc.)
- [ ] Export analysis results to CSV/JSON
- [ ] Web interface for easy review input
- [ ] Batch processing from file input
- [ ] Advanced analytics and visualization
- [ ] Multi-language support

## Author

Created with ❤️ using LangChain and OpenAI

