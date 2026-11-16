# 부록 B. 명령어 한눈에 보기

본문에서 배운 **자주 쓰는 명령**만 모았다. 인쇄해서 옆에 두고 보자.

## 자주 쓰는 Docker 명령

| 분류 | 명령 | 하는 일 | 장 |
|---|---|---|---|
| 이미지 | `docker pull <이미지>` | 받기 | 2 |
| | `docker images` | 목록 | 2 |
| | `docker rmi <이미지>` | 지우기 | 2 |
| | `docker build -t 이름:태그 .` | Dockerfile 로 만들기 | 4 |
| 실행 | `docker run -d -p 바깥:안 --name 이름 <이미지>` | 백그라운드 실행 | 2 |
| | `docker run -it --rm <이미지> bash` | 대화형으로 잠깐 | 2 |
| | `-e 키=값` / `-v 바깥:안` | 환경 변수 / 폴더·볼륨 연결 | 2, 3 |
| 관리 | `docker ps` / `docker ps -a` | 실행 중 / 전체 목록 | 2 |
| | `docker stop` / `start` / `restart` | 멈추기 / 켜기 / 껐다 켜기 | 2 |
| | `docker rm [-f] <이름>` | 지우기 | 2 |
| 확인 | `docker logs [-f] <이름>` | 로그 | 2 |
| | `docker exec -it <이름> bash` | 안으로 들어가기 | 2 |
| 볼륨 | `docker volume ls` / `rm` | 목록 / 지우기 | 3 |
| Compose | `docker compose up -d` | 모두 띄우기 | 5 |
| | `docker compose up -d --build` | 다시 빌드하고 띄우기 | 5 |
| | `docker compose ps` / `logs` | 상태 / 로그 | 5 |
| | `docker compose down [-v]` | 끄고 지우기 (`-v`: 볼륨까지) | 5 |

## Dockerfile 뼈대

```dockerfile
FROM python:3.13-slim                        # 바탕 이미지
WORKDIR /app                                 # 작업 폴더
COPY requirements.txt .                      # 라이브러리 목록 먼저
RUN pip install --no-cache-dir -r requirements.txt
COPY . .                                     # 소스는 나중에 (캐시 활용)
EXPOSE 5000                                  # 쓰는 포트 메모
CMD ["python", "app.py"]                     # 시작 명령
```

## compose.yaml 뼈대

```yaml
services:
  web:
    build: .
    ports:
      - "8000:5000"
    environment:
      DB_HOST: db
    depends_on:
      - db
  db:
    image: postgres:18
    environment:
      POSTGRES_PASSWORD: secret
    volumes:
      - pgdata:/var/lib/postgresql

volumes:
  pgdata:
```
