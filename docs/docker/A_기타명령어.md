# 부록 A. 기타 명령어

본문에서 다루지 않았지만 알아 두면 도움이 되는 Docker 명령어를 모았다.

## A-1. 컨테이너 자세히 보기: inspect, stats, top, port

**[PS]**

```powershell
docker inspect web1                              # 모든 정보 (JSON, 매우 길다)
docker inspect -f "{{.State.Status}}" web1       # 원하는 값만 골라 보기
```

```text
running
```

**[PS]**

```powershell
docker stats --no-stream web1     # CPU·메모리 사용량 (--no-stream 빼면 실시간)
```

```text
CONTAINER ID   NAME   CPU %   MEM USAGE / LIMIT     MEM %   NET I/O     BLOCK I/O     PIDS
71a7a8c5d9f8   web1   0.00%   6.828MiB / 15.59GiB   0.04%   1kB / 84B   0B / 8.19kB   7
```

**[PS]**

```powershell
docker top web1       # 컨테이너 안에서 돌고 있는 프로세스
docker port web1      # 포트 연결 상태
```

```text
80/tcp -> 0.0.0.0:8080
80/tcp -> [::]:8080
```

## A-2. 파일 주고받기: docker cp

**[PS]**

```powershell
# 내 PC → 컨테이너
docker cp .\index.html web1:/usr/share/nginx/html/index.html
# 컨테이너 → 내 PC
docker cp web1:/etc/nginx/nginx.conf .\nginx.conf
```

> 잠깐 확인할 때는 편하지만, 컨테이너를 지우면 넣은 파일도 사라진다. 계속 쓸 파일은 바인드 마운트(3장)나 Dockerfile 의 COPY(4장)를 쓴다.

## A-3. 컨테이너 관리 기타

| 명령 | 뜻 |
|---|---|
| `docker rename web1 myweb` | 컨테이너 이름 바꾸기 |
| `docker restart web1` | 껐다 켜기 |
| `docker pause` / `docker unpause` | 일시 정지 / 다시 진행 |
| `docker kill web1` | 즉시 강제 종료 (stop 이 안 될 때) |
| `docker wait web1` | 컨테이너가 끝날 때까지 기다리기 |
| `docker attach web1` | 실행 중인 컨테이너의 메인 화면에 붙기 |
| `docker create` | 만들기만 하고 시작은 안 함 (`run` = create + start) |
| `docker ps -q` | ID 만 출력 (다른 명령과 조합할 때) |
| `docker ps --filter "status=exited"` | 멈춘 컨테이너만 |

### docker run 의 기타 옵션

| 옵션 | 뜻 |
|---|---|
| `--restart unless-stopped` | 컨테이너가 죽거나 PC 를 재부팅해도 다시 시작 |
| `--env-file .env` | `.env` 파일의 환경 변수를 한꺼번에 넘기기 |
| `-w /app` | 작업 폴더 지정 |
| `--network mynet` | 특정 네트워크에 연결 |
| `--memory 512m`, `--cpus 1` | 메모리·CPU 사용량 제한 |
| `-u 1000` | 실행할 사용자 지정 |
| `--entrypoint sh` | 이미지에 정해진 시작 명령 대신 다른 명령 실행 |

## A-4. 네트워크: docker network

Compose 는 네트워크를 자동으로 만들어 주지만, `docker run` 으로 컨테이너끼리 이름으로 통신하게 하려면 직접 만든다.

**[PS]**

```powershell
docker network create mynet
docker run -d --name n1 --network mynet nginx
docker run --rm --network mynet alpine wget -qO- http://n1     # 이름 n1 으로 접속
docker network ls
```

```text
<title>Welcome to nginx!</title>
...
NETWORK ID     NAME      DRIVER    SCOPE
dadb89980579   bridge    bridge    local
62f6901f3e43   host      host      local
2783a5a8258d   mynet     bridge    local
619d74bc1424   none      null      local
```

| 명령 | 뜻 |
|---|---|
| `docker network ls` | 네트워크 목록 |
| `docker network inspect mynet` | 어떤 컨테이너가 연결되어 있는지 |
| `docker network connect mynet web1` | 실행 중인 컨테이너를 네트워크에 연결 |
| `docker network rm mynet` | 네트워크 지우기 |

> 기본 네트워크(`bridge`)에서는 컨테이너 **이름으로 통신할 수 없다.** 직접 만든 네트워크나 Compose 네트워크에서만 이름이 주소가 된다.

## A-5. 이미지 공유: login, tag, push

내 이미지를 Docker Hub 에 올리면 다른 PC 에서 `docker pull` 로 받을 수 있다. (Docker Hub 가입 필요)

**[PS]**

```powershell
docker login                                   # Docker Hub 로그인 (브라우저 인증)
docker tag my-flask:1.0 <아이디>/my-flask:1.0     # 올릴 이름으로 태그 붙이기
docker push <아이디>/my-flask:1.0                 # 올리기
docker pull <아이디>/my-flask:1.0                 # 다른 PC 에서 받기
```

- Docker Hub 에 올리려면 이미지 이름이 **`아이디/이름:태그`** 꼴이어야 한다. `docker tag` 는 같은 이미지에 이름을 하나 더 붙일 뿐 복사하지 않는다.
- 회사에서는 GitHub Container Registry(`ghcr.io`), AWS ECR 같은 다른 레지스트리를 쓰기도 한다.

## A-6. 이미지 관리 기타

| 명령 | 뜻 |
|---|---|
| `docker image ls` | `docker images` 와 같음 |
| `docker image history 이미지` | 레이어 기록 (4장) |
| `docker image inspect 이미지` | 이미지 정보 |
| `docker save -o my.tar 이미지` | 이미지를 파일로 저장 (인터넷 없는 곳으로 옮길 때) |
| `docker load -i my.tar` | 파일에서 이미지 불러오기 |
| `docker commit 컨테이너 새이미지` | 컨테이너의 현재 상태를 이미지로 (권장하지 않음. Dockerfile 을 쓴다) |
| `docker search nginx` | Docker Hub 검색 |
| `docker build --no-cache -t 이름 .` | 캐시 없이 처음부터 빌드 |
| `docker build -f 다른파일 .` | `Dockerfile` 이 아닌 다른 이름의 설계도 사용 |

## A-7. 디스크 정리: system df, prune

Docker 를 쓰다 보면 안 쓰는 이미지·컨테이너·빌드 캐시가 쌓여 디스크를 차지한다.

**[PS]**

```powershell
docker system df          # 얼마나 쓰고 있는지
```

```text
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          14        3         3.437GB   1.321GB (38%)
Containers      4         1         46.86MB   46.83MB (99%)
Local Volumes   6         1         234MB     168.4MB (71%)
Build Cache     36        0         1.36GB    114.7kB
```

| 명령 | 지우는 것 |
|---|---|
| `docker container prune` | 멈춘 컨테이너 모두 |
| `docker image prune` | 이름 없는(`<none>`) 이미지 |
| `docker image prune -a` | 컨테이너가 쓰지 않는 이미지 모두 |
| `docker volume prune` | 쓰지 않는 볼륨 (**데이터 삭제 주의**) |
| `docker builder prune` | 빌드 캐시 |
| `docker system prune` | 멈춘 컨테이너 + 안 쓰는 네트워크 + 이름 없는 이미지 + 빌드 캐시 |

> **주의** prune 은 **되돌릴 수 없다.** 실행하면 무엇을 지울지 묻는다. 특히 볼륨에는 DB 데이터가 있을 수 있으니 `docker volume ls` 로 먼저 확인한다.

## A-8. Compose 기타 명령

| 명령 | 뜻 |
|---|---|
| `docker compose build` | 이미지 빌드만 |
| `docker compose start` / `stop` | 만들어진 컨테이너 켜기 / 멈추기 (지우지 않음) |
| `docker compose restart web` | 서비스 하나 다시 시작 |
| `docker compose exec web bash` | 실행 중인 서비스 안으로 들어가기 (`sh` 인 이미지도 있음) |
| `docker compose run --rm web python -V` | 서비스 설정으로 일회용 컨테이너 실행 |
| `docker compose pull` | `image:` 로 쓰는 이미지 새로 받기 |
| `docker compose config` | 최종 설정 확인 (YAML 문법 검사에도 유용) |
| `docker compose top` | 서비스별 프로세스 |
| `docker compose -f other.yaml up -d` | 다른 이름의 Compose 파일 사용 |
| `docker compose -p myproj up -d` | 프로젝트 이름 지정 (기본은 폴더 이름) |
| `docker compose watch` | 소스가 바뀌면 자동으로 컨테이너에 반영 (`develop.watch` 설정 필요) |

### 개발할 때 소스를 바인드 마운트하기

5장에서는 소스를 고칠 때마다 `--build` 를 해야 했다. 개발 중에는 소스 폴더를 컨테이너에 연결하고 자동 재시작 기능을 켜면 편하다.

```yaml
services:
  web:
    build: .
    ports:
      - "8000:5000"
    volumes:
      - ./:/app                 # 내 소스 폴더 → 컨테이너 /app (바인드 마운트)
    environment:
      FLASK_DEBUG: "1"          # Flask 가 소스 변경을 감지해 자동 재시작
```

## A-9. compose.yaml 의 기타 설정

| 설정 | 뜻 |
|---|---|
| `container_name: my-web` | 컨테이너 이름 고정 |
| `restart: unless-stopped` | 죽으면 다시 시작 |
| `env_file: .env` | 환경 변수를 파일에서 읽기 |
| `command: python app.py` | Dockerfile 의 CMD 대신 실행할 명령 |
| `healthcheck:` | 서비스가 정상인지 주기적으로 검사 |
| `depends_on: db: condition: service_healthy` | db 가 **정상(healthy)이 된 뒤** 시작 |
| `networks:` | 네트워크를 직접 나누기 |
| `profiles:` | 필요할 때만 켜는 서비스 묶음 |
