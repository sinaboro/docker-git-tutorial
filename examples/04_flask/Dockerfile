# Docker 교안 4장 실습: 나의 Flask 앱을 이미지로 만드는 설계도
# 위에서 아래로 한 줄씩 실행되고, 줄마다 '레이어'가 하나씩 쌓인다.

# 1) 바탕 이미지: 파이썬 3.13 이 설치된 가벼운(slim) 리눅스
FROM python:3.13-slim

# 2) 컨테이너 안에서 작업할 폴더 (없으면 만들고, 이후 명령은 이 폴더에서 실행)
WORKDIR /app

# 3) 라이브러리 목록만 먼저 복사해서 설치한다.
#    app.py 만 고쳤을 때는 이 두 줄의 캐시가 그대로 쓰여서 빌드가 빨라진다.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4) 나머지 소스 코드를 복사한다. (.dockerignore 에 적힌 파일은 빠진다)
COPY . .

# 5) 이 컨테이너가 5000번 포트를 쓴다는 '안내문' (실제로 여는 것은 docker run -p)
EXPOSE 5000

# 6) 컨테이너가 시작될 때 실행할 명령
CMD ["python", "app.py"]
