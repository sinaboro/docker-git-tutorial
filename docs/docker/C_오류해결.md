# 부록 C. 자주 만나는 오류와 해결

막히면 먼저 **`docker ps -a`**(컨테이너 상태)와 **`docker logs <이름>`**(로그)을 본다. 원인의 대부분이 거기에 있다.

## C-1. 설치·Docker Desktop

| 증상 | 원인 | 해결 |
|---|---|---|
| `failed to connect to the docker API at npipe:...` / `Cannot connect to the Docker daemon` | Docker Desktop 이 꺼져 있음 | Docker Desktop 실행 → **Engine running** 이 될 때까지 기다리기 |
| `docker : 'docker' 용어가 ... 인식되지 않습니다` | 설치 직후 창을 새로 열지 않음 | 터미널을 닫았다 다시 열기 |
| `WSL 2 installation is incomplete` / WSL 업데이트 요구 | WSL 2 가 없거나 오래됨 | 관리자 PowerShell 에서 `wsl --install` 또는 `wsl --update` → 재부팅 |
| `Virtualization support not detected` | BIOS 에서 가상화가 꺼짐 | BIOS(UEFI) 설정에서 Intel VT-x / AMD SVM 을 켜기 |
| Docker Desktop 이 계속 Starting... | 메모리 부족, WSL 오류 | PC 재부팅. Docker Desktop → Troubleshoot → **Restart** |
| C 드라이브 용량이 계속 줄어듦 | 이미지·빌드 캐시가 쌓임 | `docker system df` 로 확인 후 정리 (부록 A-7) |

## C-2. 이미지·컨테이너

| 증상 | 원인 | 해결 |
|---|---|---|
| `Unable to find image ... pull access denied` / `repository does not exist` | 이미지 이름·태그 오타, 또는 비공개 이미지 | Docker Hub 에서 정확한 이름·태그 확인 |
| `Bind for 0.0.0.0:8080 failed: port is already allocated` | 그 포트를 다른 컨테이너·프로그램이 쓰는 중 | `docker ps` 로 확인해 멈추거나, `-p 8081:80` 처럼 바깥 포트를 바꾸기 |
| `Conflict. The container name "/web1" is already in use` | 같은 이름의 컨테이너가 이미 있음 (멈춘 것 포함) | `docker start web1` 로 다시 켜거나, `docker rm -f web1` 후 다시 run |
| `container is running: stop the container before removing` | 실행 중인 컨테이너를 rm 함 | `docker stop` 후 rm, 또는 `docker rm -f` |
| `image is being used by stopped container` | 그 이미지로 만든 컨테이너가 남아 있음 | `docker ps -a` 로 찾아 `docker rm` 후 `docker rmi` |
| 컨테이너가 바로 `Exited` 가 됨 | 프로그램이 오류로 끝났거나, 할 일이 끝남 | `docker logs <이름>` 으로 원인 확인. 예: postgres 는 `POSTGRES_PASSWORD` 가 없으면 바로 꺼진다 |
| `exec: "bash": executable file not found` | 이미지에 bash 가 없음 (alpine 등) | `docker exec -it <이름> sh` |
| `the input device is not a TTY` | Git Bash 등에서 `-it` 를 씀 | PowerShell 에서 실행하거나, 명령 앞에 `winpty` 를 붙이기 |
| Git Bash 에서 `/usr/share/...` 경로가 `C:/Program Files/Git/usr/share/...` 로 바뀜 | Git Bash 의 경로 자동 변환 | PowerShell 을 쓰거나, 경로를 `//usr/share/...` 처럼 슬래시 두 개로 시작 |

## C-3. 접속이 안 될 때

| 증상 | 원인 | 해결 |
|---|---|---|
| 브라우저에서 `localhost:8080` 이 안 열림 | `-p` 를 빠뜨렸거나 포트 번호가 반대 | `docker ps` 의 PORTS 열에 `0.0.0.0:8080->80/tcp` 가 있는지 확인. 순서는 `바깥:안` |
| 포트는 열렸는데 응답이 없음 (`ERR_EMPTY_RESPONSE`) | 앱이 `127.0.0.1` 로 열려 컨테이너 밖에서 접속 불가 | 앱을 `0.0.0.0` 으로 열기 (4장 app.py 참고) |
| 컨테이너끼리 `localhost` 로 접속이 안 됨 | 컨테이너마다 localhost 는 **자기 자신** | Compose 에서는 **서비스 이름**(`redis`, `db`)을 주소로 쓰기 |
| `Connection refused` (web → db) | db 가 아직 준비되지 않음 | 잠시 뒤 다시 시도, 또는 `healthcheck` + `depends_on: condition: service_healthy` (부록 A-9) |

## C-4. 볼륨·바인드 마운트

| 증상 | 원인 | 해결 |
|---|---|---|
| 바인드 마운트했는데 폴더가 비어 보임 | 왼쪽 경로가 틀려서 빈 폴더가 새로 연결됨 | **절대 경로**인지 확인. PowerShell 은 `${PWD}\폴더` |
| `invalid reference format` | 경로에 빈칸이 있어 명령이 잘림 | `-v "${PWD}\html:/usr/share/nginx/html"` 처럼 큰따옴표로 감싸기 |
| 컨테이너를 다시 만들었더니 DB 데이터가 사라짐 | 볼륨을 연결하지 않음 | `-v pgdata:/var/lib/postgresql` 처럼 볼륨 연결 |
| 데이터를 처음부터 다시 시작하고 싶음 | 볼륨에 예전 데이터가 남아 있음 | `docker compose down -v` 또는 `docker volume rm <이름>` |

## C-5. Dockerfile·Compose

| 증상 | 원인 | 해결 |
|---|---|---|
| `docker build requires 1 argument` / `"docker buildx build" requires exactly 1 argument` | 맨 끝의 `.` 을 빠뜨림 | `docker build -t 이름 .` |
| `failed to read dockerfile: open Dockerfile: no such file` | Dockerfile 이 없는 폴더에서 빌드, 또는 이름이 `Dockerfile.txt` | 폴더 확인. 탐색기에서 **파일 확장명 보기**를 켜고 `.txt` 지우기 |
| `COPY failed: file not found` | 복사할 파일이 빌드 컨텍스트(폴더)에 없거나 `.dockerignore` 에 걸림 | 경로·`.dockerignore` 확인 |
| 소스를 고쳤는데 반영이 안 됨 | 이미지를 다시 빌드하지 않음 | `docker compose up -d --build` |
| `no configuration file provided: not found` | compose.yaml 이 없는 폴더에서 compose 명령 | `cd` 로 compose.yaml 이 있는 폴더로 이동 |
| `yaml: line 5: mapping values are not allowed` / `did not find expected key` | YAML 들여쓰기 오류, 탭 사용 | 빈칸 2칸 들여쓰기, `키: 값` 의 콜론 뒤 빈칸. `docker compose config` 로 검사 |
| `pip install` 단계에서 오래 걸리거나 실패 | 인터넷 연결, 라이브러리 이름·버전 오타 | `requirements.txt` 확인, 다시 빌드 |
