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

**[PS]**

```powershell
# 1) 실습 파일을 새 폴더로 복사
cd ~\Desktop
Copy-Item -Recurse docker-git-tutorial\examples\05_compose counter-app
cd counter-app

# 2) Git 저장소로 만들기
git init
```

`.gitignore` 를 만든다. 파이썬 캐시와 비밀 정보는 올리지 않는다.

```gitignore
__pycache__/
*.pyc
.env
```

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

**[PS]**

```powershell
git commit -m "방문자 카운터 첫 버전"
```

## 6-3. GitHub 에 올리기

GitHub 에서 빈 저장소 `counter-app` 을 만들고(README 체크 해제), Git 교안 5장처럼 연결해서 올린다.

**[PS]**

```powershell
git remote add origin https://github.com/<아이디>/counter-app.git
git push -u origin main
```

GitHub 저장소 페이지에서 파일들이 올라왔는지 확인한다.

## 6-4. 다른 PC 에서 실행하기 (팀원 역할)

팀원의 PC 라고 생각하고, **완전히 다른 폴더**에 clone 한다. (짝과 함께 한다면 서로의 저장소를 clone 해 보자)

**[PS]**

```powershell
cd ~\Documents
git clone https://github.com/<아이디>/counter-app.git
cd counter-app
docker compose up -d
```

http://localhost:8000 이 열리면 성공이다. 이 PC 에는 파이썬도 Redis 도 설치하지 않았다. **코드는 Git 이, 실행 환경은 Docker 가 옮겨 온 것이다.**

**[PS]**

```powershell
docker compose down       # 확인했으면 끈다 (포트 8000 을 비워 둔다)
```

## 6-5. 기능 추가하기: 브랜치에서 작업

원래 폴더(`~\Desktop\counter-app`)로 돌아가 새 기능을 브랜치에서 만든다. **방문자 수를 0 으로 되돌리는 `/reset` 주소**를 추가해 보자.

**[PS]**

```powershell
cd ~\Desktop\counter-app
git switch -c feature/reset
```

`app.py` 의 `index()` 함수 아래에 다음을 추가한다.

```python
@app.route("/reset")
def reset():
    # hits 키를 0 으로 되돌린다
    redis.set("hits", 0)
    return "<p>방문자 수를 0 으로 되돌렸습니다.</p>"
```

**Docker 로 확인한다.** 소스를 고쳤으므로 `--build` 를 붙인다.

**[PS]**

```powershell
docker compose up -d --build
```

http://localhost:8000 을 몇 번 열어 숫자를 올린 뒤 http://localhost:8000/reset 을 열고, 다시 첫 페이지를 열면 **1번** 부터 시작한다. 잘 동작하면 커밋하고 브랜치를 올린다.

**[PS]**

```powershell
git add app.py
git commit -m "방문자 수 초기화(/reset) 추가"
git push -u origin feature/reset
docker compose down
```

## 6-6. Pull Request 와 병합

1. GitHub 저장소 페이지에서 **Compare & pull request** 를 누른다.
2. 제목: `방문자 수 초기화 기능`, 설명에 **무엇을 바꿨는지, 어떻게 확인했는지**를 쓴다.

```markdown
## 변경 내용
- /reset 주소로 방문자 수를 0 으로 되돌린다

## 확인 방법
1. docker compose up -d --build
2. http://localhost:8000 을 몇 번 연다
3. http://localhost:8000/reset 을 연 뒤 첫 페이지가 1번부터 시작하는지 본다
```

3. **Create pull request** → (짝이 있다면 리뷰를 받는다) → **Merge pull request** → **Delete branch**

## 6-7. 모두 최신으로 맞추기

**내 PC** 에서:

**[PS]**

```powershell
git switch main
git pull
git branch -d feature/reset
```

**팀원 PC**(`~\Documents\counter-app`)에서도 받아서 다시 띄운다.

**[PS]**

```powershell
cd ~\Documents\counter-app
git pull
docker compose up -d --build
```

팀원 PC 에서도 `/reset` 이 동작한다. 기록을 그래프로 보면 지금까지의 흐름이 한눈에 보인다.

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
docker compose down -v      # 실습이 끝나면 두 폴더 모두에서 정리
```

## 이 과정을 마치며

- **Git**: `status → add → commit → push` 를 손에 익히고, 브랜치에서 작업하는 습관을 들이자.
- **Docker**: `run, ps, logs, exec, rm` 과 `compose up / down` 이면 일상 업무의 대부분이 해결된다.
- 막히면 **`git status`, `docker ps -a`, `docker logs`** 부터 친다. 답의 절반은 출력에 있다.
- 가끔 쓰는 명령은 **부록 A**, 오류는 **부록 C** 에서 찾아보자.
