from fastapi import FastAPI


app = FastAPI(
    title="Production grade Streaming LLM API",
    description="LLM streaming API"

)

@app.include_router('auth')
@app.include_router('users')

@app.get('/')
async def home():
    return "Server is running at port: 8080"