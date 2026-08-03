from app.services.llm import llm

response = llm.generate(
    "Introduce yourself in one sentence."
)

print(response)