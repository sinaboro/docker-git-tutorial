# 4장. Dockerfile 로 나만의 이미지 만들기

## 학습 목표

- Dockerfile 의 주요 명령(`FROM`, `WORKDIR`, `COPY`, `RUN`, `EXPOSE`, `CMD`)을 읽고 쓸 수 있다.
- `docker build` 로 내 앱의 이미지를 만들고 실행한다.
- 이미지가 레이어로 쌓이는 원리와 빌드 캐시를 이해한다.

## 4-1. Dockerfile 이란?

지금까지는 남이 만든 이미지(nginx, postgres)를 받아 썼다. 이제 **내가 만든 프로그램**을 이미지로 만들어 보자. 이미지를 만드는 **설계도**가 **Dockerfile** 이다.

![Dockerfile → 이미지 → 컨테이너](../images/docker_build_flow.png)

| 단계 | 명령 | 결과 |
|---|---|---|
| 설계도 쓰기 | (직접 작성) | `Dockerfile` |
| 이미지 만들기 | `docker build` | 이미지 (틀) |
| 실행하기 | `docker run` | 컨테이너 (붕어빵) |
| 공유하기 | `docker push` | Docker Hub 에 올라간 이미지 (부록 A) |

## 4-2. 실습 앱 살펴보기

`examples/04_flask/` 에 파이썬 **Flask** 로 만든 아주 작은 웹 앱이 있다. 내 PC 에 파이썬이 없어도 괜찮다. **파이썬은 이미지 안에 들어간다.**

```text
04_flask/
├── app.py              웹 앱 소스
├── requirements.txt    필요한 라이브러리 목록
├── Dockerfile          이미지 설계도
└── .dockerignore       이미지에 넣지 않을 파일 목록
```

**app.py**

<!-- file: examples/04_flask/app.py -->

```python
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
```

**requirements.txt**

<!-- file: examples/04_flask/requirements.txt -->

```conf
flask==3.1.2
```

## 4-3. Dockerfile 읽기

**Dockerfile** (파일 이름은 정확히 `Dockerfile`, 확장자 없음)

<!-- file: examples/04_flask/Dockerfile -->

```dockerfile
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
```

| 명령 | 뜻 |
|---|---|
| `FROM 이미지` | **바탕 이미지**. 모든 Dockerfile 은 FROM 으로 시작한다. 여기서는 파이썬이 설치된 리눅스 |
| `WORKDIR 경로` | 이후 명령을 실행할 **작업 폴더** (없으면 만든다). `cd` 와 비슷하다 |
| `COPY 내PC 이미지안` | 내 PC 의 파일을 이미지 안으로 **복사**한다. `.` 은 "지금 폴더(WORKDIR)" |
| `RUN 명령` | 이미지를 **만드는 중에** 실행할 명령 (라이브러리 설치 등) |
| `EXPOSE 포트` | 이 앱이 쓰는 포트를 **알려 주는 메모**. 실제로 포트를 여는 것은 `docker run -p` 다 |
| `CMD ["명령", "인자"]` | 컨테이너가 **시작될 때** 실행할 명령. 하나만 쓴다 |

> **RUN 과 CMD 의 차이** `RUN` 은 이미지를 **만들 때** 한 번 실행된다(예: 라이브러리 설치). `CMD` 는 컨테이너를 **켤 때마다** 실행된다(예: 앱 시작). 헷갈리기 쉬운 부분이다.

### .dockerignore

`.gitignore` 처럼 **이미지에 넣지 않을 파일**을 적는다. `COPY . .` 가 쓸데없는 파일(가상 환경, 캐시, `.git`)까지 복사하지 않게 해 준다.

<!-- file: examples/04_flask/.dockerignore -->

```gitignore
# 이미지에 넣지 않을 파일 목록 (.gitignore 와 같은 문법)
__pycache__/
*.pyc
.venv/
.git/
```

## 4-4. 이미지 만들기: docker build

**[PS]**

```powershell
cd C:\study\docker-git-tutorial\examples\04_flask
docker build -t my-flask:1.0 .         # 맨 끝의 점(.)까지 꼭 입력
```

```text
[+] Building 9.6s (10/10) FINISHED                      docker:desktop-linux
 => [internal] load build definition from Dockerfile                      0.0s
 => [internal] load metadata for docker.io/library/python:3.13-slim       4.3s
 => [internal] load .dockerignore                                         0.0s
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:e48f59cd...      1.7s
 => [internal] load build context                                         0.0s
 => [2/5] WORKDIR /app                                                    0.3s
 => [3/5] COPY requirements.txt .                                         0.0s
 => [4/5] RUN pip install --no-cache-dir -r requirements.txt              2.8s
 => [5/5] COPY . .                                                        0.1s
 => exporting to image                                                    2.2s
 => => naming to docker.io/library/my-flask:1.0                           0.0s
```

| 부분 | 뜻 |
|---|---|
| `-t my-flask:1.0` | 만들 이미지의 **이름:태그** (t = tag) |
| `.` (맨 끝 점) | **빌드 컨텍스트**. Dockerfile 과 복사할 파일이 있는 폴더 = 지금 폴더. **빠뜨리기 쉬우니 주의!** |

`[1/5]` ~ `[5/5]` 는 Dockerfile 의 명령이 한 줄씩 실행되는 과정이다. (오른쪽 시간은 PC·인터넷 속도에 따라 다르다. 처음에는 바탕 이미지 `python:3.13-slim` 을 받느라 더 오래 걸린다) 만든 이미지를 확인한다.

**[PS]**

```powershell
docker images my-flask
```

```text
IMAGE          ID             DISK USAGE   CONTENT SIZE   EXTRA
my-flask:1.0   a15df971f18e        197MB         48.2MB
```

## 4-5. 내 이미지로 컨테이너 실행

**[PS]**

```powershell
docker run -d -p 5000:5000 --name flask1 my-flask:1.0
```

브라우저에서 http://localhost:5000 을 열면 다음처럼 보인다.

![내가 만든 이미지 my-flask:1.0 으로 띄운 flask1 컨테이너가 응답한 화면](../images/scr_br_flask.png)

"응답한 컨테이너" 의 값은 컨테이너 ID 앞부분이다. `-e` 로 환경 변수를 넘겨 인사말을 바꾼 컨테이너를 하나 더 띄워 보자. **같은 이미지로 서로 다른 컨테이너**가 동시에 돈다.

**[PS]**

```powershell
docker run -d -p 5001:5000 -e GREETING="반가워요" --name flask2 my-flask:1.0
```

http://localhost:5001 →

```text
반가워요
응답한 컨테이너: 9f6c84523b0b
```

> 앱이 `host="0.0.0.0"` 으로 열려 있는 것이 중요하다. `127.0.0.1` 로 열면 **컨테이너 안에서만** 접속할 수 있어서, `-p` 로 포트를 연결해도 내 PC 브라우저에서는 접속되지 않는다. (부록 C)

## 4-6. 레이어와 빌드 캐시

이미지는 Dockerfile 의 명령 한 줄마다 **레이어(층)** 가 하나씩 쌓여 만들어진다.

![Dockerfile 과 이미지 레이어](../images/docker_layers.png)

Docker 는 각 레이어를 **기억(캐시)** 해 둔다. 다시 빌드할 때 **바뀐 것이 없는 줄은 다시 실행하지 않고** 저장해 둔 레이어를 그대로 쓴다. 단, 어떤 줄이 바뀌면 **그 줄부터 아래는 모두 다시** 실행한다.

소스를 조금 고친 뒤 다시 빌드해 보자. VS Code 에서 `examples\04_flask\app.py` 를 열고, 아래 줄의 인사말 끝에 ` (1.1)` 을 붙여 저장한다.

```python
    greeting = os.environ.get("GREETING", "안녕하세요, Docker! (1.1)")
```

> 파이썬은 **줄 앞의 빈칸(들여쓰기)** 이 문법이다. 따옴표 안의 글자만 고치고, 줄 앞의 빈칸 4칸은 건드리지 않는다.

같은 폴더(`04_flask`)에서 새 태그 `1.1` 로 빌드한다.

**[PS]**

```powershell
docker build -t my-flask:1.1 .
```

```text
[+] Building 0.6s (10/10) FINISHED                      docker:desktop-linux
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:e48f59cd...      0.0s
 => CACHED [2/5] WORKDIR /app                                             0.0s
 => CACHED [3/5] COPY requirements.txt .                                  0.0s
 => CACHED [4/5] RUN pip install --no-cache-dir -r requirements.txt       0.0s
 => [5/5] COPY . .                                                        0.0s
 => exporting to image                                                    0.2s
```

`CACHED` 가 붙은 단계는 다시 하지 않았다. 처음엔 10초 가까이 걸린 빌드가 **0.6초** 만에 끝났다. `app.py` 가 들어가는 `[5/5] COPY . .` 만 다시 실행되었다.

새 이미지로 컨테이너를 띄워 바뀐 인사말을 확인한다. (5000, 5001 은 이미 쓰고 있으므로 5002 번)

**[PS]**

```powershell
docker run -d -p 5002:5000 --name flask3 my-flask:1.1
```

http://localhost:5002 → `안녕하세요, Docker! (1.1)`. 반면 http://localhost:5000 (1.0 이미지로 만든 flask1)은 그대로 `안녕하세요, Docker!` 다. **이미지는 만들 때의 소스를 담아 두므로**, 소스를 고치면 이미지를 다시 빌드해야 반영된다.

> **왜 requirements.txt 를 먼저 따로 복사할까?** 만약 `COPY . .` 를 먼저 하고 `RUN pip install` 을 그 뒤에 두면, `app.py` 한 글자만 고쳐도 `COPY . .` 가 바뀌므로 **pip install 까지 매번 다시** 실행된다. 자주 바뀌지 않는 것(라이브러리 설치)은 **위에**, 자주 바뀌는 것(소스 코드)은 **아래에** 두는 것이 Dockerfile 작성의 기본 요령이다.

이미지의 레이어 기록은 `docker history` 로 볼 수 있다.

**[PS]**

```powershell
docker history my-flask:1.0
```

```text
IMAGE          CREATED          CREATED BY                                       SIZE
a15df971f18e   11 seconds ago   CMD ["python" "app.py"]                          0B
<missing>      11 seconds ago   EXPOSE [5000/tcp]                                0B
<missing>      11 seconds ago   COPY . . # buildkit                              20.5kB
<missing>      11 seconds ago   RUN /bin/sh -c pip install --no-cache-dir -r…   15.6MB
<missing>      14 seconds ago   COPY requirements.txt . # buildkit               12.3kB
<missing>      14 seconds ago   WORKDIR /app                                     8.19kB
<missing>      10 days ago      CMD ["python3"]                                  0B
...
```

위쪽 6줄이 내 Dockerfile 이 만든 레이어이고, 그 아래는 바탕 이미지(`python:3.13-slim`)의 레이어다. Flask 설치 레이어가 15.6MB 로 가장 크다.

**[PS]**

```powershell
docker rm -f flask1 flask2 flask3      # 실습한 컨테이너 정리
```

## 4-7. 좋은 Dockerfile 을 위한 요령

| 요령 | 이유 |
|---|---|
| 바탕 이미지 버전을 적는다 (`python:3.13-slim`) | `latest` 는 언제 바뀔지 몰라 빌드 결과가 달라질 수 있다 |
| `slim`, `alpine` 같은 작은 이미지를 쓴다 | 이미지가 작을수록 받기 빠르고 안전하다 |
| 잘 안 바뀌는 줄을 위에 둔다 | 빌드 캐시를 최대한 활용한다 |
| `.dockerignore` 를 만든다 | 쓸데없는 파일·비밀 파일이 이미지에 들어가지 않게 |
| 비밀번호를 Dockerfile 에 쓰지 않는다 | 이미지를 받은 누구나 볼 수 있다. 실행할 때 `-e` 로 넘긴다 |

## 정리

| 명령 | 하는 일 |
|---|---|
| `docker build -t 이름:태그 .` | 지금 폴더의 Dockerfile 로 이미지 만들기 |
| `docker run -d -p 바깥:안 이름:태그` | 내 이미지로 컨테이너 실행 |
| `docker history 이미지` | 이미지의 레이어 보기 |

| Dockerfile 명령 | 한 줄 요약 |
|---|---|
| `FROM` | 바탕 이미지 |
| `WORKDIR` | 작업 폴더 |
| `COPY` | 파일 복사 |
| `RUN` | 빌드할 때 실행 (설치) |
| `EXPOSE` | 쓰는 포트 메모 |
| `CMD` | 컨테이너 시작할 때 실행 |

## 확인 문제

1. `docker build -t my-app:1.0` 을 쳤더니 `requires 1 argument` 오류가 났다. 무엇을 빠뜨렸을까?
2. `RUN pip install ...` 과 `CMD ["python", "app.py"]` 는 각각 언제 실행되는가?
3. 아래 Dockerfile 은 소스를 고칠 때마다 빌드가 느리다. 어떻게 고치면 될까?

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "app.py"]
```
