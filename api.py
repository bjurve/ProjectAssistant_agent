from fastapi import FastAPI
from schemas import chatRequest,chatResponse
from agent import agent

from fastapi.middleware.cors import CORSMiddleware



app = FastAPI()

origins = [
    "http://localhost:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)


@app.post("/chat",response_model=chatResponse)
async def chat(request: chatRequest):
    result = await agent.run(request.message)

    return chatResponse(response=result.output)






