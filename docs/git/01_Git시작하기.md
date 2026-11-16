# 1장. Git 시작하기

## 학습 목표

- 버전 관리가 왜 필요한지 설명할 수 있다.
- Git 과 GitHub 의 차이를 말할 수 있다.
- Git 을 설치하고 처음 한 번 해야 하는 설정을 마친다.

## 1-1. 버전 관리란?

보고서를 쓰다가 "혹시 모르니까" 파일을 복사해 둔 경험이 있을 것이다. 그러다 보면 폴더가 금방 이렇게 된다.

![Git 이 없을 때와 있을 때](../images/git_why.png)

파일을 복사하는 방식에는 문제가 많다.

- **무엇이 바뀌었는지** 알려면 두 파일을 눈으로 비교해야 한다.
- **누가, 왜** 고쳤는지 기록이 없다.
- 여러 사람이 같은 파일을 고치면 **누구 것이 최신인지** 알 수 없다.

**버전 관리(Version Control)** 는 파일은 하나만 두고, 바뀔 때마다 **"언제·누가·무엇을·왜"** 를 기록으로 남기는 방법이다. 기록이 남아 있으므로 원하는 시점으로 언제든 돌아갈 수 있다. 이 기록 하나하나를 Git 에서는 **커밋(commit)** 이라고 부른다.

> **비유** 게임의 **세이브 포인트**를 떠올리면 쉽다. 보스 앞에서 저장해 두면, 져도 그 지점부터 다시 할 수 있다. 커밋은 코드의 세이브 포인트다.

## 1-2. Git 과 GitHub 는 다르다

처음 배우는 사람이 가장 많이 헷갈리는 부분이다.

![Git 과 GitHub](../images/git_vs_github.png)

| 구분 | Git | GitHub |
|---|---|---|
| 정체 | 내 컴퓨터에 설치하는 **프로그램** | 인터넷에 있는 **웹 서비스** |
| 하는 일 | 기록 남기기, 되돌리기, 브랜치 | 저장소 보관(백업), 공유, 협업 |
| 인터넷 | 없어도 동작한다 | 필요하다 |
| 비슷한 것 | — | GitLab, Bitbucket |

Git 만 있어도 혼자서 버전 관리를 할 수 있다. GitHub 는 그 기록을 **인터넷에 올려서 백업하고 다른 사람과 나누는 곳**이다. 1부의 2~4장은 Git 만, 5장에서 GitHub 를 함께 쓴다.

## 1-3. Git 설치하기

1. https://git-scm.com 에 접속해 **Download for Windows** 를 누른다.
2. 내려받은 설치 파일을 실행한다. 대부분 **기본값(Next)** 그대로 두면 된다.
3. 다만 아래 화면은 바꾸는 것을 권장한다.
   - **Choosing the default editor** → `Use Visual Studio Code as Git's default editor`
   - **Adjusting the name of the initial branch** → `Override the default branch name` 을 고르고 `main` 입력
4. 설치가 끝나면 **PowerShell 을 새로 열고** 설치를 확인한다.

**[PS]**

```powershell
git --version
```

```text
git version 2.56.0.windows.2
```

> 버전 숫자는 달라도 괜찮다. `git` 을 찾을 수 없다는 오류가 나오면 PowerShell(또는 VS Code)을 **완전히 닫았다가 다시 연다.** 설치 직후에는 새 창에서만 명령을 찾을 수 있다.

## 1-4. 처음 한 번 하는 설정 (git config)

Git 은 커밋할 때마다 **"누가"** 만들었는지 기록한다. 그래서 이름과 이메일을 먼저 알려 줘야 한다. 이 설정은 **컴퓨터마다 한 번만** 하면 된다.

**[PS]**

```powershell
# 1) 커밋에 남을 이름과 이메일 (GitHub 가입 이메일과 같게 하면 좋다)
git config --global user.name "홍길동"
git config --global user.email "hong@example.com"

# 2) 새 저장소의 기본 브랜치 이름을 main 으로
git config --global init.defaultBranch main

# 3) git pull 할 때 기본 동작을 '병합(merge)'으로 (5장에서 설명)
git config --global pull.rebase false

# 4) 한글 파일 이름이 \354\225\210... 처럼 깨져 보이지 않게
git config --global core.quotepath false
```

설정이 잘 들어갔는지 확인한다.

**[PS]**

```powershell
git config --global --list
```

```text
user.name=홍길동
user.email=hong@example.com
init.defaultbranch=main
pull.rebase=false
core.quotepath=false
```

| 옵션 | 뜻 |
|---|---|
| `--global` | 이 컴퓨터의 **모든 저장소**에 적용한다. 빼면 지금 저장소에만 적용된다. |
| `user.name` / `user.email` | 커밋 작성자 정보. 비밀번호가 아니다. |
| `init.defaultBranch main` | Windows 용 Git 은 기본값이 `master` 라서 `main` 으로 맞춘다. |

> **알아 두기** `user.email` 은 GitHub 에 공개된다. 이메일을 숨기고 싶다면 GitHub 설정(Settings → Emails)에 나오는 `숫자+아이디@users.noreply.github.com` 주소를 쓰면 된다.

## 1-5. 터미널 기초 (처음이라면)

Git 과 Docker 는 대부분 **터미널(명령 창)** 에서 쓴다. 이 교안은 Windows 의 **PowerShell**, 또는 VS Code 의 터미널(메뉴 **터미널 → 새 터미널**)을 쓴다. 자주 쓰는 명령 몇 개만 알면 충분하다.

| 명령 | 뜻 | 예 |
|---|---|---|
| `pwd` | 지금 있는 폴더 보기 | `pwd` |
| `ls` | 폴더 안의 파일 목록 | `ls` |
| `cd <폴더>` | 폴더로 들어가기 | `cd my-diary` |
| `cd ..` | 한 단계 위 폴더로 | `cd ..` |
| `mkdir <폴더>` | 새 폴더 만들기 | `mkdir my-diary` |
| `code .` | 지금 폴더를 VS Code 로 열기 | `code .` |
| `cls` | 화면 지우기 | `cls` |

> **팁** 파일이나 폴더 이름을 몇 글자 치고 **Tab** 키를 누르면 나머지가 자동으로 채워진다. 위쪽 화살표(↑)를 누르면 방금 친 명령이 다시 나온다.

## 정리

- 버전 관리 = 파일 하나 + 바뀔 때마다 남기는 기록(커밋)
- Git 은 내 PC 의 프로그램, GitHub 는 기록을 올려 두는 웹 서비스
- 설치 후 `user.name`, `user.email`, `init.defaultBranch main` 을 꼭 설정한다

## 확인 문제

1. Git 과 GitHub 의 차이를 한 문장씩 써 보자.
2. `git config` 에서 `--global` 을 붙이면 어떤 차이가 있는가?
3. 커밋에 기록되는 정보 네 가지(언제·누가·무엇을·왜) 중 `git config` 로 설정하는 것은 무엇인가?
