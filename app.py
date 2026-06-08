import os
import httpx
from fastapi import FastAPI, Query, Response
from fastapi.responses import JSONResponse

app = FastAPI()

SMARTPROXY_USER = os.environ.get("SMARTPROXY_USER", "gi9rgtduwji1")
SMARTPROXY_PASS = os.environ.get("SMARTPROXY_PASS", "eeQ469bWwqLhtPPz")
SMARTPROXY = f"http://{SMARTPROXY_USER}:{SMARTPROXY_PASS}@proxy.smartproxycn.com:1000"


@app.get("/fetch")
async def fetch(url: str = Query(...)):
    try:
        async with httpx.AsyncClient(proxy=SMARTPROXY, timeout=30.0) as client:
            resp = await client.get(url)
            return Response(
                content=resp.content,
                status_code=resp.status_code,
                headers={
                    "Content-Type": resp.headers.get("content-type", "application/json")
                },
            )
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=502)


@app.get("/")
async def health():
    return {"status": "ok"}
