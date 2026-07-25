from openai import OpenAI
from config import BASE_URL, API_KEY, CHAT_MODEL


class ChatBot:

    def __init__(self):
        self.client = OpenAI(
            base_url=BASE_URL,
            api_key=API_KEY
        )

    def ask(self, prompt: str):

        try:
            response = self.client.chat.completions.create(
                model=CHAT_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0
            )
        except Exception as e:
            raise RuntimeError(
                f"Could not reach the chat model at {self.client.base_url}: {e}"
            ) from e

        return response.choices[0].message.content