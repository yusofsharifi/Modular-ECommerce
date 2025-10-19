import socketio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

sio = socketio.AsyncServer(async_mode="asgi", cors_allowed_origins="*")
app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
asgi_app = socketio.ASGIApp(sio, other_asgi_app=app)

@sio.event
async def connect(sid, environ):
    print(f"Socket connected: {sid}")

@sio.event
async def disconnect(sid):
    print(f"Socket disconnected: {sid}")

def send_order_status(user_id, status):
    # emit to user's room
    sio.emit("order_status", {"user_id": user_id, "status": status}, room=f"user_{user_id}")

def send_new_message(user_id, message):
    sio.emit("new_message", {"user_id": user_id, "message": message}, room=f"user_{user_id}")

def send_promotional_alert(user_id, alert):
    sio.emit("promo_alert", {"user_id": user_id, "alert": alert}, room=f"user_{user_id}")