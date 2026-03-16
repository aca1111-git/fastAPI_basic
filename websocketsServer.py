from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.websocket("/ws") # 클라이언트는 ws://localhost:8000/ws 로 연결
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept() # 클라이언트의 WebSocket 연결 요청을 수락
    while True:
    
	    # 클라이언트로부터 텍스트 메시지를 기다림 (await → 비동기 처리)
        data = await websocket.receive_text()
		
		# 받은 메시지를 다시 클라이언트에게 전송 (Echo 방식)
        await websocket.send_text(f"Message text was: {data}")

        
