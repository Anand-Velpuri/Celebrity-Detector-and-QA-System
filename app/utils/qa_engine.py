import os
from openai import OpenAI

class QAEngine:
    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
        )
        self.model = "meta-llama/llama-4-scout-17b-16e-instruct"

    def ask_about_celebrity(self, name: str, question: str) -> str:
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system", 
                        "content": f"You are an AI Assistant that knows a lot about celebrities. Answer questions about {name} concisely and accurately."
                    },
                    {
                        "role": "user", 
                        "content": f"Question: {question}"
                    }
                ],
                temperature=0.5,
                max_tokens=512
            )

            return response.choices[0].message.content

        except Exception as e:
            print(f"API Error: {e}")
            return "Sorry, I couldn't find the answer."