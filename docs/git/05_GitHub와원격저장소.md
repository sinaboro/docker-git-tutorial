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

1. https://github.com 에서 **Sign up** 으로 가입한다. (아이디는 저장소 주소에 들어가니 신중하게)
2. 로그인한 뒤 오른쪽 위 **+ → New repository** 를 누른다.
3. 다음처럼 입력하고 **Create repository** 를 누른다.

| 항목 | 입력 |
|---|---|
| Repository name | `my-diary` |
| Public / Private | 연습이니 아무거나 (Private 는 나만 보임) |
| Add a README file | **체크하지 않는다** (이미 로컬에 저장소가 있으므로 빈 저장소로 만든다) |

만들고 나면 저장소 주소가 보인다: `https://github.com/<아이디>/my-diary.git`

## 5-3. 내 저장소를 GitHub 에 올리기: remote, push

**[PS]**

```powershell
cd ~\Desktop\my-diary
# 1) 원격 저장소를 origin 이라는 이름으로 등록 (주소는 내 것으로)
git remote add origin https://github.com/hong/my-diary.git

# 2) 등록 확인
git remote -v
```

```text
origin	https://github.com/hong/my-diary.git (fetch)
origin	https://github.com/hong/my-diary.git (push)
```

**[PS]**

```powershell
# 3) main 브랜치를 origin 에 올린다. -u 는 "앞으로 main 은 origin/main 과 짝" 이라는 뜻
git push -u origin main
```

처음 push 하면 **GitHub 로그인 창**(브라우저)이 뜬다. **Sign in with your browser** 를 눌러 로그인하고 권한을 허락(Authorize)하면 된다. Windows 용 Git 에 들어 있는 **Git Credential Manager** 가 로그인 정보를 안전하게 기억하므로 **다음부터는 묻지 않는다.**

```text
To https://github.com/hong/my-diary.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

> 실제 GitHub 로 push 하면 이 앞에 `Enumerating objects...`, `Writing objects: 100%...` 처럼 파일을 보내는 진행 상황이 몇 줄 더 나온다. 마지막 줄들이 위와 같으면 성공이다.

GitHub 의 저장소 페이지를 새로 고치면 파일과 커밋 기록이 올라와 있다.

> **알아 두기** GitHub 는 2021년부터 push 할 때 **계정 비밀번호를 받지 않는다.** 로그인 창 대신 비밀번호를 묻는다면 비밀번호가 아니라 **개인 액세스 토큰(Personal Access Token)** 을 넣어야 한다. 대부분은 브라우저 로그인 창으로 해결되니, 그 창이 뜨게 하는 것이 가장 쉽다. (부록 C 오류 해결 참고)

`-u` 로 짝을 지어 두었으므로 **두 번째부터는 그냥 `git push`** 만 치면 된다.

```text
수정  →  git add .  →  git commit -m "..."  →  git push
```

## 5-4. 저장소 내려받기: git clone

다른 컴퓨터(예: 학원 PC)에서 같은 저장소로 작업하려면 `git clone` 으로 통째로 복사해 온다.

**[PS]**

```powershell
cd ~\Desktop
git clone https://github.com/hong/my-diary.git my-diary-2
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

- 마지막 `my-diary-2` 는 만들 폴더 이름이다. 빼면 저장소 이름(`my-diary`)으로 만든다.
- clone 한 저장소에는 `origin` 이 이미 등록되어 있고 main 도 짝이 지어져 있다. **바로 `git pull`, `git push` 를 쓸 수 있다.**
- 남의 공개 저장소도 clone 할 수 있다. (push 는 권한이 있어야 한다)

## 5-5. 최신 내용 받기: git pull 과 git fetch

학원 PC(`my-diary-2`)에서 일기를 한 줄 쓰고 push 했다고 하자. 집 노트북(`my-diary`)에는 아직 그 커밋이 없다.

**fetch 로 먼저 확인만** 해 볼 수 있다.

**[PS]**

```powershell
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

"원격(origin/main)보다 커밋 1개가 뒤처졌다" 는 뜻이다. fetch 는 받아 오기만 했으므로 내 파일은 아직 그대로다. **pull 로 합친다.**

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

> **습관** 작업을 **시작하기 전에 `git pull`**, 작업이 **끝나면 `git push`**. 이 두 가지만 지켜도 충돌이 크게 줄어든다.

## 5-6. push 가 거절될 때

다른 곳에서 먼저 push 한 커밋이 있는데, 그걸 받지 않고 내 커밋을 push 하면 **거절된다.**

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

**[PS]**

```powershell
git pull        # 원격의 커밋을 받아 내 커밋과 병합 (편집기가 열리면 저장 후 닫기)
git push        # 이제 올라간다
```

```text
Merge made by the 'ort' strategy.
 profile.md | 2 ++
 1 file changed, 2 insertions(+)
```

pull 할 때 같은 줄을 서로 고쳤다면 4장과 똑같이 **충돌**이 난다. 해결 → add → commit → push 순서로 처리한다.

> **주의** 인터넷에서 `git push --force` 로 해결하라는 글을 볼 수 있다. 이 명령은 **원격의 남의 커밋을 지워 버린다.** 협업 중에는 절대 쓰지 않는다.

## 5-7. 협업 흐름: 브랜치와 Pull Request

여러 사람이 main 에 직접 push 하면 서로의 작업이 뒤엉킨다. 그래서 대부분의 팀은 이렇게 일한다(**GitHub Flow**).

![GitHub Flow](../images/git_github_flow.png)

**[PS]**

```powershell
# 1) 최신 main 에서 브랜치 만들기
git switch main
git pull
git switch -c feature/readme

# 2) 작업하고 커밋 (README.md 를 만들어 저장소 소개를 쓴다)
git add README.md
git commit -m "README 추가"

# 3) 브랜치를 GitHub 에 올리기
git push -u origin feature/readme
```

4. GitHub 저장소 페이지에 **Compare & pull request** 노란 띠가 나타난다. 누르고, 제목과 설명(무엇을·왜 바꿨는지)을 쓴 뒤 **Create pull request** 를 누른다.
5. 동료가 **Files changed** 탭에서 바뀐 코드를 보고 줄마다 댓글을 달 수 있다(코드 리뷰). 고칠 것이 있으면 같은 브랜치에 커밋하고 push 하면 PR 에 자동으로 더해진다.
6. 리뷰가 끝나면 **Merge pull request → Confirm merge**. GitHub 가 브랜치를 main 에 병합한다. **Delete branch** 로 원격 브랜치도 정리한다.
7. 내 PC 로 돌아와 병합된 main 을 받고, 다 쓴 브랜치를 지운다.

**[PS]**

```powershell
git switch main
git pull
git branch -d feature/readme
```

> **Pull Request(PR)** 는 "제 브랜치를 main 에 합쳐 주세요" 라는 **요청**이자, 병합 전에 코드를 함께 검토하는 **토론 공간**이다. (GitLab 에서는 Merge Request 라고 부른다)

### README.md 쓰기

GitHub 는 저장소 첫 화면에 `README.md` 를 보여 준다. 프로젝트의 얼굴이다. 마크다운으로 쓴다.

```markdown
# 나의 공부 일기

Git 을 연습하며 매일 공부한 내용을 기록하는 저장소입니다.

## 파일
- diary.md : 날짜별 공부 기록
- profile.md : 자기소개
```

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
