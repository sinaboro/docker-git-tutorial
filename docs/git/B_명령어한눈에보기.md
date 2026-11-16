# 부록 B. 명령어 한눈에 보기

본문에서 배운 **자주 쓰는 명령**만 모았다. 인쇄해서 옆에 두고 보자.

## 자주 쓰는 Git 명령

| 분류 | 명령 | 하는 일 | 장 |
|---|---|---|---|
| 설정 | `git config --global user.name "이름"` | 작성자 이름 (처음 한 번) | 1 |
| | `git config --global user.email "메일"` | 작성자 이메일 (처음 한 번) | 1 |
| 시작 | `git init` | 지금 폴더를 저장소로 | 2 |
| | `git clone <주소>` | 원격 저장소 복사해 오기 | 5 |
| 기록 | `git status` | 지금 상태 (**가장 자주**) | 2 |
| | `git add <파일>` / `git add .` | 스테이징 | 2 |
| | `git commit -m "메시지"` | 커밋 | 2 |
| | `git commit -am "메시지"` | 추적 중인 파일 add + commit | 4 |
| 보기 | `git log --oneline` | 기록 한 줄씩 | 2 |
| | `git log --oneline --graph --all` | 브랜치 그래프 | 4 |
| | `git diff` / `git diff --staged` | 바뀐 내용 | 3 |
| 되돌리기 | `git restore <파일>` | 수정 버리기 | 3 |
| | `git restore --staged <파일>` | add 취소 | 3 |
| | `git commit --amend` | 마지막 커밋 고치기 (push 전) | 3 |
| | `git revert <커밋>` | 취소 커밋 만들기 (push 후) | 3 |
| | `git reset --hard HEAD~1` | 최근 커밋 없애기 (push 전, 주의) | 3 |
| 브랜치 | `git branch` | 목록 | 4 |
| | `git switch -c <브랜치>` | 만들고 이동 | 4 |
| | `git switch <브랜치>` | 이동 | 4 |
| | `git merge <브랜치>` | 지금 브랜치에 합치기 | 4 |
| | `git branch -d <브랜치>` | 지우기 | 4 |
| 원격 | `git remote add origin <주소>` | 원격 등록 | 5 |
| | `git push -u origin main` | 처음 올리기 | 5 |
| | `git push` | 올리기 | 5 |
| | `git pull` | 받아서 합치기 | 5 |
| | `git fetch` | 받아만 오기 | 5 |

## 매일 쓰는 흐름

```text
git pull                         # 1. 시작할 때 최신 받기
git switch -c feature/할일        # 2. 브랜치 만들기
  (코드 수정)
git status                       # 3. 확인
git add .                        # 4. 스테이징
git commit -m "무엇을 했는지"      # 5. 커밋
git push -u origin feature/할일   # 6. 올리고 GitHub 에서 Pull Request
```

