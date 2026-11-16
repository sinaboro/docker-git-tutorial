# Docker 교안 5장 실습: 방문자 수를 세는 웹 앱 (Flask + Redis)
# 웹 컨테이너(web)와 저장소 컨테이너(redis) 두 개가 함께 동작한다.
import os

from flask import Flask
from redis import Redis

app = Flask(__name__)

# 호스트 이름 "redis" 는 compose.yaml 의 서비스 이름이다.
# Compose 가 만든 네트워크 안에서는 서비스 이름이 곧 주소가 된다.
redis = Redis(host=os.environ.get("REDIS_HOST", "redis"), port=6379)


@app.route("/")
def index():
    # incr: 값을 1 늘리고 늘어난 값을 돌려준다. (키가 없으면 0 에서 시작)
    count = redis.incr("hits")
    return f"<h1>방문자 카운터</h1><p>이 페이지는 {count}번 열렸습니다.</p>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
