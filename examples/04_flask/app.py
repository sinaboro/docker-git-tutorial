# Docker 교안 4장 실습: Dockerfile 로 이미지를 만들 '나의 웹 앱'
# Flask 로 만든 아주 작은 웹 서버다. 주소 / 로 접속하면 인사말을 돌려준다.
import os
import socket

from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello():
    # GREETING 환경 변수가 있으면 그 값을, 없으면 기본 인사말을 쓴다.
    # → docker run -e GREETING=... 으로 바꿔 볼 수 있다.
    greeting = os.environ.get("GREETING", "안녕하세요, Docker!")
    # socket.gethostname() 은 컨테이너 ID 앞부분이 된다. (어느 컨테이너가 답했는지 확인용)
    return f"<h1>{greeting}</h1><p>응답한 컨테이너: {socket.gethostname()}</p>"


if __name__ == "__main__":
    # host="0.0.0.0" 이 중요하다. 127.0.0.1 로 열면 컨테이너 밖(내 PC)에서 접속할 수 없다.
    app.run(host="0.0.0.0", port=5000)
