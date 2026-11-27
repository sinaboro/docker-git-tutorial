# 5장. Docker Compose: 여러 컨테이너를 한 번에

## 학습 목표

- 여러 컨테이너로 이루어진 앱을 `compose.yaml` 한 파일로 정의할 수 있다.
- `docker compose up / ps / logs / down` 으로 앱 전체를 다룬다.
- 서비스 이름으로 컨테이너끼리 통신하는 원리를 이해한다.

## 5-1. 왜 Compose 가 필요할까?

실제 서비스는 컨테이너 하나로 끝나지 않는다. 웹 앱 + 데이터베이스 + 캐시처럼 **여러 컨테이너가 함께** 돌아간다. 이것을 `docker run` 으로 하나하나 띄우려면 이렇게 된다.

```powershell
docker network create counter-net
docker volume create redis-data
docker run -d --name redis --network counter-net -v redis-data:/data redis:8-alpine
docker build -t counter-web .
docker run -d --name web --network counter-net -p 8000:5000 -e REDIS_HOST=redis counter-web
```

명령이 길고, 순서를 지켜야 하고, 지울 때도 하나하나 지워야 한다. **Docker Compose** 는 이 모든 설정을 **`compose.yaml` 파일 하나**에 적어 두고 **명령 한 줄**로 띄우고 끄게 해 준다. Docker Desktop 에 함께 설치되어 있다.

![Docker Compose 구조](../images/docker_compose.png)

## 5-2. 실습 앱: 방문자 카운터

`examples/05_compose/` 는 페이지를 열 때마다 방문 횟수를 세는 앱이다.

- **web**: Flask 웹 앱 (4장과 같은 방식으로 Dockerfile 로 빌드)
- **redis**: 숫자를 저장하는 아주 빠른 저장소 (공식 이미지를 그대로 사용)

**app.py**

<!-- file: examples/05_compose/app.py -->

```python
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
```

`Dockerfile` 은 4장과 같고, `requirements.txt` 에 `redis` 라이브러리가 더해졌다.

## 5-3. compose.yaml 읽기

**compose.yaml**

<!-- file: examples/05_compose/compose.yaml -->

```yaml
# Docker 교안 5장 실습: 컨테이너 두 개(web, redis)를 한 번에 띄우는 설정 파일
# 실행:  docker compose up -d      정리:  docker compose down

services:
  web:                        # 서비스 이름 (= 같은 네트워크 안에서의 주소)
    build: .                  # 이 폴더의 Dockerfile 로 이미지를 만든다
    ports:
      - "8000:5000"           # 내 PC 8000번 → 컨테이너 5000번
    environment:
      REDIS_HOST: redis       # app.py 가 접속할 Redis 주소
    depends_on:
      - redis                 # redis 를 먼저 시작한 뒤 web 을 시작한다
  redis:
    image: redis:8-alpine     # 이미 만들어진 공식 이미지를 그대로 쓴다
    volumes:
      - redis-data:/data      # 방문자 수를 볼륨에 저장 → down 해도 남는다

volumes:
  redis-data:                 # 이름 있는 볼륨 선언
```

| 항목 | 뜻 | docker run 으로 치면 |
|---|---|---|
| `services:` | 띄울 컨테이너(서비스) 목록 | — |
| `web:` / `redis:` | 서비스 이름 | `--name` |
| `build: .` | 이 폴더의 Dockerfile 로 이미지를 만들어 쓴다 | `docker build .` |
| `image:` | 이미 있는 이미지를 쓴다 | `docker run 이미지` |
| `ports:` | 포트 연결 | `-p 8000:5000` |
| `environment:` | 환경 변수 | `-e REDIS_HOST=redis` |
| `volumes:` | 볼륨·폴더 연결 | `-v redis-data:/data` |
| `depends_on:` | 먼저 시작할 서비스 | — |
| 맨 아래 `volumes:` | 이 앱이 쓰는 이름 있는 볼륨 선언 | `docker volume create` |

> **YAML 문법 주의** YAML 은 **들여쓰기(빈칸)** 로 구조를 나타낸다. 탭이 아니라 **빈칸 2칸**씩 들여 쓰고, `키: 값` 의 콜론 뒤에는 **빈칸 한 칸**을 둔다. 들여쓰기가 한 칸만 어긋나도 오류가 난다.

### 서비스 이름이 곧 주소

`app.py` 는 Redis 에 `host="redis"` 로 접속한다. IP 주소를 몰라도 되는 이유는, Compose 가 이 앱 전용 **네트워크**를 자동으로 만들고 그 안에서는 **서비스 이름으로 서로를 찾을 수 있게** 해 주기 때문이다. 그래서 web 컨테이너 입장에서 Redis 의 주소는 `redis:6379` 다.

> 반면 **내 PC(브라우저)** 에서 web 에 접속할 때는 `ports` 로 연결한 `localhost:8000` 을 쓴다. 컨테이너끼리는 **서비스 이름**, 바깥에서는 **localhost:바깥포트**. 이 차이를 꼭 기억하자.

## 5-4. 실행하기: docker compose up

**[PS]**

```powershell
cd C:\study\docker-git-tutorial\examples\05_compose
docker compose up -d
```

```text
[+] Building 1.7s (12/12) FINISHED          ← web 이미지를 먼저 빌드한다 (4장과 같은 과정)
 ...
[+] up 5/5
 ✔ Image 05_compose-web         Built       1.9s
 ✔ Network 05_compose_default   Created     0.0s
 ✔ Volume 05_compose_redis-data Created     0.0s
 ✔ Container 05_compose-redis-1 Started     0.3s
 ✔ Container 05_compose-web-1   Started     0.5s
```

명령 한 줄로 **이미지 빌드·네트워크·볼륨·컨테이너 2개**가 모두 만들어졌다. redis 가 먼저, web 이 나중에 시작된 것도 보인다(`depends_on`). 이름 앞의 `05_compose` 는 **프로젝트 이름**으로, 기본값은 폴더 이름이다.

처음에는 Python·Redis 이미지를 받고 빌드하느라 1~2분 걸릴 수 있다. 끝나면 브라우저에서 http://localhost:8000 을 열고 **새로 고칠(F5) 때마다** 숫자가 올라간다.

![compose 로 띄운 방문자 카운터. 처음 열면 1번, 새로 고칠 때마다 숫자가 1씩 올라간다](../images/scr_br_compose.png)

| 옵션 | 뜻 |
|---|---|
| `-d` | 백그라운드 실행 (빼면 모든 로그가 화면에 나오고, Ctrl+C 로 멈춘다) |
| `--build` | 이미지를 **다시 빌드**하고 띄운다. **소스를 고친 뒤**에 쓴다 |

## 5-5. 상태와 로그 보기: ps, logs

**[PS]**

```powershell
docker compose ps
```

```text
NAME                 IMAGE            COMMAND                   SERVICE   CREATED         STATUS         PORTS
05_compose-redis-1   redis:8-alpine   "docker-entrypoint.s…"   redis     8 seconds ago   Up 7 seconds   6379/tcp
05_compose-web-1     05_compose-web   "python app.py"           web       8 seconds ago   Up 7 seconds   0.0.0.0:8000->5000/tcp, [::]:8000->5000/tcp
```

redis 는 `ports` 를 적지 않았으므로 바깥에 열려 있지 않다(`6379/tcp` 만 보임). web 만 쓰면 되므로 이것이 더 안전하다.

![Docker Desktop 에서는 compose 로 띄운 컨테이너가 프로젝트 이름(05_compose) 아래에 묶여 보인다](../images/scr_dk_compose.png)

Docker Desktop 의 **Containers** 에서는 `05_compose` 한 줄 아래에 `redis-1`, `web-1` 이 **묶여** 보인다(왼쪽 ∨ 를 눌러 펼친다). Port(s) 칸에 web-1 만 `8000:5000` 이 있고 redis-1 은 비어 있는 것이 위 `docker compose ps` 결과와 같다. 묶음 줄의 휴지통을 누르면 `docker compose down` 처럼 묶인 컨테이너를 한꺼번에 지운다. (그림 아래쪽 flask1, web2 는 앞 장에서 만든 컨테이너다)

**[PS]**

```powershell
docker compose logs web
```

```text
web-1  |  * Running on http://127.0.0.1:5000
web-1  |  * Running on http://172.21.0.3:5000
web-1  | Press CTRL+C to quit
web-1  | 172.21.0.1 - - [16/Nov/2026 00:16:53] "GET / HTTP/1.1" 200 -
web-1  | 172.21.0.1 - - [16/Nov/2026 00:16:53] "GET / HTTP/1.1" 200 -
```

서비스 이름을 빼면 모든 서비스의 로그가 함께 나온다. `-f` 를 붙이면 계속 따라가며 본다(끝낼 때 Ctrl+C).

> 로그에 `127.0.0.1:5000` 과 `172.21.0.3:5000` 두 주소가 보이는 것은 앱이 `0.0.0.0`(모든 주소)으로 열려 있다는 뜻이다. 그래서 컨테이너 밖에서도 접속된다. 브라우저 주소창에는 이 주소가 아니라 `ports` 로 연결한 **`localhost:8000`** 을 쓴다.

## 5-6. 소스를 고쳤을 때

VS Code 에서 `examples\05_compose\app.py` 를 열고, `return` 줄의 `<h1>방문자 카운터</h1>` 를 `<h1>우리 사이트 방문자</h1>` 로 고쳐 저장한다. (따옴표·괄호와 줄 앞 빈칸은 건드리지 않는다) 브라우저를 새로 고쳐 보면 **바뀌지 않는다.** 이미지 안에 들어간 것은 **빌드할 때의 app.py** 이기 때문이다. 다시 빌드해서 띄운다.

**[PS]**

```powershell
docker compose up -d --build
```

바뀐 서비스(web)만 새로 만들어지고 redis 는 그대로다. 방문자 수도 이어진다.

> 개발 중에 매번 빌드하기 번거롭다면, 3장의 **바인드 마운트**로 소스 폴더를 컨테이너에 연결하는 방법도 있다. (부록 A 참고)

## 5-7. 끄기: docker compose down

**[PS]**

```powershell
docker compose down
```

```text
[+] down 3/3
 ✔ Container 05_compose-web-1   Removed     3.3s
 ✔ Container 05_compose-redis-1 Removed     0.3s
 ✔ Network 05_compose_default   Removed     0.2s
```

컨테이너와 네트워크는 지워졌지만 **볼륨은 남았다.** 다시 `docker compose up -d` 하고 페이지를 열면 숫자가 **이어서** 올라간다.

```text
이 페이지는 4번 열렸습니다.
```

볼륨까지 모두 지우려면 `-v` 를 붙인다. 방문자 수가 처음부터 다시 시작된다.

**[PS]**

```powershell
docker compose down -v
```

```text
[+] down 4/4
 ✔ Container 05_compose-web-1   Removed     3.3s
 ✔ Container 05_compose-redis-1 Removed     0.4s
 ✔ Volume 05_compose_redis-data Removed     0.0s
 ✔ Network 05_compose_default   Removed     0.2s
```

| 명령 | 컨테이너 | 네트워크 | 볼륨(데이터) |
|---|---|---|---|
| `docker compose stop` | 멈춤 (남아 있음) | 남음 | 남음 |
| `docker compose down` | 삭제 | 삭제 | **남음** |
| `docker compose down -v` | 삭제 | 삭제 | **삭제** |

> **주의** `docker compose` 명령은 **compose.yaml 이 있는 폴더**에서 쳐야 한다. 다른 폴더에서 치면 `no configuration file provided: not found` 오류가 난다.

## 5-8. 데이터베이스와 함께 쓰는 예

실무에서 가장 흔한 조합은 **웹 앱 + PostgreSQL** 이다. 형태만 눈에 익혀 두자.

```yaml
services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql://app:secret@db:5432/appdb   # 주소에 서비스 이름 db
    depends_on:
      - db
  db:
    image: postgres:18
    environment:
      POSTGRES_USER: app
      POSTGRES_PASSWORD: secret
      POSTGRES_DB: appdb
    volumes:
      - pgdata:/var/lib/postgresql      # DB 데이터는 볼륨에

volumes:
  pgdata:
```

## 정리

| 명령 | 하는 일 |
|---|---|
| `docker compose up -d` | compose.yaml 대로 모두 만들고 실행 |
| `docker compose up -d --build` | 이미지를 다시 빌드하고 실행 (소스 수정 후) |
| `docker compose ps` | 이 앱의 컨테이너 상태 |
| `docker compose logs [-f] [서비스]` | 로그 보기 |
| `docker compose down` | 컨테이너·네트워크 삭제 (볼륨은 남김) |
| `docker compose down -v` | 볼륨까지 삭제 |

## 확인 문제

1. web 컨테이너의 app.py 가 Redis 에 접속할 때 `localhost` 가 아니라 `redis` 를 주소로 쓰는 이유는?
2. `app.py` 를 고쳤는데 브라우저에 반영되지 않는다. 어떤 명령을 쳐야 할까?
3. `docker compose down` 을 한 뒤 다시 `up` 했더니 방문자 수가 이어졌다. 왜 그런가? 처음부터 다시 세려면?
