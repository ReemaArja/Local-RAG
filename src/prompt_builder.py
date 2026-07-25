class PromptBuilder:

    def build(self, question: str, retrieved_chunks):

        context = "\n\n".join(
            [text for _, text, _ in retrieved_chunks]
        )

        prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided context.

If the answer is not found in the context, say:
"I don't know."

Context:
-----------------------
{context}
-----------------------

Question:
{question}

Answer:
"""

        return prompt