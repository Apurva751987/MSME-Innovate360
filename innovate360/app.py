from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field
from pathlib import Path
from .engine import Assessment, assess
from .framework import ITEMS, DOMAINS, SCENARIOS, SOURCES, VERSION
from .retrieval import match

app=FastAPI(title="MSME Innovate360",version="0.1.1",description="Transparent innovation readiness assessment; not audited or certified.")
BASE=Path(__file__).parent/"static"
@app.exception_handler(RequestValidationError)
async def sanitized_validation(request:Request,exc:RequestValidationError):
    return JSONResponse({"detail":[{"loc":e["loc"],"msg":e["msg"],"type":e["type"]} for e in exc.errors()]},status_code=422)
@app.middleware("http")
async def safeguards(request:Request,call_next):
    if request.method=="POST":
        # Enforce actual size, including streamed bodies, without logging input.
        body=bytearray()
        async for chunk in request.stream():
            body.extend(chunk)
            if len(body)>128_000:return JSONResponse({"detail":"Request too large"},status_code=413)
        # Starlette Request caches a supplied body for downstream middleware/validation.
        request._body=bytes(body)
    response=await call_next(request)
    response.headers["X-Content-Type-Options"]="nosniff"
    response.headers["X-Frame-Options"]="DENY"
    response.headers["Referrer-Policy"]="no-referrer"
    response.headers["Cache-Control"]="no-store"
    return response
@app.get("/health")
def health():return {"status":"ok","framework":VERSION}
@app.get("/api/framework")
def framework():return {"version":VERSION,"domains":DOMAINS,"items":ITEMS,"scenarios":SCENARIOS,"sources":SOURCES}
@app.post("/api/assess")
def calculate(data:Assessment):return assess(data)
class EvidenceQuery(BaseModel):
    model_config=ConfigDict(extra="forbid",str_strip_whitespace=True)
    text:str=Field(min_length=3,max_length=2000)
@app.post("/api/match")
def evidence(data:EvidenceQuery):
    return {"suggestions":match(data.text),"method":"TF-IDF cosine relevance; human review required; not a probability or verification"}
@app.get("/",include_in_schema=False)
def home():return FileResponse(BASE/"index.html")
app.mount("/static",StaticFiles(directory=BASE),name="static")
