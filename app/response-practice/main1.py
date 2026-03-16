from fastapi import FastAPI, Response, HTTPException, Form
from passlib.context import CryptContext

app = FastAPI()

# 비밀번호 해싱 도구
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 가짜 사용자 저장소
fake_users_db = {}

@app.post("/signup")
def signup(
    username: str = Form(...),
    password: str = Form(...),
    response: Response = None
):

    if username in fake_users_db:
        raise HTTPException(status_code=400, detail="이미 존재하는 사용자입니다.")

    hashed_password = pwd_context.hash(password)

    fake_users_db[username] = {
        "username": username,
        "hashed_password": hashed_password
    }

    session_token = f"token-{username}"

    # 5. 쿠키 저장
    response.set_cookie(
        key="sessionid",
        value=session_token,
        httponly=True,
        max_age=3600
    )

    return {"message": f"{username}님, 회원가입이 완료되었습니다."}
    
