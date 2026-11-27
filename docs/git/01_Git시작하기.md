# 1장. Git 시작하기

## 학습 목표

- 버전 관리가 왜 필요한지 설명할 수 있다.
- Git 과 GitHub 의 차이를 말할 수 있다.
- VS Code 와 Git 을 설치하고, VS Code 터미널에서 명령을 칠 수 있다.
- Git 을 쓰기 전에 처음 한 번 해야 하는 설정을 마친다.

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

Git 만 있어도 혼자서 버전 관리를 할 수 있다. GitHub 는 그 기록을 **인터넷에 올려서 백업하고 다른 사람과 나누는 곳**이다. 이 교안의 2~4장은 Git 만, 5장에서 GitHub 를 함께 쓴다.

## 1-3. VS Code 설치하기

**VS Code**(Visual Studio Code)는 무료 코드 편집기다. 이 교안에서는 파일을 만들고 고칠 때, 그리고 명령을 칠 때(터미널) 모두 VS Code 를 쓴다. **Git 보다 먼저 설치**해야 Git 설치 화면에서 VS Code 를 편집기로 고를 수 있다.

1. https://code.visualstudio.com 에 접속해 **Download for Windows** 를 누른다.
2. 내려받은 설치 파일을 실행한다. 약관에 동의하고 **다음**을 누른다.
3. **추가 작업 선택** 화면에서 아래 항목이 **모두 체크**되어 있는지 확인한다.
   - **PATH에 추가(다시 시작한 후 사용 가능)** ← 꼭 체크! 이것이 있어야 터미널에서 `code` 명령을 쓸 수 있다
   - "Code(으)로 열기" 작업을 Windows 탐색기 파일/디렉터리 상황에 맞는 메뉴에 추가 (있으면 편하다)
4. **설치** → **마침**.
5. VS Code 를 처음 열면 오른쪽 아래에 **"한국어 언어 팩을 설치하시겠습니까?"** 알림이 뜰 수 있다. 원하면 설치하고 다시 시작한다. (이 교안의 메뉴 이름은 한국어 기준이다)

## 1-4. Git 설치하기

1. https://git-scm.com 에 접속해 **Download for Windows** → **Click here to download** 를 누른다.
2. 내려받은 설치 파일을 실행한다. 화면이 많지만 **대부분 기본값 그대로 Next** 를 누르면 된다.
3. 다만 아래 **두 화면만** 바꾼다.

| 설치 화면 제목 | 고를 것 |
|---|---|
| **Choosing the default editor used by Git** | 목록을 열어 `Use Visual Studio Code as Git's default editor` 선택 |
| **Adjusting the name of the initial branch in new repositories** | `Override the default branch name for new repositories` 를 고르고 칸에 `main` |

4. 마지막 화면에서 **Install** → **Finish**.

> 편집기 화면을 그냥 지나쳤어도 괜찮다. 1-6 의 설정 명령에서 다시 맞춘다.

## 1-5. 터미널 열기

Git 과 Docker 는 대부분 **터미널**(명령을 글자로 입력하는 창)에서 쓴다. 이 교안은 **VS Code 안의 터미널**을 쓰는 것을 권장한다. 파일과 터미널을 한 화면에서 볼 수 있기 때문이다.

**VS Code 터미널 여는 법**

1. VS Code 를 실행한다. (Git·VS Code 를 설치한 뒤에는 **VS Code 를 한 번 껐다가 다시** 켠다. 그래야 새로 설치한 `git` 명령을 찾는다)
2. 위쪽 메뉴에서 **터미널 → 새 터미널** (단축키 ``Ctrl+` `` : 숫자 1 왼쪽의 ` 키). 한국어 언어 팩을 설치하지 않아 VS Code 가 **영어**로 보이면 같은 메뉴가 **Terminal → New Terminal** 이다.
3. 아래쪽에 창이 열리고 `PS C:\Users\이름>` 같은 글자가 보인다. 이것을 **프롬프트**라고 부르며, `PS` 는 PowerShell 이라는 뜻이다. 이 뒤에 명령을 치고 Enter 를 누른다.

![VS Code 위쪽 메뉴의 Terminal(터미널) → New Terminal(새 터미널). 그림은 영어 화면이다](../images/scr_vs_terminal_menu.png)

![아래쪽에 열린 터미널. 프롬프트가 PS 로 시작하면 PowerShell 이다. 오른쪽 목록은 지금 열려 있는 터미널들](../images/scr_vs_terminal_ps.png)

그림은 2장에서 `my-diary` 폴더를 연 뒤에 찍은 것이라 프롬프트가 `PS C:\study\my-diary>` 다. 지금은 `PS C:\Users\내이름>` 처럼 보이면 된다. 프롬프트 뒤의 회색 글자(`Type copilot ...`)는 VS Code 가 보여 주는 안내일 뿐이니 무시하고 명령을 치면 사라진다.

> 오른쪽 위의 터미널 종류가 `powershell` 인지 확인한다. 다른 것(`cmd`, `bash`)이면 터미널 창 오른쪽 위 **+ 옆의 ▼ 단추 → PowerShell** 을 고른다. 시작 메뉴에서 **"PowerShell"** 을 검색해 따로 열어도 된다.

![터미널이 cmd 로 열렸을 때: + 옆의 ▼ → PowerShell 을 고른다](../images/scr_vs_terminal_profile.png)

그림처럼 프롬프트가 `PS` 없이 `C:\study\my-diary>` 로만 보이면 **명령 프롬프트(cmd)** 가 열린 것이다. 이 교안의 명령은 PowerShell 기준이므로 ▼ 를 눌러 **PowerShell** 을 고른다. 목록 맨 아래 **Select Default Profile**(기본 프로필 선택)에서 PowerShell 을 고르면 다음부터는 처음부터 PowerShell 로 열린다.

설치가 잘 되었는지 확인한다.

**[PS]**

```powershell
git --version
code --version
```

```text
git version 2.56.0.windows.2
1.146.0
...
```

> 버전 숫자는 달라도 괜찮다. `'git' 용어가 cmdlet, 함수, 스크립트 파일 또는 실행할 수 있는 프로그램 이름으로 인식되지 않습니다` 오류가 나오면 VS Code(또는 PowerShell)를 **완전히 닫았다가 다시 연다.** 그래도 안 되면 PC 를 다시 시작한다.

### 꼭 알아야 할 터미널 명령

| 명령 | 뜻 | 예 |
|---|---|---|
| `pwd` | 지금 있는 폴더 보기 | `pwd` |
| `ls` | 폴더 안의 파일 목록 | `ls` |
| `cd <폴더>` | 폴더로 들어가기 | `cd my-diary` |
| `cd ..` | 한 단계 위 폴더로 | `cd ..` |
| `mkdir <폴더>` | 새 폴더 만들기 | `mkdir my-diary` |
| `code .` | 지금 폴더를 VS Code 로 열기 (`.` 은 "지금 폴더") | `code .` |
| `cls` | 화면 지우기 | `cls` |

> **팁** 파일이나 폴더 이름을 몇 글자 치고 **Tab** 키를 누르면 나머지가 자동으로 채워진다. 위쪽 화살표(↑)를 누르면 방금 친 명령이 다시 나온다. 터미널에 붙여 넣기는 **Ctrl+V** (또는 마우스 오른쪽 클릭).

> **명령이 끝나지 않을 때** 프롬프트(`PS ...>`)가 다시 나오지 않고 멈춰 있으면, 명령이 무언가를 기다리고 있는 것이다. 화면 아래 `:` 가 보이면 **q** 를 누르고, 그 밖의 경우는 **Ctrl+C** 를 누르면 멈춘다.

## 1-6. 처음 한 번 하는 설정 (git config)

Git 은 커밋할 때마다 **"누가"** 만들었는지 기록한다. 그래서 이름과 이메일을 먼저 알려 줘야 한다. 이 설정은 **컴퓨터마다 한 번만** 하면 된다. 아래 명령을 한 줄씩 입력한다. 이름과 이메일은 **내 것으로** 바꾼다.

**[PS]**

```powershell
# 1) 커밋에 남을 이름과 이메일 (GitHub 에 가입할 이메일과 같게 하면 좋다)
git config --global user.name "홍길동"
git config --global user.email "hong@example.com"

# 2) 새 저장소의 기본 브랜치 이름을 main 으로
git config --global init.defaultBranch main

# 3) 커밋 메시지 등을 쓸 편집기를 VS Code 로 (--wait: 편집기 탭을 닫을 때까지 기다린다)
git config --global core.editor "code --wait"

# 4) git pull 할 때 기본 동작을 '병합(merge)'으로 (5장에서 설명)
git config --global pull.rebase false

# 5) 한글 파일 이름이 \354\225\210... 처럼 깨져 보이지 않게
git config --global core.quotepath false
```

명령을 쳐도 아무 글자도 나오지 않는다. **아무 말이 없으면 성공**이다. 설정이 잘 들어갔는지 확인한다.

**[PS]**

```powershell
git config --global --list
```

```text
user.name=홍길동
user.email=hong@example.com
init.defaultbranch=main
core.editor=code --wait
pull.rebase=false
core.quotepath=false
```

| 옵션 | 뜻 |
|---|---|
| `--global` | 이 컴퓨터의 **모든 저장소**에 적용한다. 빼면 지금 저장소에만 적용된다. |
| `user.name` / `user.email` | 커밋 작성자 정보. 비밀번호가 아니다. 이름은 한글도 된다. |
| `init.defaultBranch main` | Windows 용 Git 은 기본값이 `master` 라서 `main` 으로 맞춘다. |
| `core.editor "code --wait"` | Git 이 메시지를 물어볼 때 VS Code 를 연다. (설정하지 않으면 다루기 어려운 Vim 편집기가 열린다) |

> **오타를 냈다면?** 같은 명령을 올바른 값으로 다시 치면 덮어쓴다. 예: `git config --global user.name "김철수"`

> **알아 두기** `user.email` 은 GitHub 에 공개된다. 이메일을 숨기고 싶다면, 5장에서 GitHub 에 가입한 뒤 GitHub 설정(**Settings → Emails**)에 나오는 `숫자+아이디@users.noreply.github.com` 주소로 다시 설정하면 된다.

## 정리

- 버전 관리 = 파일 하나 + 바뀔 때마다 남기는 기록(커밋)
- Git 은 내 PC 의 프로그램, GitHub 는 기록을 올려 두는 웹 서비스
- 설치 후 `user.name`, `user.email`, `init.defaultBranch main`, `core.editor` 를 꼭 설정한다
- 명령은 VS Code 터미널(**터미널 → 새 터미널**)에서 친다

## 확인 문제

1. Git 과 GitHub 의 차이를 한 문장씩 써 보자.
2. `git config` 에서 `--global` 을 붙이면 어떤 차이가 있는가?
3. 커밋에 기록되는 정보 네 가지(언제·누가·무엇을·왜) 중 `git config` 로 설정하는 것은 무엇인가?
