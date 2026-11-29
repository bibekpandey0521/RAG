
# Required packages:
# pip install langchain-ollama langchain-classic numexpr

import re

from langchain_ollama import ChatOllama
from langchain_classic.chains import LLMMathChain
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda


# 1. Initialize Ollama model
llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)


# 2. Create custom prompt
math_prompt = PromptTemplate(
    input_variables=["question"],
    template="""Convert the following mathematical question
into one valid Python numexpr expression.

Rules:
- Use ** for exponentiation.
- Use * for multiplication.
- Return only the mathematical expression.
- Do not provide explanations.
- Do not provide the numerical answer.
- Do not use Markdown.
- Do not add extra operators.

Examples:
Question: What is 5 squared?
Expression: 5**2

Question: What is 10 multiplied by 20?
Expression: 10*20

Question: {question}
Expression:
"""
)


# 3. Normalize LLM output
def normalize_output(response):

    expression = response.content.strip()

    # Remove Markdown formatting
    expression = expression.replace("```text", "")
    expression = expression.replace("```python", "")
    expression = expression.replace("```", "")

    expression = expression.strip()

    # Remove accidental trailing operators
    expression = expression.rstrip("*+-/% ").strip()

    # Validate mathematical expression characters
    if not re.fullmatch(
        r"[0-9\s+\-*/().%]+",
        expression
    ):
        raise ValueError(
            f"Invalid mathematical expression: {expression}"
        )

    print("\nNormalized Expression:")
    print(expression)

    # Return expected LLMMathChain format
    return f"```text\n{expression}\n```"


# 4. Create LangChain Runnable
adapted_llm = llm | RunnableLambda(normalize_output)


# 5. Initialize LLMMathChain
math_chain = LLMMathChain.from_llm(
    llm=adapted_llm,
    prompt=math_prompt,
    verbose=True
)


# 6. Mathematical question
question = "What is 17 raised to the power of 11?"


# 7. Execute calculation
print("\nQuestion:", question)
print("=" * 50)

try:

    result = math_chain.invoke({
        "question": question
    })

    print("\nFinal Mathematical Result:")
    print("=" * 50)
    print(result["answer"])

except Exception as e:

    print("\nError:")
    print(e)
