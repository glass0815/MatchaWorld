from fastapi import FastAPI

# 'app'이라는 이름으로 FastAPI 객체가 생성되었는지 찍어보기이~~
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "AI 서버가 동작 중입니다."}