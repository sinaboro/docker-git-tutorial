# 6장. 종합 실습: Git 과 Docker 함께 쓰기

> 이 장은 **Git** 을 함께 쓴다. `git add`, `commit`, `push`, 브랜치, Pull Request 가 처음이라면 **Git 교안** 2~5장을 먼저 보고 오자.

## 학습 목표

- Git 은 **코드**를, Docker 는 **실행 환경**을 공유한다는 것을 실습으로 확인한다.
- 프로젝트를 GitHub 에 올리고, 다른 폴더(=다른 사람의 PC)에서 clone 해 똑같이 실행한다.
- 브랜치 → 수정 → Docker 로 확인 → 커밋 → PR → 병합의 전체 흐름을 한 번 따라 한다.

## 6-1. 큰 그림

![Git 과 Docker 를 함께 쓰는 흐름](../images/final_workflow.png)

Docker 를 쓰지 않는 프로젝트라면, 저장소를 clone 한 팀원은 README 를 보며 파이썬을 깔고, 라이브러리를 깔고, Redis 를 깔고… 한참을 씨름해야 한다. **Dockerfile 과 compose.yaml 을 저장소에 함께 넣어 두면** 팀원은 단 두 줄이면 된다.

```powershell
git clone <저장소 주소>
docker compose up -d
```

## 6-2. 프로젝트를 저장소로 만들기

5장의 방문자 카운터를 나만의 프로젝트로 독립시킨다.

> **시작하기 전에** 5장의 카운터가 아직 켜져 있으면 포트 8000 이 겹친다. `C:\study\docker-git-tutorial\examples\05_compose` 에서 `docker compose down -v` 를 먼저 해 둔다. 또 Git 을 처음 쓴다면 Git 교안 1장의 `git config` 설정(이름·이메일·`init.defaultBranch main`·`core.editor`)을 먼저 한다.

**① 실습 파일을 새 폴더로 복사하고 VS Code 로 연다.**

**[PS]**

```powershell
cd C:\study
Copy-Item -Recurse docker-git-tutorial\examples\05_compose counter-app
cd counter-app
code .
```

새로 열린 VS Code 창에서 **터미널 → 새 터미널** 을 열고, 프롬프트가 `PS C:\study\counter-app>` 인지 확인한다. 이 절의 명령은 모두 여기서 친다.

**② Git 저장소로 만든다.**

**[PS]**

```powershell
git init
```

**③ `.gitignore` 를 만든다.** VS Code 탐색기에서 새 파일 `.gitignore` 를 만들고 아래 내용을 저장한다. 파이썬 캐시와 비밀 정보는 올리지 않는다.

```gitignore
__pycache__/
*.pyc
.env
```

**④ 모두 add 하고 확인한다.**

**[PS]**

```powershell
git add .
git status --short
```

```text
A  .dockerignore
A  .gitignore
A  Dockerfile
A  app.py
A  compose.yaml
A  requirements.txt
```

소스 코드와 함께 **Dockerfile, compose.yaml** 이 저장소에 들어간다는 점이 핵심이다.

**⑤ 첫 커밋을 한다.**

**[PS]**

```powershell
git commit -m "방문자 카운터 첫 버전"
```

## 6-3. GitHub 에 올리기

1. 브라우저에서 GitHub 에 로그인하고 오른쪽 위 **+ → New repository**.
2. Repository name 에 `counter-app`, **Add a README file 은 체크하지 않고** **Create repository**.
3. 터미널에서 연결하고 올린다. `<아이디>` 는 내 GitHub 아이디로 바꾼다.

**[PS]**

```powershell
git remote add origin https://github.com/<아이디>/counter-app.git
git push -u origin main
```

GitHub 저장소 페이지를 새로 고쳐서 파일 6개(`.gitignore`, `.dockerignore` 포함)가 올라왔는지 확인한다.

## 6-4. 다른 PC 에서 실행하기 (팀원 역할)

팀원의 PC 라고 생각하고, **다른 폴더**에 clone 한다. 이 절에서는 **`C:\study\counter-app-team` 폴더 = 팀원 PC** 로 정한다. (짝과 함께 한다면 서로의 저장소를 clone 해 보자)

**[PS]**

```powershell
cd C:\study
git clone https://github.com/<아이디>/counter-app.git counter-app-team
cd counter-app-team
docker compose up -d
```

> 폴더 이름을 `counter-app-team` 으로 달리한 데는 이유가 있다. Compose 는 **폴더 이름을 프로젝트 이름**으로 쓰기 때문에, 두 폴더 이름이 같으면 서로 다른 폴더인데도 같은 컨테이너·볼륨을 가리켜 헷갈린다.

http://localhost:8000 이 열리면 성공이다. 이 폴더에서는 파이썬 설치도, 라이브러리 설치도 하지 않았다. **코드는 Git 이, 실행 환경은 Docker 가 옮겨 온 것이다.**

확인했으면 끈다. (원래 폴더에서 8000 번 포트를 다시 써야 하므로)

**[PS]**

```powershell
docker compose down
```

## 6-5. 기능 추가하기: 브랜치에서 작업

원래 폴더(`C:\study\counter-app`)로 돌아가 새 기능을 브랜치에서 만든다. **방문자 수를 0 으로 되돌리는 `/reset` 주소**를 추가해 보자.

**[PS]**

```powershell
cd C:\study\counter-app
git switch -c feature/reset
```

VS Code 에서 `app.py` 를 열고, **파일 전체를 아래 내용으로 바꾼다.** (새로 들어간 부분은 `# ---- 새 기능` 주석 아래의 `reset()` 함수다. 들여쓰기 빈칸까지 그대로 맞춰야 하므로 통째로 복사해 붙여 넣는 것이 안전하다)

```python
# 방문자 수를 세는 웹 앱 (Flask + Redis) + 초기화 기능
import os

from flask import Flask
from redis import Redis

app = Flask(__name__)

# 호스트 이름 "redis" 는 compose.yaml 의 서비스 이름이다.
redis = Redis(host=os.environ.get("REDIS_HOST", "redis"), port=6379)


@app.route("/")
def index():
    # incr: 값을 1 늘리고 늘어난 값을 돌려준다. (키가 없으면 0 에서 시작)
    count = redis.incr("hits")
    return f"<h1>방문자 카운터</h1><p>이 페이지는 {count}번 열렸습니다.</p>"


# ---- 새 기능: /reset 주소로 방문자 수를 0 으로 되돌린다
@app.route("/reset")
def reset():
    redis.set("hits", 0)
    return "<p>방문자 수를 0 으로 되돌렸습니다.</p>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

**Docker 로 확인한다.** 소스를 고쳤으므로 `--build` 를 붙인다.

**[PS]**

```powershell
docker compose up -d --build
```

1. http://localhost:8000 을 몇 번 열어 숫자를 올린다.
2. http://localhost:8000/reset 을 연다 → `방문자 수를 0 으로 되돌렸습니다.`
3. 다시 http://localhost:8000 을 열면 **1번** 부터 시작한다.

> `/reset` 이 `Not Found` 라면 `--build` 를 빠뜨렸거나 파일을 저장하지 않은 것이다. `Internal Server Error` 라면 `docker compose logs web` 으로 파이썬 오류(대개 들여쓰기·오타)를 확인한다.

잘 동작하면 커밋하고 브랜치를 올린다.

**[PS]**

```powershell
git add app.py
git commit -m "방문자 수 초기화(/reset) 추가"
git push -u origin feature/reset
docker compose down
```

## 6-6. Pull Request 와 병합

1. 브라우저에서 GitHub 의 `counter-app` 저장소 페이지를 새로 고치고 **Compare & pull request** 를 누른다.
2. 제목: `방문자 수 초기화 기능`. 설명 칸에 **무엇을 바꿨는지, 어떻게 확인했는지**를 쓴다. 예:

```markdown
## 변경 내용
- /reset 주소로 방문자 수를 0 으로 되돌린다

## 확인 방법
1. docker compose up -d --build
2. http://localhost:8000 을 몇 번 연다
3. http://localhost:8000/reset 을 연 뒤 첫 페이지가 1번부터 시작하는지 본다
```

3. **Create pull request** → **Files changed** 탭에서 바뀐 줄 확인 (짝이 있다면 리뷰를 받는다) → **Merge pull request** → **Confirm merge** → **Delete branch**

## 6-7. 모두 최신으로 맞추기

**내 PC**(`C:\study\counter-app`)에서: GitHub 에서 병합된 main 을 받고, 다 쓴 브랜치를 지운다.

**[PS]**

```powershell
cd C:\study\counter-app
git switch main
git pull
git branch -d feature/reset
```

**팀원 PC**(`C:\study\counter-app-team`)에서도 받아서 다시 띄운다.

**[PS]**

```powershell
cd C:\study\counter-app-team
git pull
docker compose up -d --build
```

http://localhost:8000/reset 을 열어 보면 팀원 PC 에서도 `/reset` 이 동작한다. 기록을 그래프로 보면 지금까지의 흐름이 한눈에 보인다.

**[PS]**

```powershell
git log --oneline --graph
```

## 6-8. 실습 정리

| 단계 | Git | Docker |
|---|---|---|
| 프로젝트 시작 | `git init`, `.gitignore`, 첫 커밋 | Dockerfile, compose.yaml 작성 |
| 공유 | `git push` | (설정 파일이 저장소에 함께 올라감) |
| 팀원 합류 | `git clone` | `docker compose up -d` |
| 기능 개발 | `git switch -c feature/...` | `docker compose up -d --build` 로 확인 |
| 리뷰·병합 | push → Pull Request → Merge | — |
| 최신화 | `git pull` | `docker compose up -d --build` |

**[PS]**

```powershell
docker compose down -v      # 실습이 끝나면 counter-app, counter-app-team 두 폴더에서 각각 실행해 정리
```

## 이 과정을 마치며

- **Git**: `status → add → commit → push` 를 손에 익히고, 브랜치에서 작업하는 습관을 들이자.
- **Docker**: `run, ps, logs, exec, rm` 과 `compose up / down` 이면 일상 업무의 대부분이 해결된다.
- 막히면 **`git status`, `docker ps -a`, `docker logs`** 부터 친다. 답의 절반은 출력에 있다.
- 가끔 쓰는 명령은 **부록 A**, 오류는 **부록 C** 에서 찾아보자.
