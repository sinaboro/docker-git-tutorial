# 부록 A. 기타 명령어

본문에서 다루지 않았지만 알아 두면 도움이 되는 명령어를 모았다. 처음에는 "이런 것도 있구나" 하고 훑어보고, 필요할 때 찾아 쓰면 된다.

## A-1. git stash : 하던 작업 잠깐 치워 두기

작업 중인데 급하게 다른 브랜치로 옮겨 가야 할 때, 아직 커밋하기 애매한 변경을 **임시 보관함**에 넣어 둔다.

**[PS]**

```powershell
git stash                 # 변경을 보관함에 넣고 작업 폴더를 깨끗하게
git stash list            # 보관함 목록
git stash pop             # 가장 최근 것을 꺼내 다시 적용 (보관함에서는 지움)
```

```text
Saved working directory and index state WIP on main: 889ef93 C
stash@{0}: WIP on main: 889ef93 C
...
Dropped refs/stash@{0} (153c5fcc4d03f6f3c1a957ae5728387a3f92d1c8)
```

| 명령 | 뜻 |
|---|---|
| `git stash -u` | 새 파일(Untracked)까지 함께 보관 |
| `git stash apply` | 꺼내 적용하되 보관함에는 남겨 둠 |
| `git stash drop` | 가장 최근 보관 내용 버리기 |

## A-2. git tag : 버전에 이름 붙이기

배포한 커밋에 `v1.0` 같은 이름을 붙여 두면 나중에 찾기 쉽다.

**[PS]**

```powershell
git tag v1.0                          # 지금 커밋에 가벼운 태그
git tag -a v1.1 -m "첫 배포"           # 메시지가 있는 태그 (권장)
git tag                               # 태그 목록
git push origin v1.1                  # 태그는 따로 push 해야 GitHub 에 올라간다
git push origin --tags                # 모든 태그 올리기
```

```text
v1.0
v1.1
```

GitHub 의 **Releases** 메뉴에서 태그를 바탕으로 배포 노트를 쓸 수 있다.

## A-3. git show : 커밋 하나 자세히 보기

**[PS]**

```powershell
git show                  # 최근 커밋의 정보와 바뀐 내용(diff)
git show b47c9d2          # 특정 커밋
git show --stat HEAD~1    # 바뀐 파일 목록만
```

## A-4. git log 의 유용한 옵션

| 명령 | 뜻 |
|---|---|
| `git log -3` | 최근 3개만 |
| `git log -p` | 커밋마다 바뀐 내용(diff)까지 |
| `git log --stat` | 커밋마다 바뀐 파일 목록 |
| `git log --author="홍길동"` | 특정 작성자의 커밋만 |
| `git log --since="2 weeks ago"` | 최근 2주 커밋만 |
| `git log --grep="로그인"` | 메시지에 '로그인' 이 들어간 커밋 |
| `git log -- profile.md` | 특정 파일을 바꾼 커밋만 |

## A-5. git blame : 이 줄은 누가 썼나

파일의 줄마다 **마지막으로 고친 커밋과 사람**을 보여 준다. 탓하려는(blame) 용도가 아니라 **"왜 이렇게 썼는지" 물어볼 사람을 찾는** 용도다.

**[PS]**

```powershell
git blame profile.md
```

```text
1e08dc0 (홍길동 2026-11-16 09:07:00 +0900 1) # 자기소개
1e08dc0 (홍길동 2026-11-16 09:07:00 +0900 2) 
22f7a7c (홍길동 2026-11-16 09:11:00 +0900 3) 이름: 홍길동 (Gildong)
364346d (홍길동 2026-11-16 09:08:00 +0900 4) 
```

## A-6. git mv, git rm : 파일 이름 바꾸기·지우기

탐색기에서 바꾸고 `git add -A` 해도 되지만, Git 명령으로 하면 한 번에 스테이징까지 된다.

**[PS]**

```powershell
git mv profile.md about.md     # 이름 바꾸기
git rm old.txt                 # 파일 지우기 (작업 폴더에서도 삭제)
git rm --cached secret.txt     # Git 추적만 그만두기 (파일은 남김)
git status --short
```

```text
R  profile.md -> about.md
```

> `git rm --cached` 는 **실수로 커밋한 파일을 추적에서 빼고 `.gitignore` 에 넣을 때** 자주 쓴다.

## A-7. git clean : 추적하지 않는 파일 지우기

빌드 찌꺼기 같은 Untracked 파일을 한꺼번에 지운다. **되돌릴 수 없으니** 먼저 `-n` 으로 무엇이 지워지는지 확인한다.

**[PS]**

```powershell
git clean -n      # 지울 목록만 보기 (dry run)
git clean -f      # 실제로 지우기
```

```text
Would remove tmp1.log
Would remove tmp2.log
Removing tmp1.log
Removing tmp2.log
```

## A-8. git reflog : 사라진 커밋 되찾기

`git reset --hard` 로 커밋을 날렸어도 며칠 안이라면 대부분 되찾을 수 있다. reflog 는 **HEAD 가 움직인 모든 기록**이다.

**[PS]**

```powershell
git reflog
```

```text
889ef93 HEAD@{0}: reset: moving to HEAD~1
ba1e809 HEAD@{1}: commit: 중요한 작업
ceb515b HEAD@{2}: commit: B
...
```

**[PS]**

```powershell
git reset --hard ba1e809      # 날아간 커밋으로 되돌아가기
```

## A-9. git cherry-pick : 다른 브랜치의 커밋 하나만 가져오기

브랜치 전체를 병합하지 않고 **특정 커밋 하나만** 지금 브랜치에 복사해 온다. 급한 버그 수정 커밋을 다른 브랜치에 옮길 때 쓴다.

**[PS]**

```powershell
git switch main
git cherry-pick a1b2c3d       # 가져올 커밋 ID
```

```text
[main f106e10] 오타 수정
 1 file changed, 1 insertion(+)
```

## A-10. git rebase : 브랜치의 출발점 옮기기

merge 가 두 갈래를 **병합 커밋으로 묶는다**면, rebase 는 내 브랜치의 커밋들을 **main 의 끝으로 옮겨 다시 쌓는다.** 기록이 한 줄로 깔끔해진다.

**[PS]**

```powershell
git switch feature/r
git rebase main
```

```text
Successfully rebased and updated refs/heads/feature/r.
```

| | merge | rebase |
|---|---|---|
| 기록 모양 | 갈래 + 병합 커밋 | 한 줄 |
| 커밋 ID | 그대로 | **새로 바뀜** |
| 안전성 | 언제나 안전 | 이미 push 한 공유 브랜치에는 쓰지 않는다 |

> `git pull --rebase` 는 pull 할 때 merge 대신 rebase 를 쓴다. 팀마다 규칙이 다르니 팀 방식을 따른다. 충돌이 나면 해결 후 `git add` → `git rebase --continue`, 그만두려면 `git rebase --abort`.

## A-11. 원격 저장소 관리

| 명령 | 뜻 |
|---|---|
| `git remote -v` | 원격 저장소 목록과 주소 |
| `git remote set-url origin <새 주소>` | 원격 주소 바꾸기 (저장소 이름을 바꿨을 때) |
| `git remote rename origin upstream` | 원격 이름 바꾸기 |
| `git remote remove origin` | 원격 연결 끊기 |
| `git branch -r` | 원격 브랜치 목록 |
| `git branch -a` | 로컬 + 원격 브랜치 모두 |
| `git push origin --delete feature/x` | 원격 브랜치 지우기 |
| `git fetch --prune` | 원격에서 지워진 브랜치를 내 목록에서도 정리 |

## A-12. 설정과 별명(alias)

**[PS]**

```powershell
git config --global alias.st status                      # git st = git status
git config --global alias.lg "log --oneline --graph --all"   # git lg
git config --global core.editor "code --wait"             # 편집기를 VS Code 로
git config --list --show-origin                          # 설정이 어느 파일에서 왔는지
```

## A-13. 그 밖에

| 명령 | 뜻 |
|---|---|
| `git switch -` | 바로 전에 있던 브랜치로 |
| `git branch -m 새이름` | 지금 브랜치 이름 바꾸기 |
| `git branch -D 브랜치` | 병합 안 된 브랜치도 강제로 지우기 (주의) |
| `git restore --source=HEAD~2 파일` | 파일 하나를 2개 전 커밋 상태로 |
| `git diff main..feature/x` | 두 브랜치 비교 |
| `git commit --amend --no-edit` | 메시지는 그대로, 빠뜨린 파일만 추가 |
| `git bisect` | 버그가 처음 생긴 커밋을 이진 탐색으로 찾기 |
| `git submodule` | 저장소 안에 다른 저장소 넣기 |
| `git lfs` | 큰 파일(동영상·모델 파일) 관리 |
