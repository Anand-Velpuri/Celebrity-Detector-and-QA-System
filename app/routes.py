from flask import Blueprint, render_template, request
from app.utils.image_handler import process_image
from app.utils.celebrity_detector import CelebrityDetector
from app.utils.qa_engine import QAEngine
import base64

main = Blueprint('main', __name__)

celebrity_detector = CelebrityDetector()
qa_engine = QAEngine()

@main.route("/", methods=["GET", "POST"])
def index():
    celebrity_info = ""
    result_img_data = ""
    user_question = ""
    answer = ""

    if request.method == "POST":
        if "image" in request.files:
            image_file = request.files["image"]

            if image_file:
                img_bytes, face_box = process_image(image_file)

                if face_box is not None:
                    result_img_data = base64.b64encode(img_bytes).decode("utf-8")
                    
                    pydantic_info = celebrity_detector.identify(img_bytes)
                    
                    if pydantic_info.is_known:
                        achievements_str = "\n".join([f"  • {a}" for a in pydantic_info.top_achievements])
                        
                        celebrity_info = (
                            f"- **Full Name**: {pydantic_info.full_name}\n"
                            f"- **Profession**: {pydantic_info.profession}\n"
                            f"- **Nationality**: {pydantic_info.nationality}\n"
                            f"- **Famous For**: {pydantic_info.famous_for}\n"
                            f"- **Top Achievements**:\n{achievements_str}"
                        )
                    else:
                        celebrity_info = "Unknown"
                else:
                    celebrity_info = "No face detected in the image."
                    
        elif "question" in request.form:
            user_question = request.form["question"]
            celebrity_name = request.form.get("celebrity_name", "Unknown")
            celebrity_info = request.form.get("celebrity_info", "No celebrity information available.")
            result_img_data = request.form.get("result_img_data", "")

            answer = qa_engine.ask_about_celebrity(celebrity_name, user_question)
        
    return render_template(
        "index.html", 
        celebrity_info=celebrity_info, 
        result_img_data=result_img_data, 
        user_question=user_question, 
        answer=answer
    )