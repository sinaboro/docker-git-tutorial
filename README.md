# Git · Docker 입문 교안

Git 과 Docker 를 **처음 배우는 사람**을 위한 수업 자료입니다. 두 과목을 **따로 된 교안 두 권**으로 나누었습니다.

| 교안 | 내용 | PDF | 원고 |
|---|---|---|---|
| **Git 입문** (8시간, 5장) | 버전 관리 개념 · 커밋 · 되돌리기 · 브랜치와 병합 · GitHub 와 Pull Request | [Git_입문_학습교안.pdf](docs/Git_입문_학습교안.pdf) | [docs/git/](docs/git/) |
| **Docker 입문** (8시간, 6장) | 컨테이너 개념 · 이미지와 컨테이너 · 볼륨 · Dockerfile · Compose · Git 과 함께 쓰기 | [Docker_입문_학습교안.pdf](docs/Docker_입문_학습교안.pdf) | [docs/docker/](docs/docker/) |

- 현장에서 **자주 쓰는 명령은 본문**에서 개념과 함께 자세히 설명하고, 가끔 쓰는 명령은 각 교안의 **부록 A(기타 명령어)** 에 모았습니다.
- 개념은 **그림**으로 먼저 보여 줍니다 (`docs/images/`, 개념 그림 27장 + 실제 화면 캡처 21장).
- VS Code·Docker Desktop·GitHub·브라우저의 **실제 화면**에 눌러야 할 곳을 분홍 상자로 표시했습니다 (`scr_*.png`, 개인 정보는 가림).
- 교안의 명령 결과는 모두 실제로 실행해서 얻은 것입니다.
- 각 교안의 부록: A 기타 명령어 · B 명령어 한눈에 보기 · C 자주 만나는 오류와 해결 · D 용어 풀이 · E 확인 문제 풀이
- 실습은 모두 `C:\study` 폴더에서 하며, 강사 없이 교안만 보고 따라 할 수 있도록 단계마다 명령과 화면을 적었습니다.

## 교안 목차

### Git 입문

| 장 | 주제 |
|---|---|
| [1장](docs/git/01_Git시작하기.md) | Git 시작하기 — 버전 관리, Git 과 GitHub, 설치, `git config` |
| [2장](docs/git/02_첫저장소와커밋.md) | 첫 저장소와 커밋 — 세 영역, `init` `status` `add` `commit` `log`, `.gitignore` |
| [3장](docs/git/03_변경확인과되돌리기.md) | 변경 확인과 되돌리기 — `diff` `restore` `commit --amend` `revert` `reset` |
| [4장](docs/git/04_브랜치와병합.md) | 브랜치와 병합 — `branch` `switch` `merge`, 충돌 해결 |
| [5장](docs/git/05_GitHub와원격저장소.md) | GitHub 와 원격 저장소 — `clone` `push` `pull` `fetch`, Pull Request |
| [부록](docs/git/A_기타명령어.md) | 기타 명령어(stash, tag, reflog, cherry-pick, rebase ...) · 요약 · 오류 · 용어 · 문제 풀이 |

### Docker 입문

| 장 | 주제 |
|---|---|
| [1장](docs/docker/01_Docker시작하기.md) | Docker 시작하기 — 왜 필요한가, VM 과 컨테이너, 이미지와 컨테이너, 설치 |
| [2장](docs/docker/02_이미지와컨테이너.md) | 이미지와 컨테이너 — `pull` `run`(-d -p --name -e --rm -it) `ps` `stop` `rm` `logs` `exec` |
| [3장](docs/docker/03_데이터지키기.md) | 데이터 지키기 — 바인드 마운트와 볼륨 |
| [4장](docs/docker/04_Dockerfile.md) | Dockerfile 로 나만의 이미지 — `build`, 레이어와 캐시 |
| [5장](docs/docker/05_DockerCompose.md) | Docker Compose — `compose.yaml`, `up` `ps` `logs` `down` |
| [6장](docs/docker/06_Git과함께쓰기.md) | 종합 실습 — Git 과 Docker 로 협업하기 |
| [부록](docs/docker/A_기타명령어.md) | 기타 명령어(inspect, cp, network, push, prune ...) · 요약 · 오류 · 용어 · 문제 풀이 |

## 실습 파일

```text
examples/
├── 02_nginx/html/index.html     Docker 2~3장: nginx 와 바인드 마운트
├── 04_flask/                    Docker 4장: Dockerfile 로 Flask 앱 이미지 만들기
└── 05_compose/                  Docker 5~6장: Flask + Redis 방문자 카운터 (compose.yaml)
```

```bash
git clone https://github.com/sinaboro/docker-git-tutorial.git
cd docker-git-tutorial/examples/05_compose
docker compose up -d        # http://localhost:8000
```

## 교안 PDF 다시 만들기 (강사용)

원고는 `docs/git/*.md`, `docs/docker/*.md` 입니다. 원고를 고친 뒤 다시 빌드합니다.

```bash
pip install reportlab matplotlib
python tools/make_figures.py          # 개념 그림 → docs/images/ (D2CODING_DIR 에 D2Coding 글꼴 폴더)
python tools/annotate.py              # 화면 캡처(tools/annot_base, 저장소 밖) → 가림·분홍 상자 → docs/images/scr_*.png
python tools/build_guide.py           # 두 권 모두 (git 또는 docker 만 지정 가능)
```

- 글꼴: 맑은 고딕(Windows 기본) + [D2Coding](https://github.com/naver/d2codingfont) (환경 변수 `D2CODING_DIR` 또는 `tools/fonts/` 에 둔다)
- 원고의 `<!-- file: examples/... -->` 바로 아래 코드 상자는 빌드할 때 실제 예제 파일 내용으로 자동 갱신됩니다.

강사: 김대철
