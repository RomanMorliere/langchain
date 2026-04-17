from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import creer_agent

app = FastAPI()

class QueryRequest(BaseModel):
    query: str

agent = creer_agent()

@app.post("/api/agent/query")
async def agent_query(req: QueryRequest):
    # API query
    try:
        response = agent.invoke({"input": req.query})
        return {"response": response["output"]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
