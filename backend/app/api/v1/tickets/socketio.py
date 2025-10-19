import socketio

sio = socketio.AsyncServer(async_mode="asgi", cors_allowed_origins="*")

@sio.on("join_ticket")
async def join_ticket(sid, data):
    ticket_id = data["ticket_id"]
    sio.enter_room(sid, f"ticket_{ticket_id}")

@sio.on("send_message")
async def handle_message(sid, data):
    ticket_id = data["ticket_id"]
    message = data["message"]
    # Broadcast to room (customer and admin)
    await sio.emit("new_message", {"ticket_id": ticket_id, "message": message}, room=f"ticket_{ticket_id}")

# Integrate with FastAPI app using ASGIApp in main.py