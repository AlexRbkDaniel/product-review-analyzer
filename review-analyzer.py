from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env file
load_dotenv()

model_id = 'gpt-3.5-turbo'

llm: ChatOpenAI = ChatOpenAI(
    model=model_id,
    temperature=0.2,
    max_tokens=512
)

prompt_template = """
Analyze the following product review:
"{review}"

Provide your analysis in the following format:
- Sentiment: (positive, negative, or neutral)
- Key Features Mentioned: (list the product features mentioned)
- Summary: (one-sentence summary)
"""

review_analyzer_prompt_template = PromptTemplate.from_template(prompt_template)

def format_prompt(variables):
    print('Format promting step')
    formatted = review_analyzer_prompt_template.format(**variables)
    print(formatted)
    return formatted

review_analysis_chain = (
    RunnableLambda(format_prompt)
    | llm
    | StrOutputParser()
)

reviews = [
    "I love this smartphone! The camera quality is exceptional and the battery lasts all day. The only downside is that it heats up a bit during gaming.",
    "This laptop is terrible. It's slow, crashes frequently, and the keyboard stopped working after just two months. Customer service was unhelpful."
]

for review in reviews:
    response = review_analysis_chain.invoke({"review":review})
    print(response)