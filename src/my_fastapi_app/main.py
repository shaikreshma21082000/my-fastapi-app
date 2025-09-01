from fastapi import FastAPI

# Initialize the FastAPI app
app = FastAPI()

# Define a route
@app.get("/")
def read_root():
    return {"message": "My First FastAPI Message! "}
