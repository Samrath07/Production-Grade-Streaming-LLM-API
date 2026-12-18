from fastapi import FastAPI


app = FastAPI(
    title="Production grade Streaming LLM API"
)

@app.get('/')
async def home():
    return "Server is running at port: 8080"