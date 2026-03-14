from fastapi import FastAPI, HTTPException

def validate_status(status:str)->str:
    if status not in ("todo","done"):
        raise HTTPException(status_code=400, detail="invalid status code. Status must done or todo")
    return status
