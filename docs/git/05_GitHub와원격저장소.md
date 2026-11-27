# 5장. GitHub 와 원격 저장소

## 학습 목표

- 로컬 저장소와 원격 저장소의 관계를 그림으로 설명할 수 있다.
- 내 저장소를 GitHub 에 올리고(`push`), 내려받고(`clone`, `pull`) 할 수 있다.
- `fetch` 와 `pull` 의 차이, push 가 거절되는 이유를 안다.
- 브랜치 → Pull Request → 병합으로 이어지는 협업 흐름을 따라 할 수 있다.

## 5-1. 원격 저장소란?

지금까지 만든 저장소는 내 컴퓨터에만 있다(**로컬 저장소**). 노트북이 고장 나면 기록도 함께 사라진다. 인터넷 어딘가(GitHub)에 같은 저장소를 하나 더 두면 **백업**도 되고, 다른 컴퓨터나 **다른 사람과 공유**도 할 수 있다. 이것이 **원격 저장소(remote)** 다.

![로컬 저장소와 원격 저장소](../images/git_remote.png)

| 명령 | 방향 | 하는 일 |
|---|---|---|
| `git clone` | GitHub → 내 PC | 원격 저장소를 **처음 통째로** 복사해 온다 (한 번) |
| `git push` | 내 PC → GitHub | 내 커밋을 **올린다** |
| `git pull` | GitHub → 내 PC | 남의 커밋을 **받아서 합친다** (= fetch + merge) |
| `git fetch` | GitHub → 내 PC | 받아**만** 오고 내 브랜치에 합치지는 않는다 |

원격 저장소에는 이름을 붙여 부른다. 관례적으로 기본 원격 저장소의 이름은 **`origin`** 이다.

## 5-2. GitHub 가입과 저장소 만들기

1. https://github.com 에서 **Sign up** 으로 가입한다. 이메일 인증 메일이 오면 메일의 코드를 입력한다. (아이디는 저장소 주소에 들어가니 신중하게)
2. 로그인한 뒤 오른쪽 위 **+ → New repository** 를 누른다.
3. 다음처럼 입력하고 **Create repository** 를 누른다.

| 항목 | 입력 |
|---|---|
| Repository name | `my-diary` |
| Public / Private | 연습이니 아무거나 (Private 는 나만 보임) |
| Add README | **Off 그대로 둔다** (이미 로컬에 저장소가 있으므로 빈 저장소로 만든다) |

![GitHub 의 Create a new repository 화면. 이름만 쓰고 나머지는 그대로 두고 Create repository](../images/scr_gh_new_repo.png)

- 이름 칸 아래에 초록색 **`my-diary is available.`** 가 보이면 쓸 수 있는 이름이다. 빨간 글자가 나오면 이미 같은 이름의 저장소가 있다는 뜻이다.
- 그림의 Owner 칸 `hong` 은 예시 아이디다. 내 화면에는 **내 GitHub 아이디**가 보인다.
- 예전 GitHub 화면에서는 README 가 **Add a README file 체크 상자**였다. 지금 화면에서는 **Add README 스위치**다. 어느 쪽이든 **켜지 않는다.** (켜면 원격에 README 커밋이 먼저 생겨서 5-3 의 push 가 거절된다)

만들고 나면 저장소 주소가 보인다: `https://github.com/<아이디>/my-diary.git`

![방금 만든 빈 저장소. Quick setup 칸의 주소를 오른쪽 복사 단추로 복사해 5-3 에서 쓴다](../images/scr_gh_quick_setup.png)

- 저장소가 비어 있으면 파일 목록 대신 **Quick setup** 안내가 나온다. 정상이다.
- **HTTPS** 가 골라진 상태의 주소를 쓴다. 오른쪽 끝 겹친 네모 단추를 누르면 주소가 복사된다.
- 이름 옆의 **Private** 는 비공개 저장소라는 표시다. Public 으로 만들었으면 **Public** 으로 보인다.
- 아래쪽의 `…or create a new repository on the command line` 명령들은 처음부터 새로 시작할 때 쓰는 것이다. 우리는 이미 로컬 저장소가 있으므로 5-3 의 명령만 친다.

## 5-3. 내 저장소를 GitHub 에 올리기: remote, push

VS Code 에서 `C:\study\my-diary` 를 열고 터미널에서 한다. 아래 명령의 `<아이디>` 는 **내 GitHub 아이디로 바꾼다.** (5-2 에서 저장소를 만든 뒤 GitHub 화면의 **Quick setup** 칸에 보이는 주소를 복사해 써도 된다)

**[PS]**

```powershell
cd C:\study\my-diary
# 1) 원격 저장소를 origin 이라는 이름으로 등록
git remote add origin https://github.com/<아이디>/my-diary.git

# 2) 등록 확인
git remote -v
```

```text
origin	https://github.com/hong/my-diary.git (fetch)
origin	https://github.com/hong/my-diary.git (push)
```

(교안의 출력에서 `hong` 은 예시 아이디다. 내 화면에는 내 아이디가 보여야 한다)

> 주소를 잘못 넣었다면 `git remote set-url origin https://github.com/<아이디>/my-diary.git` 으로 고친다.

**[PS]**

```powershell
# 3) main 브랜치를 origin 에 올린다. -u 는 "앞으로 main 은 origin/main 과 짝" 이라는 뜻
git push -u origin main
```

처음 push 하면 **GitHub 로그인 창**이 뜬다.

1. **Sign in with your browser** 를 누른다.
2. 브라우저가 열리면 GitHub 에 로그인하고 **Authorize git-ecosystem**(권한 허락) 을 누른다.
3. "Authentication Succeeded" 가 보이면 브라우저를 닫고 터미널로 돌아온다.

Windows 용 Git 에 들어 있는 **Git Credential Manager** 가 로그인 정보를 안전하게 기억하므로 **다음부터는 묻지 않는다.**

```text
To https://github.com/hong/my-diary.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

> 실제 GitHub 로 push 하면 이 앞에 `Enumerating objects...`, `Writing objects: 100%...` 처럼 파일을 보내는 진행 상황이 몇 줄 더 나온다. 마지막 줄들이 위와 같으면 성공이다.

브라우저에서 GitHub 의 저장소 페이지를 **새로 고치면** `diary.md`, `profile.md`, `.gitignore` 와 커밋 기록(시계 모양 **commits**)이 올라와 있다.

![push 한 뒤의 저장소 페이지. 내 PC 의 파일과 커밋 수가 그대로 보인다](../images/scr_gh_pushed.png)

오른쪽 위 **N Commits**(시계 모양)를 누르면 `git log` 처럼 커밋 목록이 보인다. 커밋 수는 내가 한 실습만큼이라 그림과 달라도 된다. 아래쪽 초록색 **Add a README** 단추는 **누르지 않는다.** GitHub 에서 직접 커밋이 생겨서 내 PC 와 어긋나기 때문이다. README 는 5-7 에서 PR 로 추가한다.

> **알아 두기** GitHub 는 push 할 때 **계정 비밀번호를 받지 않는다.** 로그인 창 대신 터미널에서 `Password:` 를 묻는다면 비밀번호가 아니라 **개인 액세스 토큰(Personal Access Token)** 을 넣어야 한다. `GH007: Your push would publish a private email address` 오류가 나면 이메일 공개 설정 문제다. 둘 다 부록 C 에 해결 방법이 있다.

`-u` 로 짝을 지어 두었으므로 **두 번째부터는 그냥 `git push`** 만 치면 된다.

```text
수정  →  git add .  →  git commit -m "..."  →  git push
```

## 5-4. 저장소 내려받기: git clone

다른 컴퓨터(예: 학원 PC)에서 같은 저장소로 작업하려면 `git clone` 으로 통째로 복사해 온다.

컴퓨터가 한 대뿐이어도 연습할 수 있다. **`C:\study\my-diary-2` 폴더를 "학원 PC"** 라고 생각하고 clone 한다. 원래 폴더 `C:\study\my-diary` 는 **"집 노트북"** 이다.

**[PS]**

```powershell
cd C:\study
git clone https://github.com/<아이디>/my-diary.git my-diary-2
cd my-diary-2
git log --oneline -3
```

```text
Cloning into 'my-diary-2'...
done.
983f62c 이름 충돌 해결
70af44a 이름 띄어쓰기
22f7a7c 영문 이름 추가
```

- 마지막 `my-diary-2` 는 만들 폴더 이름이다. 빼면 저장소 이름(`my-diary`)으로 만든다. (여기서는 이미 `my-diary` 폴더가 있으므로 이름을 달리했다)
- clone 한 저장소에는 `origin` 이 이미 등록되어 있고 main 도 짝이 지어져 있다. **바로 `git pull`, `git push` 를 쓸 수 있다.**
- 남의 공개 저장소도 clone 할 수 있다. (push 는 권한이 있어야 한다)

> 터미널은 지금 `C:\study\my-diary-2`(학원 PC)에 있다. 이 장에서는 두 폴더를 오가므로 **명령을 치기 전에 프롬프트의 폴더 이름을 꼭 확인**하자.

## 5-5. 최신 내용 받기: git pull 과 git fetch

**① 학원 PC 에서 일기를 쓰고 push 한다.** VS Code 탐색기에서는 `my-diary` 폴더만 보이므로, `my-diary-2` 의 파일은 **파일 → 파일 열기** 로 `C:\study\my-diary-2\diary.md` 를 열어 고친다. 맨 아래에 `- 5일차: 원격 저장소` 를 추가하고 저장한 뒤:

**[PS]**

```powershell
cd C:\study\my-diary-2
git commit -am "5일차 기록(학원 PC)"
git push
```

```text
[main 3c199cc] 5일차 기록(학원 PC)
 1 file changed, 1 insertion(+)
To https://github.com/hong/my-diary.git
   983f62c..3c199cc  main -> main
```

**② 집 노트북으로 돌아온다.** 집 노트북(`my-diary`)에는 아직 그 커밋이 없다. **fetch 로 먼저 확인만** 해 볼 수 있다.

**[PS]**

```powershell
cd C:\study\my-diary
git fetch
git status
```

```text
From https://github.com/hong/my-diary
   983f62c..3c199cc  main       -> origin/main
On branch main
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
  (use "git pull" to update your local branch)
```

"원격(origin/main)보다 커밋 1개가 뒤처졌다" 는 뜻이다. fetch 는 받아 오기만 했으므로 내 `diary.md` 에는 아직 5일차 줄이 없다. **pull 로 합친다.**

![fetch 는 origin/main 이름표만 옮기고, pull 은 내 main 과 파일까지 옮긴다](../images/git_fetch_pull.png)

그림의 보라색 **`origin/main`** 은 "GitHub 의 main 이 마지막으로 본 위치" 를 내 PC 에 적어 둔 이름표다. fetch 는 이 이름표만 앞으로 옮기고, 내가 일하는 **`main`** 과 폴더의 파일은 건드리지 않는다. 그래서 fetch 는 언제 해도 안전하다.

**[PS]**

```powershell
git pull
```

```text
Updating 983f62c..3c199cc
Fast-forward
 diary.md | 1 +
 1 file changed, 1 insertion(+)
```

이제 집 노트북의 `diary.md` 에도 `- 5일차: 원격 저장소` 줄이 생겼다.

> **습관** 작업을 **시작하기 전에 `git pull`**, 작업이 **끝나면 `git push`**. 이 두 가지만 지켜도 충돌이 크게 줄어든다.

## 5-6. push 가 거절될 때

다른 곳에서 먼저 push 한 커밋이 있는데, 그걸 받지 않고 내 커밋을 push 하면 **거절된다.** 이 상황도 직접 만들어 보자.

**① 집 노트북(`my-diary`)에서 커밋만 하고 push 는 아직 하지 않는다.** `diary.md` 맨 아래에 `- 6일차: push 거절 연습` 을 추가하고 저장한 뒤:

**[PS]**

```powershell
cd C:\study\my-diary
git commit -am "6일차 기록"
```

**② 학원 PC(`my-diary-2`)에서 다른 파일을 고쳐 먼저 push 한다.** `C:\study\my-diary-2\profile.md` 를 열어 맨 아래에 빈 줄과 `소감: 재미있다` 를 추가하고 저장한 뒤:

**[PS]**

```powershell
cd C:\study\my-diary-2
git commit -am "소감 추가"
git push
```

**③ 집 노트북에서 push 한다.**

**[PS]**

```powershell
cd C:\study\my-diary
git push
```

```text
To https://github.com/hong/my-diary.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/hong/my-diary.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
```

"원격에 내가 없는 작업이 있으니 먼저 `git pull` 하라" 는 뜻이다. 남의 작업을 덮어쓰지 않도록 Git 이 막아 준 것이다. 시키는 대로 하면 된다.

![학원 PC 가 먼저 push 하면 집 노트북의 push 는 거절된다. pull 로 합친 뒤 다시 push](../images/git_push_rejected.png)

**[PS]**

```powershell
git pull        # 원격의 커밋을 받아 내 커밋과 병합
```

양쪽에 새 커밋이 있으므로 4장의 3-way 병합처럼 **병합 커밋**이 만들어진다. VS Code 에 `MERGE_MSG` 탭이 열리면 그대로 **탭을 닫는다.**

```text
Merge made by the 'ort' strategy.
 profile.md | 2 ++
 1 file changed, 2 insertions(+)
```

**[PS]**

```powershell
git push        # 이제 올라간다
```

pull 할 때 같은 파일의 같은 줄을 서로 고쳤다면 4장과 똑같이 **충돌**이 난다. 충돌 해결 → `git add` → `git commit` → `git push` 순서로 처리한다.

> **주의** 인터넷에서 `git push --force` 로 해결하라는 글을 볼 수 있다. 이 명령은 **원격의 남의 커밋을 지워 버린다.** 협업 중에는 절대 쓰지 않는다.

## 5-7. 협업 흐름: 브랜치와 Pull Request

여러 사람이 main 에 직접 push 하면 서로의 작업이 뒤엉킨다. 그래서 대부분의 팀은 이렇게 일한다(**GitHub Flow**).

![GitHub Flow](../images/git_github_flow.png)

혼자서도 이 흐름을 그대로 연습할 수 있다. 집 노트북(`my-diary`)에서 저장소 소개 문서 `README.md` 를 추가하는 일을 PR 로 해 보자.

**① 최신 main 에서 브랜치 만들기**

**[PS]**

```powershell
cd C:\study\my-diary
git switch main
git pull
git switch -c feature/readme
```

**② 작업하고 커밋하기.** VS Code 에서 새 파일 `README.md` 를 만들어 아래 내용을 저장한다. GitHub 는 저장소 첫 화면에 `README.md` 를 보여 준다. 프로젝트의 얼굴이다.

```markdown
# 나의 공부 일기

Git 을 연습하며 매일 공부한 내용을 기록하는 저장소입니다.

## 파일
- diary.md : 날짜별 공부 기록
- profile.md : 자기소개
```

**[PS]**

```powershell
git add README.md
git commit -m "README 추가"
```

**③ 브랜치를 GitHub 에 올리기**

**[PS]**

```powershell
git push -u origin feature/readme
```

**④ Pull Request 만들기.** 브라우저에서 GitHub 저장소 페이지를 새로 고치면 **Compare & pull request** 단추가 있는 노란 띠가 나타난다. (안 보이면 **Pull requests** 탭 → **New pull request** → compare 를 `feature/readme` 로)

![브랜치를 push 하면 저장소 첫 화면에 노란 띠가 생긴다. 오른쪽 Compare & pull request 를 누른다](../images/scr_gh_compare_banner.png)

노란 띠는 push 한 뒤 **잠시(약 1시간)만** 보인다. 시간이 지나 사라졌으면 괄호 안의 방법으로 연다.

![Open a pull request 화면. base 가 main, compare 가 내 브랜치인지 먼저 확인한다](../images/scr_gh_pr_form.png)

맨 위 줄은 **"compare(feature/readme) 를 base(main) 에 합쳐 주세요"** 라는 뜻이다. 화살표(←) 방향대로 읽으면 된다. 옆의 초록 **Able to merge** 는 "충돌 없이 합칠 수 있다" 는 뜻이다. 제목 칸에는 커밋 메시지가 미리 들어가 있으니 필요하면 고친다.

- 제목: `README 추가`
- 설명: 무엇을·왜 바꿨는지 (`저장소 소개 문서를 추가했습니다`)
- **Create pull request** 를 누른다.

**⑤ 리뷰하기.** **Files changed** 탭에서 바뀐 내용을 볼 수 있다. 팀이라면 동료가 줄마다 댓글을 달아 의견을 준다(코드 리뷰). 고칠 것이 있으면 같은 브랜치에 커밋하고 push 하면 PR 에 자동으로 더해진다.

![만들어진 PR(#1). 초록 Open 표시, 위쪽 탭, 아래쪽 Merge pull request 단추](../images/scr_gh_pr_open.png)

PR 을 만들면 번호(`#1`)가 붙고 초록색 **Open** 상태가 된다. **Conversation** 탭은 의견을 주고받는 곳, **Commits** 는 이 PR 에 들어 있는 커밋, **Files changed** 는 바뀐 내용이다.

![Files changed 탭. 초록 줄(+)이 추가된 줄이다. 3장의 git diff 와 같은 모양이다](../images/scr_gh_pr_files.png)

> 처음 들어가면 "새 화면을 써 보라" 는 안내 상자가 위에 뜰 수 있다. **Dismiss**(또는 **Not now**) 를 눌러 닫으면 된다.

**⑥ 병합하기.** **Merge pull request → Confirm merge** 를 누르면 GitHub 가 브랜치를 main 에 병합한다. 이어서 나타나는 **Delete branch** 로 GitHub 의 브랜치도 정리한다.

![Merge pull request 를 누르면 병합 커밋 메시지 칸이 나온다. 그대로 두고 Confirm merge](../images/scr_gh_pr_confirm.png)

GitHub 도 4장의 3-way 병합처럼 **병합 커밋**을 만든다. 메시지 칸의 `Merge pull request #1 from 아이디/feature/readme` 는 그대로 두면 된다. (그림에서 가린 줄은 커밋에 남을 내 GitHub 메일 주소다)

![병합이 끝난 PR. 보라색 Merged 로 바뀌고, 오른쪽 Delete branch 로 GitHub 의 브랜치를 지운다](../images/scr_gh_pr_merged.png)

상태가 보라색 **Merged** 로 바뀌면 끝이다. **Delete branch** 는 GitHub 에 있는 `feature/readme` 브랜치만 지운다. 내 PC 의 브랜치는 그대로 있으므로 ⑦ 에서 따로 지운다. (실수로 지웠다면 같은 자리의 **Restore branch** 로 되살릴 수 있다)

**⑦ 내 PC 정리하기.** 병합은 GitHub 에서 일어났으므로, 내 PC 의 main 은 아직 모른다. 받아 오고, 다 쓴 브랜치를 지운다.

**[PS]**

```powershell
git switch main
git pull
git branch -d feature/readme
```

이제 내 PC 의 main 에도 `README.md` 가 있다. 학원 PC(`my-diary-2`)에서도 `git pull` 하면 받아진다.

> **Pull Request(PR)** 는 "제 브랜치를 main 에 합쳐 주세요" 라는 **요청**이자, 병합 전에 코드를 함께 검토하는 **토론 공간**이다. (GitLab 에서는 Merge Request 라고 부른다)

## 정리

| 명령 | 하는 일 |
|---|---|
| `git remote add origin <주소>` | 원격 저장소 등록 |
| `git remote -v` | 등록된 원격 저장소 보기 |
| `git push -u origin main` | 처음 올릴 때 (짝 짓기) |
| `git push` | 올리기 |
| `git clone <주소>` | 원격 저장소를 통째로 복사 |
| `git pull` | 받아서 합치기 (fetch + merge) |
| `git fetch` | 받아만 오기 |

## 확인 문제

1. `git fetch` 와 `git pull` 의 차이를 설명해 보자.
2. push 했더니 `! [rejected] ... (fetch first)` 가 나왔다. 원인과 해결 순서를 써 보자.
3. 팀 프로젝트에서 main 에 직접 push 하지 않고 Pull Request 를 쓰는 이유는 무엇일까?
