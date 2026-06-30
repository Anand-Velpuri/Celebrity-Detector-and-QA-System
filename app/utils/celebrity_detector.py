import os
import base64
from typing import List
from openai import OpenAI
from pydantic import BaseModel, Field

class CelebrityInfo(BaseModel):
    is_known: bool = Field(
        description="Set to true if the person is recognized, false if unknown."
    )
    full_name: str = Field(
        ..., description="The full name of the celebrity."
    )
    profession: str = Field(
        ..., description="The main profession of the celebrity."
    )
    nationality: str = Field(
        ..., description="The nationality of the celebrity."
    )
    famous_for: str = Field(
        ..., description="A short description of what they are most famous for."
    )
    top_achievements: List[str] = Field(
        ..., default_factory=list, description="A list of 3 to 5 top achievements."
    )

class CelebrityDetector:
    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("GEMINI_API_KEY"),
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/" 
        )
        self.model = "models/gemini-2.5-flash"

    def identify(self, image_bytes) -> CelebrityInfo:
        encoded_image = base64.b64encode(image_bytes).decode()

        anti_meme_prompt = (
            "You are an elite celebrity recognition expert AI. Your goal is to pinpoint the true, "
            "base identity of the person shown, even if the image is highly unstandardized.\n\n"
            "CRITICAL RULES:\n"
            "1. MEMES & EDITS: The image might be a parody, face-swap, or digital Photoshop edit "
            "(e.g., historical uniforms, fake hair, added mustaches, or black-and-white filters). "
            "Strip away those added visual modifications in your mind and look strictly at the underlying "
            "face structure and eyes to identify the true celebrity.\n"
            "2. FACIAL DISTORTIONS: The celebrity may be expressing extreme emotions (screaming, intense laughing, "
            "funny faces) which distorts resting metrics. Focus on bone structure, ear layout, and eye shape.\n"
            "3. NO PARODIES: If a celebrity is edited to look like a historical figure (like a dictator or politician), "
            "identify the BASE ACTOR/CELEBRITY whose face is being used, NOT the person they are edited to look like."
        )

        try:
            response = self.client.beta.chat.completions.parse(
                model=self.model,
                messages=[
                    {
                        "role": "user", 
                        "content": [
                            {
                                "type": "text",
                                "text": anti_meme_prompt
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{encoded_image}"
                                }
                            }
                        ]
                    }
                ],
                response_format=CelebrityInfo,  
                max_tokens=1024     
            )

            return response.choices[0].message.parsed

        except Exception as e:
            print(f"API Error: {e}")
            return CelebrityInfo(is_known=False)