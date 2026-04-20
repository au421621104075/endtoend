from fastapi import FastAPI

app=FastAPI(title="April 30 API")

@app.get("/")
def root():
    return {"message":"April 30 Fastapi is running"}

