# 부록 C. 자주 만나는 오류와 해결

오류 메시지는 겁낼 대상이 아니라 **힌트**다. Git 은 대부분 해결 방법까지 함께 알려 준다. 메시지를 천천히 읽고, 아래 표에서 비슷한 것을 찾아보자.

## C-1. 설치·설정

| 증상 | 원인 | 해결 |
|---|---|---|
| `git : 'git' 용어가 cmdlet, 함수... 이름으로 인식되지 않습니다` | 설치 직후 창을 새로 열지 않았거나 설치가 안 됨 | PowerShell·VS Code 를 **완전히 닫았다 다시 열기**. 그래도 안 되면 Git 다시 설치 |
| `Author identity unknown` / `Please tell me who you are` | 이름·이메일을 설정하지 않음 | `git config --global user.name "이름"`, `git config --global user.email "메일"` |
| 커밋했더니 브랜치 이름이 `master` | Windows 용 Git 의 기본값 | `git config --global init.defaultBranch main` 후, 이미 만든 저장소는 `git branch -m master main` |
| 한글 파일 이름이 `"\354\235\274..."` 처럼 보임 | 한글을 숫자로 바꿔 보여 주는 설정 | `git config --global core.quotepath false` |
| `warning: ... LF will be replaced by CRLF` | Windows 와 리눅스의 줄바꿈 차이 안내 | 무시해도 된다 |
| `git commit` 을 쳤더니 이상한 편집기(vim)가 열림 | 편집기 설정이 vim | `Esc` → `:q!` → Enter 로 빠져나온 뒤 `git config --global core.editor "code --wait"` |

## C-2. 저장소·커밋

| 증상 | 원인 | 해결 |
|---|---|---|
| `fatal: not a git repository` | 저장소가 아닌 폴더에서 명령을 침 | `cd` 로 프로젝트 폴더에 들어가거나 `git init` |
| `nothing to commit, working tree clean` | 바뀐 것이 없음 (파일 저장을 안 했을 수도) | 편집기에서 **저장(Ctrl+S)** 했는지 확인 |
| `no changes added to commit` | 고치기만 하고 `git add` 를 안 함 | `git add .` 후 커밋 |
| 바탕 화면·사용자 폴더 전체가 `git status` 에 나옴 | 너무 큰 폴더에서 `git init` 을 함 | 그 폴더의 `.git` 폴더를 지우고(숨은 폴더), 프로젝트 폴더에서 다시 `git init` |
| `.gitignore` 에 적었는데 계속 추적됨 | 이미 커밋된 파일 | `git rm --cached <파일>` 후 커밋 |
| 비밀번호가 든 파일을 커밋·push 함 | — | 파일을 지워도 기록에 남는다. **비밀번호·키를 즉시 바꾸고**, `.gitignore` 에 추가 |

## C-3. 브랜치·병합

| 증상 | 원인 | 해결 |
|---|---|---|
| `error: Your local changes ... would be overwritten by checkout` | 커밋 안 한 수정이 있는 채로 브랜치 이동 | 먼저 커밋하거나 `git stash` (부록 A) |
| `CONFLICT (content): Merge conflict in ...` | 같은 줄을 양쪽에서 고침 | 4장 4-4: 파일 고치기 → 표시 줄 지우기 → `git add` → `git commit` |
| 충돌 해결이 너무 복잡함 | — | `git merge --abort` 로 병합 전으로 돌아가기 |
| `error: The branch 'x' is not fully merged` | 병합하지 않은 브랜치를 `-d` 로 지우려 함 | 정말 버릴 거라면 `git branch -D x` |
| `You are in 'detached HEAD' state` | 브랜치가 아닌 커밋 ID 로 이동함 | `git switch main` 으로 돌아오기. 거기서 만든 커밋을 살리려면 `git switch -c 새브랜치` |

## C-4. 원격 저장소 (GitHub)

| 증상 | 원인 | 해결 |
|---|---|---|
| `! [rejected] main -> main (fetch first)` | 원격에 내가 없는 커밋이 있음 | `git pull` → (충돌 시 해결) → `git push` |
| `fatal: The current branch x has no upstream branch` | 브랜치를 처음 push 함 | `git push -u origin x` |
| `remote: Support for password authentication was removed` | 계정 비밀번호로 push 하려 함 | 브라우저 로그인 창에서 로그인. 창이 안 뜨면 GitHub → Settings → Developer settings → **Personal access tokens** 에서 토큰을 만들어 비밀번호 칸에 입력 |
| `remote: Permission to ... denied` / `403` | 그 저장소에 쓰기 권한이 없음, 또는 다른 계정으로 로그인됨 | 저장소 주소 확인. Windows **자격 증명 관리자** → Windows 자격 증명 → `git:https://github.com` 삭제 후 다시 로그인 |
| `fatal: remote origin already exists` | origin 을 또 추가함 | `git remote set-url origin <새 주소>` |
| `fatal: repository '...' not found` | 주소 오타, 또는 비공개 저장소 권한 없음 | `git remote -v` 로 주소 확인 |
| `refusing to merge unrelated histories` | GitHub 에서 README 를 만든 저장소에 로컬 저장소를 push 하려 함 | `git pull origin main --allow-unrelated-histories` → 충돌 해결 → `git push` |
| `hint: You have divergent branches` | pull 방법이 설정되지 않음 | `git config --global pull.rebase false` 후 다시 `git pull` |
| `GH007: Your push would publish a private email address` | GitHub 에서 이메일 비공개를 켰는데, 커밋의 이메일이 실제 주소임 | GitHub **Settings → Emails** 에 보이는 `숫자+아이디@users.noreply.github.com` 을 복사해 `git config --global user.email "그 주소"` → `git commit --amend --reset-author --no-edit` → 다시 push. (커밋이 여러 개면 GitHub Settings → Emails 의 **Block command line pushes that expose my email** 체크를 잠시 끈다) |
| push 하는데 로그인 창 대신 `Username:` / `Password:` 를 물음 | 브라우저 로그인 창이 뜨지 않는 환경 | Username 에 아이디, Password 에 **개인 액세스 토큰**: GitHub **Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token**, `repo` 체크 → 만들어진 `ghp_...` 를 붙여 넣기 (화면에 안 보여도 붙여 넣어진 것) |

## C-5. 터미널이 멈춘 것 같을 때

| 증상 | 원인 | 해결 |
|---|---|---|
| `hint: Waiting for your editor to close the file...` 에서 멈춤 | Git 이 VS Code 에 메시지를 쓰라고 탭을 열어 둠 | VS Code 의 `COMMIT_EDITMSG` 또는 `MERGE_MSG` 탭에서 메시지를 확인·저장하고 **탭을 닫는다** |
| 화면 맨 아래에 `:` 또는 `(END)` 가 보이고 멈춤 | `git log`, `git diff` 의 출력이 길어서 쪽 넘김 화면이 열림 | **q** 를 누른다 (스페이스바: 다음 쪽) |
| 낯선 화면에 `~` 가 줄줄이 보이고 글자가 안 쳐짐 | 편집기가 Vim 으로 열림 (`core.editor` 미설정) | `Esc` → `:wq` → Enter (저장하고 나가기), 저장 없이 나가려면 `:q!`. 그다음 1장 1-6 의 `core.editor` 설정 |
| 아무 반응이 없음 | 무언가 입력을 기다림 | **Ctrl+C** 로 멈추고 명령을 다시 확인 |
