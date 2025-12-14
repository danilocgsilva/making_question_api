from fastapi import FastAPI

app = FastAPI()

@app.get("/sample")
def sample_endpoint():
    return {"message": "Hello from FastAPI, with making_question_ai_decorator_storage as a dependency!"}
