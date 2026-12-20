from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import (
    Instrumentator)

app = FastAPI ()
# Sample numbers for practice, not live rates
RATES = {"USD": 1500.0, "GBP": 2000.0, "EUR": 1700.0}

@app.get("/")
def home():
    return {"service": "rates-api", "status":"ok"}

@app.get("/convert")
def convert(ngn: float, to: str = "USD"):
    rate = RATES.get(to.upper())
    if rate is None:
        raise HTTPException(404, "uknown currency")
    return {"ngn": ngn, to.upper(): round(ngn / rate, 2)}

@app.get('/fail')
def fail ():
    # Always Fails: used for the alrert drill
    raise HTTPException(staus_code=500)

Instrumentator().instrument(app).expose(app)