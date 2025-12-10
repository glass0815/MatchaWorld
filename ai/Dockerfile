# Python 3.9 버전을 기반으로 환경을 구성
FROM python:3.9-slim

WORKDIR /app


# gcc 컴파일러 등 빌드에 필요한 도구들을 먼저 설치
RUN apt-get update && apt-get install -y build-essential

# gcc 뿐만 아니라 Tesseract OCR 엔진도 함께 설치
RUN apt-get update && apt-get install -y build-essential tesseract-ocr tesseract-ocr-kor

# 필요한 라이브러리 목록을 먼저 복사
# 풀스택분들은 그대로 ai/ml/dl하실분들은 주석에 있는걸로 진행
# 경고 : 주석으로 진행하면 컴터 저세상 갈수있음..maybe?
# COPY requirements.txt .
COPY requirements.light.txt .

# 라이브러리를 설치
# 풀스택분들은 그대로 ai/ml/dl하실분들은 주석에 있는걸로 진행!!!!
# 경고 : 주석으로 진행하면 컴터 저세상 갈수있음..maybe^^ 전 30분 걸림;;
# RUN pip install --no-cache-dir -r requirements.txt 
RUN pip install --no-cache-dir -r requirements.light.txt 

# 나머지 소스 코드를 복사
COPY . .

# 8000번 포트를 외부에 노출
EXPOSE 8000

# uvicorn 서버로 FastAPI 앱을 실행
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]