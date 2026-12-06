from fastapi import FastAPI
from fastapi.responses import FileResponse, PlainTextResponse
import uvicorn

app = FastAPI(title="InvoiceFlow Pro SaaS")

@app.get("/")
async def serve_saas():
    return FileResponse("index.html")

@app.get("/fampay_qr.png")
async def serve_qr():
    return FileResponse("fampay_qr.png")

@app.get("/googleada302b1865db183.html", response_class=PlainTextResponse)
async def google_verify():
    return "google-site-verification: googleada302b1865db183.html"

if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
