# Docker 교안 5장 실습: 방문자 카운터 웹 앱의 이미지 (4장 Dockerfile 과 같은 구조)
FROM python:3.13-slim
WORKDIR /app
# 라이브러리 먼저 설치 → 소스만 바뀌면 이 레이어는 캐시를 쓴다
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
