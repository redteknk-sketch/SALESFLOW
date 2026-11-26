from fastapi import FastAPI
app=FastAPI(title="SalesFlow")
@app.get("/")
def root(): return {"status":"ok"}