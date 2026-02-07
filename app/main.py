from fastapi import FastAPI
from app.sources.github import check_github_user
from app.utils.validators import is_valid_username

app = FastAPI(title="OSINT Aggregator")

@app.get("/")
def root():
    return {"status": "OSINT Aggregator running"}

@app.get("/github/{username}")
def github_lookup(username: str):
    if not is_valid_username(username):
        raise HTTPException(status_code=400, detail="Invalid username format")
    return check_github_user(username)