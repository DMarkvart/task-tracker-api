from fastapi import FastAPI, HTTPException, status

def validate_tasks(payload:dict)->dict:

    title = payload.get('title')
    priority = payload.get('priority')

    if not isinstance(title,str)  or not title.strip():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="title must not be empty")

    if not isinstance(priority,int):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="priority must be an integer")

    if not 1<=priority<=5:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="priority must be between 1 and 5")

    return {"title":title.strip(),"priority":priority}