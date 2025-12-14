from fastapi import FastAPI
from making_question_ai_decorator_storage.MakeQuestionStorage import MakeQuestionStorage
from make_question_google_gemini_api.MakeQuestionGoogleGeminiAPI import MakeQuestionGoogleGeminiAPI

app = FastAPI()

@app.get("/sample")
def sample_endpoint():
    making_question_implementation = 
    make_question_storage = MakeQuestionStorage()
    return {
        "message": "Hello from FastAPI, with making_question_ai_decorator_storage as a dependency!"
    }
