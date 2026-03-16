from fastapi import FastAPI, Response

app = FastAPI()

@app.get("/api/info")
def get_api_info(response: Response):
    # 1. 버전 정보
    response.headers["X-API-Version"] = "1.0.0"

    # 2. 언어 정보
    response.headers["Content-Language"] = "en-US"

    # 3. 캐시 금지
    response.headers["Cache-Control"] = "no-store"

    # 4. 응답 본문
    return {
        "service": "MyApp",
        "description": "This API provides application information.",
        "status": "operational"
    }
    