from fastapi import FastAPI, Response
from app.routes.item import router as item_router
# from datetime import time

# FastAPI 애플리케이션 객체 생성
app = FastAPI()


# 분리해둔 item_router를 메인 앱에 등록합니다.
# prefix를 "/api" 등으로 설정하면 모든 경로 앞에 자동으로 붙습니다.
app.include_router(item_router)

@app.get("/")
async def root():
    return {"message": "FastAPI 프로젝트가 정상적으로 실행 중입니다."}

# @app.get("/items/")
# async def read_items(ads_id: str | None = Cookie(default=None)):
#     return {"ads_id": ads_id}

# @app.get("/set-cookie/")
# def set_cookie(response: Response):
#     response.set_cookie(key="ads_id", value="abc123")
#     return {"message": "ads_id 쿠키가 저장되었습니다!"}
