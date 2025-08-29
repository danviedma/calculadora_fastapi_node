from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, field_validator

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"backend": "ok"}

class CalcIn(BaseModel):
    op: str   # "add", "sub", "mul", "div"
    a: float
    b: float

    @field_validator("op")
    @classmethod
    def valid_op(cls, v: str) -> str:
        ops = {"add", "sub", "mul", "div"}
        if v not in ops:
            raise ValueError(f"op debe ser una de {ops}")
        return v

@app.post("/calc")
def calc(body: CalcIn):
    if body.op == "add":
        res = body.a + body.b
    elif body.op == "sub":
        res = body.a - body.b
    elif body.op == "mul":
        res = body.a * body.b
    else:  # div
        if body.b == 0:
            return {"error": "División por cero"}
        res = body.a / body.b
    return {"result": res}

