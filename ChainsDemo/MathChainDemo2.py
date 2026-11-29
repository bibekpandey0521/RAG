from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains import LLMMathChain
from langchain_ollama import ChatOllama

# Initialize Ollama LLM
llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)

# Define mathematical prompt
math_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a mathematical expression generator.

        Convert the user's mathematical question into a valid
        NumExpr-compatible mathematical expression.

        STRICT RULES:
        1. Return the expression inside a ```text code block.
        2. Do not calculate the answer.
        3. Use ONLY standard ASCII mathematical operators:
           + for addition
           - for subtraction
           * for multiplication
           / for division
           ** for exponentiation
        4. NEVER use Unicode operators such as × or ÷.
        5. Do not include explanations or additional text.
        """
    ),

    # Examples
    ("user", "What is 2 plus 2?"),
    ("assistant", "```text\n2 + 2\n```"),

    ("user", "What is 10 divided by 2?"),
    ("assistant", "```text\n10 / 2\n```"),

    ("user", "What is 25 times 4?"),
    ("assistant", "```text\n25 * 4\n```"),

    ("user", "What is 5 squared?"),
    ("assistant", "```text\n5 ** 2\n```"),

    # Actual question
    ("user", "{question}")
])

# Create LLMMathChain
math_chain = LLMMathChain.from_llm(
    llm=llm,
    prompt=math_prompt,
    verbose=True
)

# Ask a mathematical question
math_question = "What is 25 times 4?"

# Execute the chain
math_result = math_chain.invoke({
    "question": math_question
})

# Display result
print("\nQuestion:", math_question)
print("Answer:", math_result["answer"])