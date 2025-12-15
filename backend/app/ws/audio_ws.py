from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import logging

router = APIRouter()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("audio_ws")

@router.websocket("/ws/audio")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    logger.info("WebSocket connection accepted")
    try:
        while True:
            # Receive text or binary
            data = await websocket.receive_text()
            logger.info(f"Received message: {data}")
            
            # Echo or acknowledge
            await websocket.send_text(f"Server received: {data}")
    except WebSocketDisconnect:
        logger.info("WebSocket disconnected")
    except Exception as e:
        logger.error(f"Error in WebSocket: {e}")
