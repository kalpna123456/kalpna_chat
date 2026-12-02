from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import uvicorn
import os

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Messages store karne ke liye list
messages_db = []

class MessageItem(BaseModel):
    sender: str
    receiver: str
    message: str
    time: str

@app.get("/", response_class=HTMLResponse)
async def show_html(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/nextPage", response_class=HTMLResponse)
async def show_pagetwo(request: Request):
    return templates.TemplateResponse(request=request, name="nextPage.html")

@app.get("/chatPage", response_class=HTMLResponse)
async def show_pagethree(request: Request):
    return templates.TemplateResponse(request=request, name="chatPage.html")

# Message bhejne ke liye
@app.post("/send")
async def send_message(item: MessageItem):
    messages_db.append({
        "id": len(messages_db) + 1,
        "sender": item.sender.strip().lower(),
        "receiver": item.receiver.strip().lower(),
        "message": item.message,
        "time": item.time
    })
    return {"status": "sent"}

# Dost ke messages check karne ke liye
@app.get("/messages")
async def get_messages(user1: str, user2: str):
    u1 = user1.strip().lower()
    u2 = user2.strip().lower()
    chat_msgs = [
        m for m in messages_db
        if (m["sender"] == u1 and m["receiver"] == u2) or
           (m["sender"] == u2 and m["receiver"] == u1)
    ]
    return {"messages": chat_msgs}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
