"""교안에 들어가는 개념 그림을 그린다.

    pip install matplotlib
    python tools/make_figures.py      → docs/images/*.png

그림마다 함수 하나다. 글씨를 고치려면 해당 함수의 문자열만 바꾸고 다시 실행한다.
(맑은 고딕을 쓰므로 Windows 에서 실행한다)
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Circle

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

# 고정폭 글꼴: 한글이 들어 있는 D2Coding 을 쓴다 (없으면 Consolas → 한글이 깨질 수 있음)
import glob
import os

from matplotlib import font_manager

MONO = "Consolas"
for d in [os.environ.get("D2CODING_DIR", ""), str(Path(__file__).resolve().parent / "fonts")]:
    hits = glob.glob(os.path.join(d, "**", "D2Coding*.ttf"), recursive=True) if d else []
    for h in hits:
        font_manager.fontManager.addfont(h)
    if hits:
        MONO = "D2Coding"
        break

OUT = Path(__file__).resolve().parent.parent / "docs" / "images"
OUT.mkdir(parents=True, exist_ok=True)

# 색 (교안 본문과 같은 계열)
NAVY = "#1f3a5f"
BLUE = "#2b6cb0"
GREEN = "#2f8f6b"
ORANGE = "#e8890c"
RED = "#c0392b"
PURPLE = "#7d3c98"
GREY = "#6b7280"
LIGHT = {"navy": "#e8eef6", "blue": "#e3eefa", "green": "#e3f4ec", "orange": "#fdf0dc",
         "red": "#fbe5e2", "purple": "#f1e6f6", "grey": "#f1f2f4"}
EDGE = {"navy": NAVY, "blue": BLUE, "green": GREEN, "orange": ORANGE, "red": RED,
        "purple": PURPLE, "grey": GREY}


def canvas(w, h):
    """w×h 좌표계(단위 = 대략 1cm)의 빈 그림"""
    fig = plt.figure(figsize=(w / 2.54 * 1.25, h / 2.54 * 1.25), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=200, facecolor="white")
    plt.close(fig)
    print("그림:", name)


def box(ax, x, y, w, h, text="", color="blue", size=11, bold=False, fill=True, round_=0.25,
        tcolor=None, ls="-", lw=1.6, va="center"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={round_}",
                                facecolor=LIGHT[color] if fill else "white", edgecolor=EDGE[color],
                                linewidth=lw, linestyle=ls))
    if text:
        ty = y + h / 2 if va == "center" else y + h - 0.35
        ax.text(x + w / 2, ty, text, ha="center", va=va, fontsize=size,
                fontweight="bold" if bold else "normal", color=tcolor or "#1f2937", linespacing=1.35)


def text(ax, x, y, s, size=10, color="#1f2937", bold=False, ha="center", va="center", **kw):
    ax.text(x, y, s, ha=ha, va=va, fontsize=size, color=color, fontweight="bold" if bold else "normal",
            linespacing=1.35, **kw)


def arrow(ax, x1, y1, x2, y2, color=NAVY, label="", lsize=10, loff=(0, 0.3), rad=0.0, lw=1.8,
          style="-|>", lcolor=None, lbold=True, ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=16, color=color,
                                 linewidth=lw, connectionstyle=f"arc3,rad={rad}", linestyle=ls,
                                 shrinkA=2, shrinkB=2))
    if label:
        ax.text((x1 + x2) / 2 + loff[0], (y1 + y2) / 2 + loff[1], label, ha="center", va="center",
                fontsize=lsize, color=lcolor or color, fontweight="bold" if lbold else "normal",
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))


def commit(ax, x, y, label="", color=BLUE, r=0.42, sub=""):
    ax.add_patch(Circle((x, y), r, facecolor=color, edgecolor="white", linewidth=1.5, zorder=3))
    if label:
        text(ax, x, y, label, size=8.5, color="white", bold=True, zorder=4)
    if sub:
        text(ax, x, y - r - 0.38, sub, size=8.5, color="#374151")


def tag(ax, x, y, s, color=ORANGE, size=9):
    ax.text(x, y, s, ha="center", va="center", fontsize=size, color="white", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", fc=color, ec="none"), zorder=5)


# =====================================================================  Git
def git_why():
    """버전 관리가 없을 때 vs 있을 때"""
    fig, ax = canvas(26, 10)
    box(ax, 0.4, 0.4, 12, 9.2, "", "red", fill=True)
    text(ax, 6.4, 8.9, "Git 이 없을 때: 파일을 복사해서 보관", 13, RED, True)
    files = ["보고서.docx", "보고서_수정.docx", "보고서_최종.docx", "보고서_최종_진짜.docx",
             "보고서_최종_진짜_마지막.docx"]
    for i, f in enumerate(files):
        box(ax, 1.4 + i * 0.35, 7.2 - i * 1.2, 7.6, 0.9, "📄 " if False else f, "grey", 10, fill=False)
    text(ax, 6.4, 0.95, "무엇이 바뀌었지?  누가 고쳤지?  어느 게 진짜 최종?", 10.5, RED)

    box(ax, 13.6, 0.4, 12, 9.2, "", "green")
    text(ax, 19.6, 8.9, "Git 이 있을 때: 파일은 하나, 기록은 여러 개", 13, GREEN, True)
    box(ax, 16.8, 6.8, 5.6, 1.1, "보고서.docx  (항상 하나)", "green", 10.5, True, fill=False)
    msgs = [("a1f3", "초안 작성", "월 10:12"), ("b7c2", "2장 표 추가", "화 14:30"),
            ("c9d0", "오타 수정", "수 09:05"), ("d4e8", "결론 다시 씀", "목 17:40")]
    for i, (h, m, t) in enumerate(msgs):
        x = 15.3 + i * 2.75
        commit(ax, x, 4.4, h)
        text(ax, x, 3.35, m, 9.5, bold=True)
        text(ax, x, 2.75, t, 8.5, GREY)
        if i:
            arrow(ax, x - 2.75 + 0.45, 4.4, x - 0.45, 4.4, GREEN, lw=1.5)
    text(ax, 19.6, 1.4, "언제·누가·무엇을·왜 바꿨는지 남고, 어느 시점으로든 돌아갈 수 있다", 10.5, GREEN)
    save(fig, "git_why")


def git_vs_github():
    fig, ax = canvas(26, 9)
    box(ax, 0.5, 0.5, 11, 8, "", "blue")
    text(ax, 6, 7.7, "Git  (내 컴퓨터의 프로그램)", 13.5, BLUE, True)
    box(ax, 1.5, 3.6, 9, 3.2, "내 프로젝트 폴더\n\n.git  ← 모든 기록이 저장되는 숨은 폴더", "blue", 10.5, fill=False)
    text(ax, 6, 2.4, "인터넷이 없어도 동작한다\n기록 남기기·되돌리기·브랜치", 10.5)
    box(ax, 14.5, 0.5, 11, 8, "", "purple")
    text(ax, 20, 7.7, "GitHub  (인터넷의 저장소 서비스)", 13.5, PURPLE, True)
    box(ax, 15.5, 3.6, 9, 3.2, "github.com/아이디/프로젝트\n\n원격 저장소 (백업 + 공유)", "purple", 10.5, fill=False)
    text(ax, 20, 2.4, "다른 사람과 함께 일하기\n코드 리뷰(PR)·이슈·웹에서 보기", 10.5)
    arrow(ax, 11.6, 5.6, 14.4, 5.6, GREEN, "push (올리기)", loff=(0, 0.45))
    arrow(ax, 14.4, 4.4, 11.6, 4.4, ORANGE, "pull (내려받기)", loff=(0, -0.45))
    save(fig, "git_vs_github")


def git_three_areas():
    """작업 폴더 → 스테이징 영역 → 저장소"""
    fig, ax = canvas(27, 11)
    cols = [("작업 폴더", "Working Directory", "파일을 실제로\n고치는 곳", "orange"),
            ("스테이징 영역", "Staging Area (Index)", "다음 커밋에 넣을\n변경을 고르는 곳", "blue"),
            ("저장소", "Repository (.git)", "커밋(사진)이\n영원히 쌓이는 곳", "green")]
    for i, (k, e, d, c) in enumerate(cols):
        x = 0.6 + i * 9
        box(ax, x, 2.6, 7.6, 7.4, "", c)
        text(ax, x + 3.8, 9.2, k, 14, EDGE[c], True)
        text(ax, x + 3.8, 8.45, e, 9.5, GREY)
        text(ax, x + 3.8, 3.4, d, 10)
    # 내용물
    box(ax, 1.6, 5.2, 5.6, 2.3, "diary.md  (수정됨)\nprofile.md (새 파일)\nmemo.txt  (수정됨)", "grey", 9.5, fill=False)
    box(ax, 10.6, 5.6, 5.6, 1.6, "diary.md\nprofile.md", "grey", 9.5, fill=False)
    for j, h in enumerate(["61563a1", "b6e44ab", "ebef7b4"]):
        commit(ax, 20.6, 7.4 - j * 1.35, "", GREEN, 0.38)
        text(ax, 21.3, 7.4 - j * 1.35, h, 9, ha="left")
    arrow(ax, 7.4, 6.4, 10.4, 6.4, BLUE, "git add", 11, loff=(0, 0.5))
    arrow(ax, 16.4, 6.4, 19.4, 6.4, GREEN, "git commit", 11, loff=(0, 0.5))
    arrow(ax, 13.0, 2.55, 4.4, 2.55, GREY, "git restore --staged 파일  (add 취소)", 9.5, loff=(0, -0.42), lbold=False)
    arrow(ax, 22.0, 2.55, 22.0, 0.9, ORANGE, style="-", lw=1.6)
    arrow(ax, 22.0, 0.9, 2.6, 0.9, ORANGE, style="-", lw=1.6)
    arrow(ax, 2.6, 0.9, 2.6, 2.55, ORANGE)
    text(ax, 12.3, 0.45, "git restore 파일  (고친 내용을 버리고 마지막 커밋 상태로)", 9.5, ORANGE)
    text(ax, 13.6, 10.6, "add = 사진 찍을 사람을 무대에 세우기     commit = 셔터 누르기(사진으로 저장)", 10.5, NAVY, True)
    save(fig, "git_three_areas")


def git_file_status():
    """파일 상태 변화"""
    fig, ax = canvas(26, 9)
    st = [("Untracked", "추적 안 함\n(새 파일)", "grey", 0.6),
          ("Modified", "수정됨", "orange", 7.0),
          ("Staged", "스테이징됨", "blue", 13.4),
          ("Committed", "커밋됨\n(Unmodified)", "green", 19.8)]
    for e, k, c, x in st:
        box(ax, x, 3.3, 5.6, 2.6, f"{e}\n{k}", c, 11, True)
    arrow(ax, 3.4, 5.95, 16.2, 5.95, BLUE, "git add (처음)", 10, rad=-0.25, loff=(0, 1.55))
    arrow(ax, 12.6, 4.6, 13.4, 4.6, BLUE, "", lw=1.8)
    text(ax, 13.0, 3.0, "git add", 10, BLUE, True)
    arrow(ax, 19.0, 4.6, 19.8, 4.6, GREEN)
    text(ax, 19.4, 3.0, "git commit", 10, GREEN, True)
    arrow(ax, 22.6, 3.2, 9.8, 3.2, ORANGE, "파일을 다시 고치면", 10, rad=-0.3, loff=(0, -2.3))
    text(ax, 13, 8.4, "git status 는 파일이 지금 어느 상태인지 알려 준다", 11, NAVY, True)
    save(fig, "git_file_status")


def git_commit_chain():
    fig, ax = canvas(26, 8)
    items = [("61563a1", "공부 일기 시작"), ("b6e44ab", "2일차 기록 추가"), ("92665c6", "3일차 기록 추가"),
             ("ebef7b4", "자기소개 추가")]
    for i, (h, m) in enumerate(items):
        x = 2.5 + i * 6.2
        box(ax, x - 2.3, 1.6, 4.6, 3.4, "", "blue")
        text(ax, x, 4.4, h, 11, BLUE, True)
        text(ax, x, 3.5, m, 9.8)
        text(ax, x, 2.4, "그 순간 전체 파일의\n스냅숏(사진)", 8.5, GREY)
        if i:
            arrow(ax, x - 2.3, 3.3, x - 6.2 + 2.3, 3.3, GREY, lw=1.5)
    text(ax, 13, 0.7, "← 화살표: 각 커밋은 바로 앞(부모) 커밋을 가리킨다", 9.5, GREY)
    tag(ax, 21.1, 6.9, "main", GREEN, 10)
    arrow(ax, 21.1, 6.55, 21.1, 5.1, GREEN, lw=1.5)
    tag(ax, 23.6, 6.9, "HEAD", RED, 10)
    arrow(ax, 23.0, 6.9, 22.0, 6.9, RED, lw=1.5)
    text(ax, 9, 7.0, "HEAD = 지금 내가 서 있는 곳   main = 브랜치 이름표", 10.5, NAVY, True)
    save(fig, "git_commit_chain")


def git_branch():
    fig, ax = canvas(26, 9)
    y0, y1 = 3.0, 6.5
    xs = [2, 5, 8]
    for i, x in enumerate(xs):
        commit(ax, x, y0, ["A", "B", "C"][i])
        if i:
            arrow(ax, x - 0.42, y0, xs[i - 1] + 0.42, y0, GREY, lw=1.5)
    commit(ax, 11, y0, "D", BLUE)
    arrow(ax, 10.58, y0, 8.42, y0, GREY, lw=1.5)
    for i, x in enumerate([11, 14]):
        commit(ax, x, y1, ["E", "F"][i], ORANGE)
    arrow(ax, 10.6, y1 - 0.3, 8.3, y0 + 0.3, GREY, lw=1.5)
    arrow(ax, 13.58, y1, 11.42, y1, GREY, lw=1.5)
    tag(ax, 11, 1.6, "main", GREEN, 10)
    tag(ax, 14, 7.9, "feature/profile", ORANGE, 10)
    tag(ax, 16.6, 7.9, "HEAD", RED, 10)
    arrow(ax, 16.0, 7.9, 15.55, 7.9, RED, lw=1.3)
    box(ax, 17.6, 1.2, 8, 6.6, "", "navy", fill=True)
    text(ax, 21.6, 7.1, "브랜치 = 커밋을 가리키는 이름표", 11.5, NAVY, True)
    text(ax, 21.6, 4.6, "• main 은 그대로 두고\n  새 기능을 따로 만든다\n\n• 실험이 실패하면\n  브랜치만 지우면 끝\n\n• 성공하면 main 에 병합", 10.5,
         ha="center")
    save(fig, "git_branch")


def git_merge():
    fig, ax = canvas(27, 10)
    # 왼쪽: fast-forward
    box(ax, 0.4, 0.4, 12.6, 9.2, "", "grey", fill=False)
    text(ax, 6.7, 9.0, "① Fast-forward 병합", 12.5, BLUE, True)
    text(ax, 6.7, 8.25, "main 에 새 커밋이 없을 때 → 이름표만 앞으로", 9.5, GREY)
    for i, x in enumerate([2, 4.6, 7.2, 9.8]):
        commit(ax, x, 4.8, "ABCD"[i], BLUE if i < 2 else ORANGE)
        if i:
            arrow(ax, x - 0.42, 4.8, x - 2.6 + 0.42, 4.8, GREY, lw=1.4)
    tag(ax, 4.6, 6.4, "main (전)", GREY, 9)
    tag(ax, 9.8, 6.4, "main (후)", GREEN, 9)
    arrow(ax, 5.6, 6.4, 8.7, 6.4, GREEN, lw=1.4, ls="--")
    tag(ax, 9.8, 3.3, "feature", ORANGE, 9)
    text(ax, 6.7, 1.6, "새 커밋이 생기지 않는다", 10, GREY)
    # 오른쪽: 3-way
    box(ax, 13.8, 0.4, 12.8, 9.2, "", "grey", fill=False)
    text(ax, 20.2, 9.0, "② 3-way 병합 (병합 커밋)", 12.5, BLUE, True)
    text(ax, 20.2, 8.25, "양쪽에 모두 새 커밋이 있을 때 → 둘을 합친 커밋 M", 9.5, GREY)
    commit(ax, 15.6, 4.8, "A")
    commit(ax, 18.2, 4.8, "B")
    arrow(ax, 17.78, 4.8, 16.02, 4.8, GREY, lw=1.4)
    commit(ax, 20.8, 3.2, "C")
    arrow(ax, 20.4, 3.4, 18.5, 4.5, GREY, lw=1.4)
    commit(ax, 20.8, 6.4, "E", ORANGE)
    arrow(ax, 20.4, 6.2, 18.5, 5.1, GREY, lw=1.4)
    commit(ax, 23.6, 4.8, "M", GREEN, 0.5)
    arrow(ax, 23.15, 4.55, 21.2, 3.4, GREY, lw=1.4)
    arrow(ax, 23.15, 5.05, 21.2, 6.2, GREY, lw=1.4)
    tag(ax, 23.6, 6.5, "main", GREEN, 9)
    tag(ax, 20.8, 7.6, "feature", ORANGE, 9)
    text(ax, 20.2, 1.6, "같은 줄을 양쪽에서 고쳤다면 → 충돌(conflict)", 10, RED, True)
    save(fig, "git_merge")


def git_conflict():
    fig, ax = canvas(26, 9.6)
    box(ax, 0.5, 0.5, 13, 8.6, "", "grey", fill=False)
    text(ax, 7, 8.5, "profile.md (충돌이 난 상태)", 12, NAVY, True)
    lines = [("<<<<<<< HEAD", RED), ("이름: 홍 길동", "#1f2937"), ("=======", PURPLE),
             ("이름: 홍길동 (Gildong)", "#1f2937"), (">>>>>>> feature/name", BLUE)]
    for i, (s, c) in enumerate(lines):
        ax.text(1.4, 7.2 - i * 1.1, s, fontsize=12, family=MONO, color=c, va="center",
                fontweight="bold" if s[0] in "<=>" else "normal")
    box(ax, 7.9, 5.6, 5.3, 1.7, "", "red", fill=True, lw=1)
    text(ax, 10.55, 6.45, "내 쪽 (지금 브랜치 main)", 9.5, RED, True)
    box(ax, 7.9, 2.4, 5.3, 1.7, "", "blue", fill=True, lw=1)
    text(ax, 10.55, 3.25, "들어오는 쪽 (feature/name)", 9.5, BLUE, True)
    text(ax, 7, 1.2, "표시 줄(<<<<<<<, =======, >>>>>>>)은 반드시 지운다", 10, RED)
    box(ax, 14.5, 0.5, 11, 8.6, "", "green")
    text(ax, 20, 8.5, "충돌 해결 4단계", 12.5, GREEN, True)
    steps = ["1. git status 로 충돌 파일 확인", "2. 파일을 열어 남길 내용으로 고치고\n    표시 줄 세 개를 지운다",
             "3. git add profile.md\n    (해결했다고 알림)", "4. git commit\n    (병합 커밋 완성)"]
    for i, s in enumerate(steps):
        text(ax, 15.3, 7.1 - i * 1.75, s, 10.5, ha="left")
    text(ax, 20, 0.95, "그만두려면: git merge --abort", 9.5, GREY)
    save(fig, "git_conflict")


def git_remote():
    fig, ax = canvas(27, 11)
    box(ax, 8.5, 7.4, 10, 3.2, "", "purple")
    text(ax, 13.5, 9.8, "원격 저장소  (GitHub)", 12.5, PURPLE, True)
    text(ax, 13.5, 8.5, "이름: origin", 10.5)
    box(ax, 0.5, 0.5, 9.5, 4.2, "", "blue")
    text(ax, 5.25, 3.9, "내 노트북 (로컬 저장소)", 11.5, BLUE, True)
    text(ax, 5.25, 2.2, "작업 폴더 + .git\n\n커밋은 먼저 여기에 쌓인다", 10)
    box(ax, 17, 0.5, 9.5, 4.2, "", "blue")
    text(ax, 21.75, 3.9, "학원 PC / 동료 PC", 11.5, BLUE, True)
    text(ax, 21.75, 2.2, "git clone 으로 통째로 복사\n\n(처음 한 번)", 10)
    arrow(ax, 4.0, 4.8, 9.2, 7.5, GREEN, "push\n내 커밋 올리기", 10, loff=(-1.4, 0.2))
    arrow(ax, 10.2, 7.3, 6.4, 4.8, ORANGE, "pull = fetch + merge\n남의 커밋 받아 합치기", 10, loff=(2.8, -0.3))
    arrow(ax, 17.0, 7.3, 19.6, 4.8, NAVY, "clone", 10.5, loff=(-0.9, -0.1))
    arrow(ax, 23.4, 4.8, 18.6, 7.4, GREEN, "push", 10.5, loff=(1.3, 0.3))
    text(ax, 13.5, 1.5, "fetch = 받아만 오고\n합치지는 않음", 9.5, GREY)
    save(fig, "git_remote")


def git_github_flow():
    fig, ax = canvas(27, 8)
    steps = [("1", "브랜치 만들기", "git switch -c\nfeature/x", "orange"),
             ("2", "커밋", "git add\ngit commit", "blue"),
             ("3", "push", "git push -u\norigin feature/x", "green"),
             ("4", "Pull Request", "GitHub 에서\n리뷰 요청", "purple"),
             ("5", "병합 + pull", "main 에 병합 후\ngit pull", "navy")]
    for i, (n, t, c, col) in enumerate(steps):
        x = 0.5 + i * 5.35
        box(ax, x, 1.4, 4.5, 5.2, "", col)
        ax.add_patch(Circle((x + 2.25, 5.6), 0.55, facecolor=EDGE[col], edgecolor="white"))
        text(ax, x + 2.25, 5.6, n, 12, "white", True)
        text(ax, x + 2.25, 4.3, t, 11.5, EDGE[col], True)
        text(ax, x + 2.25, 2.65, c, 9.5, family=MONO)
        if i:
            arrow(ax, x - 0.8, 4.0, x - 0.05, 4.0, GREY, lw=1.6)
    text(ax, 13.5, 7.4, "GitHub Flow: main 은 항상 동작하는 상태로, 작업은 브랜치에서", 11.5, NAVY, True)
    text(ax, 13.5, 0.6, "Pull Request(PR) = \"제 브랜치를 main 에 합쳐 주세요\" 라는 요청 + 코드 리뷰 공간", 10, GREY)
    save(fig, "git_github_flow")


def git_undo():
    fig, ax = canvas(27, 11)
    text(ax, 13.5, 10.4, "상황별 되돌리기 지도", 13.5, NAVY, True)
    rows = [("파일을 고쳤는데 고치기 전으로 돌리고 싶다", "git restore 파일", "아직 add 전", "orange", "주의: 고친 내용이 사라진다"),
            ("add 를 취소하고 싶다 (내용은 유지)", "git restore --staged 파일", "add 후, commit 전", "blue", "안전"),
            ("방금 커밋의 메시지/내용을 고치고 싶다", "git commit --amend", "push 전", "green", "push 한 뒤에는 쓰지 않는다"),
            ("이미 push 한 커밋을 취소하고 싶다", "git revert 커밋", "push 후", "purple", "취소 커밋을 새로 만든다 (안전)"),
            ("내 PC의 최근 커밋을 아예 없애고 싶다", "git reset --hard HEAD~1", "push 전", "red", "위험: 되돌릴 수 없다")]
    text(ax, 5.8, 9.3, "이럴 때", 10.5, GREY, True)
    text(ax, 14.0, 9.3, "이 명령", 10.5, GREY, True)
    text(ax, 19.3, 9.3, "언제", 10.5, GREY, True)
    text(ax, 23.7, 9.3, "특징", 10.5, GREY, True)
    for i, (s, cmd, when, c, note) in enumerate(rows):
        y = 7.7 - i * 1.7
        box(ax, 0.4, y, 10.8, 1.3, s, "grey", 10, fill=False)
        arrow(ax, 11.3, y + 0.65, 11.9, y + 0.65, EDGE[c], lw=1.5)
        box(ax, 12.0, y, 6.0, 1.3, "", c)
        ax.text(15.0, y + 0.65, cmd, ha="center", va="center", fontsize=10, family=MONO,
                color=EDGE[c], fontweight="bold")
        text(ax, 19.3, y + 0.65, when, 9.5)
        text(ax, 23.7, y + 0.65, note, 9, RED if c in ("red", "orange") else "#374151")
    save(fig, "git_undo")


# =====================================================================  Docker
def docker_why():
    fig, ax = canvas(27, 10)
    box(ax, 0.4, 0.4, 12.6, 9.2, "", "red")
    text(ax, 6.7, 8.9, "Docker 가 없을 때", 13, RED, True)
    box(ax, 1.2, 4.6, 5.2, 3.4, "내 PC\n\nPython 3.13\nWindows 11\nlib 3.1", "green", 9.5, fill=False)
    box(ax, 7.2, 4.6, 5.2, 3.4, "서버 / 친구 PC\n\nPython 3.9\nUbuntu\nlib 2.0", "red", 9.5, fill=False)
    arrow(ax, 6.5, 6.3, 7.1, 6.3, GREY)
    text(ax, 3.8, 3.8, "잘 된다 ✔" if False else "잘 된다 (O)", 10.5, GREEN, True)
    text(ax, 9.8, 3.8, "오류가 난다 (X)", 10.5, RED, True)
    text(ax, 6.7, 1.8, "\"제 컴퓨터에서는 되는데요...\"\n설치 순서·버전·OS 차이 때문", 10.5, RED)
    box(ax, 14, 0.4, 12.6, 9.2, "", "green")
    text(ax, 20.3, 8.9, "Docker 가 있을 때", 13, GREEN, True)
    box(ax, 17.3, 5.8, 6, 2.2, "이미지\n(앱 + Python + 라이브러리 + 설정)", "blue", 9.5, True)
    for i, n in enumerate(["내 PC", "서버", "친구 PC"]):
        x = 14.8 + i * 4
        box(ax, x, 2.4, 3.4, 1.9, n + "\n컨테이너", "green", 9.5, fill=False)
        arrow(ax, 20.3, 5.75, x + 1.7, 4.35, GREY, lw=1.3)
    text(ax, 20.3, 1.2, "같은 이미지 → 어디서나 같은 결과", 11, GREEN, True)
    save(fig, "docker_why")


def docker_container_analogy():
    fig, ax = canvas(26, 8)
    box(ax, 0.5, 0.5, 12, 7, "", "orange")
    text(ax, 6.5, 6.8, "화물 컨테이너 (실제 세계)", 12.5, ORANGE, True)
    text(ax, 6.5, 3.6, "무엇을 담았든 크기·모양이 같다\n→ 배·기차·트럭 어디에나 그대로 싣는다\n\n"
                       "내용물이 바뀌어도\n운반 방법은 바뀌지 않는다", 10.5)
    box(ax, 13.5, 0.5, 12, 7, "", "blue")
    text(ax, 19.5, 6.8, "Docker 컨테이너 (소프트웨어)", 12.5, BLUE, True)
    text(ax, 19.5, 3.6, "Python 앱이든 DB 든 Java 든\n→ docker run 한 줄로 똑같이 실행\n\n"
                        "노트북·서버·클라우드\n어디에서든 같은 방법으로 실행", 10.5)
    save(fig, "docker_container_analogy")


def docker_vm_vs_container():
    fig, ax = canvas(27, 11)
    # VM
    text(ax, 6.7, 10.4, "가상 머신 (VM)", 13, PURPLE, True)
    box(ax, 0.5, 0.5, 12.4, 1.2, "하드웨어 (내 PC)", "grey", 10)
    box(ax, 0.5, 1.9, 12.4, 1.2, "호스트 OS (Windows)", "grey", 10)
    box(ax, 0.5, 3.3, 12.4, 1.2, "하이퍼바이저", "purple", 10)
    for i in range(3):
        x = 0.5 + i * 4.2
        box(ax, x, 4.7, 4.0, 1.7, "게스트 OS 전체\n(수 GB)", "red", 9.5, True)
        box(ax, x, 6.6, 4.0, 1.2, "라이브러리", "orange", 9.5)
        box(ax, x, 8.0, 4.0, 1.2, f"앱 {'ABC'[i]}", "green", 10, True)
    # Container
    text(ax, 20.3, 10.4, "컨테이너 (Docker)", 13, BLUE, True)
    box(ax, 14.1, 0.5, 12.4, 1.2, "하드웨어 (내 PC)", "grey", 10)
    box(ax, 14.1, 1.9, 12.4, 1.2, "호스트 OS (리눅스 커널 공유)", "grey", 10)
    box(ax, 14.1, 3.3, 12.4, 1.2, "Docker 엔진", "blue", 10, True)
    for i in range(3):
        x = 14.1 + i * 4.2
        box(ax, x, 4.7, 4.0, 1.2, "라이브러리", "orange", 9.5)
        box(ax, x, 6.1, 4.0, 1.2, f"앱 {'ABC'[i]}", "green", 10, True)
    text(ax, 20.3, 8.6, "OS 를 통째로 넣지 않는다\n→ 가볍다(수십~수백 MB)\n→ 몇 초 만에 켜진다", 10.5, BLUE)
    save(fig, "docker_vm_vs_container")


def docker_image_container():
    fig, ax = canvas(26, 9)
    box(ax, 0.6, 2.2, 7.4, 5.0, "", "blue")
    text(ax, 4.3, 6.4, "이미지 (Image)", 13, BLUE, True)
    text(ax, 4.3, 4.3, "실행에 필요한 모든 것을\n담은 읽기 전용 꾸러미\n\n= 붕어빵 틀\n= 설계도 / 클래스", 10.5)
    for i in range(3):
        y = 6.0 - i * 2.0
        box(ax, 17.0, y, 8.4, 1.6, f"컨테이너 {i + 1}  (web{i + 1})   실행 중", "green", 10.5)
        arrow(ax, 8.1, 4.7, 16.9, y + 0.8, GREEN, lw=1.5)
    text(ax, 12.4, 6.9, "docker run", 12, GREEN, True, family=MONO)
    text(ax, 21.2, 8.3, "컨테이너 (Container)", 13, GREEN, True)
    text(ax, 21.2, 1.0, "이미지로 찍어 낸 실행 중인 프로그램 = 붕어빵 / 객체\n하나의 이미지로 여러 개를 만들 수 있고, 각자 따로 동작한다", 9.5)
    text(ax, 4.3, 1.4, "docker pull · docker build 로 얻는다", 9.5, GREY)
    save(fig, "docker_image_container")


def docker_architecture():
    fig, ax = canvas(27, 10)
    box(ax, 0.4, 0.4, 7, 9.2, "", "orange")
    text(ax, 3.9, 8.9, "클라이언트", 12.5, ORANGE, True)
    text(ax, 3.9, 8.2, "(내가 명령을 치는 곳)", 9, GREY)
    for i, c in enumerate(["docker pull", "docker run", "docker build", "docker ps"]):
        box(ax, 1.0, 6.4 - i * 1.5, 5.8, 1.1, "", "orange", fill=False)
        ax.text(3.9, 6.95 - i * 1.5, c, ha="center", va="center", fontsize=10.5, family=MONO)
    box(ax, 9.0, 0.4, 9.6, 9.2, "", "blue")
    text(ax, 13.8, 8.9, "Docker 호스트", 12.5, BLUE, True)
    text(ax, 13.8, 8.2, "(Docker Desktop 안의 리눅스)", 9, GREY)
    box(ax, 9.6, 6.3, 8.4, 1.3, "Docker 엔진 (daemon)", "blue", 10.5, True)
    text(ax, 11.6, 5.4, "이미지", 10.5, BLUE, True)
    for i, n in enumerate(["nginx", "python", "my-flask"]):
        box(ax, 9.8, 4.0 - i * 1.25, 3.6, 1.0, n, "blue", 9.5, fill=False)
    text(ax, 16.0, 5.4, "컨테이너", 10.5, GREEN, True)
    for i, n in enumerate(["web1", "web2", "db"]):
        box(ax, 14.2, 4.0 - i * 1.25, 3.6, 1.0, n, "green", 9.5)
    arrow(ax, 13.45, 3.0, 14.15, 3.0, GREEN, lw=1.3)
    box(ax, 20.2, 0.4, 6.4, 9.2, "", "purple")
    text(ax, 23.4, 8.9, "레지스트리", 12.5, PURPLE, True)
    text(ax, 23.4, 8.2, "(이미지 창고)", 9, GREY)
    box(ax, 20.8, 4.2, 5.2, 2.6, "Docker Hub\nhub.docker.com\n\nnginx, python,\npostgres, redis ...", "purple", 9.5, fill=False)
    arrow(ax, 7.0, 6.95, 9.55, 6.95, ORANGE, "명령", 9.5, loff=(0, 0.4))
    arrow(ax, 20.7, 6.4, 18.05, 7.1, PURPLE, "pull", 10, loff=(0, 0.45))
    arrow(ax, 18.05, 6.55, 20.7, 5.4, GREY, "push", 9.5, loff=(0.1, -0.5))
    save(fig, "docker_architecture")


def docker_lifecycle():
    fig, ax = canvas(27, 9)
    st = [("이미지", 0.4, "blue"), ("Created\n(만들어짐)", 6.0, "grey"), ("Running\n(실행 중)", 11.6, "green"),
          ("Exited\n(멈춤)", 17.2, "orange"), ("삭제됨", 22.8, "red")]
    for s, x, c in st:
        box(ax, x, 3.4, 3.8, 2.2, s, c, 11, True)
    arrow(ax, 4.25, 4.5, 5.95, 4.5, GREY, "create", 9, loff=(0, 0.4))
    arrow(ax, 9.85, 4.5, 11.55, 4.5, GREY, "start", 9, loff=(0, 0.4))
    arrow(ax, 15.45, 4.8, 17.15, 4.8, ORANGE, "stop", 9.5, loff=(0, 0.4))
    arrow(ax, 17.15, 4.1, 15.45, 4.1, GREEN, "start", 9.5, loff=(0, -0.45))
    arrow(ax, 21.05, 4.5, 22.75, 4.5, RED, "rm", 9.5, loff=(0, 0.4))
    arrow(ax, 2.3, 5.65, 13.5, 5.65, GREEN, "docker run = create + start", 11, rad=-0.35, loff=(0, 2.25))
    arrow(ax, 13.5, 3.35, 24.7, 3.35, RED, "docker rm -f  (실행 중이어도 강제로 삭제)", 10, rad=0.3,
          loff=(0, -2.0), lbold=False)
    save(fig, "docker_lifecycle")


def docker_port():
    fig, ax = canvas(26, 8.5)
    box(ax, 0.5, 0.5, 25, 7.5, "", "grey", fill=False)
    text(ax, 3.2, 7.4, "내 PC (호스트)", 11.5, NAVY, True)
    box(ax, 1.2, 2.7, 5.4, 3.0, "브라우저\n\nlocalhost:8080", "orange", 10.5)
    box(ax, 13.0, 1.2, 11.8, 5.6, "", "blue")
    text(ax, 18.9, 6.2, "컨테이너 web1 (따로 떨어진 작은 컴퓨터)", 10.5, BLUE, True)
    box(ax, 18.2, 2.3, 5.8, 2.8, "nginx\n80번 포트에서 대기", "green", 10.5)
    ax.add_patch(Circle((9.8, 4.2), 0.55, facecolor=ORANGE, edgecolor="white"))
    text(ax, 9.8, 4.2, "8080", 8, "white", True)
    ax.add_patch(Circle((13.0, 4.2), 0.55, facecolor=GREEN, edgecolor="white"))
    text(ax, 13.0, 4.2, "80", 9, "white", True)
    arrow(ax, 6.7, 4.2, 9.2, 4.2, ORANGE)
    arrow(ax, 10.4, 4.2, 12.4, 4.2, NAVY, lw=2.2)
    arrow(ax, 13.6, 4.0, 18.1, 3.7, GREEN)
    ax.text(10.6, 1.3, "-p 8080:80", ha="center", va="center", fontsize=14, family=MONO, color=NAVY,
            fontweight="bold")
    text(ax, 10.6, 0.75, "(내 PC 포트 : 컨테이너 포트)", 9, GREY)
    save(fig, "docker_port")


def docker_volume():
    fig, ax = canvas(27, 10)
    box(ax, 0.4, 0.4, 26.2, 9.2, "", "grey", fill=False)
    text(ax, 13.5, 9.0, "컨테이너를 지우면 그 안의 파일도 사라진다 → 지켜야 할 데이터는 밖에 둔다", 11.5, NAVY, True)
    box(ax, 9.5, 4.8, 8, 3.2, "", "blue")
    text(ax, 13.5, 7.4, "컨테이너", 11, BLUE, True)
    box(ax, 10.1, 5.2, 3.2, 1.4, "/usr/share/\nnginx/html", "grey", 8.5, fill=False)
    box(ax, 13.8, 5.2, 3.2, 1.4, "/var/lib/\npostgresql", "grey", 8.5, fill=False)
    box(ax, 0.9, 1.0, 8.2, 3.0, "", "orange")
    text(ax, 5.0, 3.5, "① 바인드 마운트", 11, ORANGE, True)
    text(ax, 5.0, 2.45, "내 PC 폴더를 그대로 연결", 9)
    text(ax, 5.0, 1.75, "C:\\...\\html <-> /usr/share/nginx/html", 8.5, family=MONO)
    box(ax, 17.9, 1.0, 8.2, 3.0, "", "green")
    text(ax, 22.0, 3.5, "② 볼륨 (volume)", 11, GREEN, True)
    text(ax, 22.0, 2.1, "Docker 가 관리하는 저장 공간\npgdata  ↔  /var/lib/postgresql", 9)
    arrow(ax, 6.5, 4.05, 11.0, 5.15, ORANGE, style="<|-|>")
    arrow(ax, 20.5, 4.05, 15.9, 5.15, GREEN, style="<|-|>")
    text(ax, 5.0, 0.6, "소스 코드·설정 파일 (바로 고쳐 보기)", 8.8, GREY)
    text(ax, 22.0, 0.6, "DB 데이터처럼 계속 남겨야 할 것", 8.8, GREY)
    text(ax, 13.5, 3.0, "-v 왼쪽:오른쪽\n(밖 : 컨테이너 안)", 10, NAVY, True)
    save(fig, "docker_volume")


def docker_layers():
    fig, ax = canvas(27, 10.5)
    text(ax, 6.5, 10.0, "Dockerfile", 12.5, NAVY, True)
    lines = ["FROM python:3.13-slim", "WORKDIR /app", "COPY requirements.txt .", "RUN pip install -r ...",
             "COPY . .", "CMD [\"python\", \"app.py\"]"]
    cols = ["grey", "blue", "blue", "orange", "green", "purple"]
    for i, (l, c) in enumerate(zip(lines, cols)):
        y = 8.6 - i * 1.4
        box(ax, 0.5, y, 12, 1.1, "", c, fill=False)
        ax.text(0.9, y + 0.55, f"{'①②③④⑤⑥'[i]}  {l}", va="center", fontsize=10.5, family=MONO)
    text(ax, 20, 10.0, "이미지 = 레이어를 쌓은 것", 12.5, NAVY, True)
    labels = ["python:3.13-slim (바탕)", "WORKDIR /app", "requirements.txt", "설치된 Flask (약 15MB)",
              "app.py 등 소스 코드", "실행 명령 (설정)"]
    for i, (l, c) in enumerate(zip(labels, cols)):
        y = 0.9 + i * 1.3
        box(ax, 14.5, y, 11, 1.1, f"{'①②③④⑤⑥'[i]}  {l}", c, 10, True)
    text(ax, 20, 9.0, "한 줄 = 레이어 하나, 아래부터 위로 쌓인다", 9.5, GREY)
    arrow(ax, 12.8, 5.2, 14.2, 5.2, NAVY, "", lw=1.6)
    tag(ax, 6.5, 0.4, "app.py 만 고치면 → COPY . . 부터만 다시 빌드 (나머지는 CACHED)", GREEN, 9.5)
    save(fig, "docker_layers")


def docker_build_flow():
    fig, ax = canvas(27, 6.5)
    st = [("Dockerfile\n+ 소스 코드", "orange"), ("이미지\nmy-flask:1.0", "blue"), ("컨테이너\n실행 중", "green"),
          ("Docker Hub\n(공유)", "purple")]
    for i, (s, c) in enumerate(st):
        box(ax, 0.5 + i * 6.8, 1.6, 5.2, 3.0, s, c, 11.5, True)
    for i, c in enumerate(["docker build", "docker run", "docker push"]):
        x = 5.7 + i * 6.8
        arrow(ax, x + 0.05, 3.1, x + 1.55, 3.1, NAVY)
        ax.text(x + 0.8, 5.2, c, ha="center", fontsize=10.5, family=MONO, color=NAVY, fontweight="bold")
    text(ax, 13.5, 0.7, "설계도(Dockerfile) → 틀(이미지) → 붕어빵(컨테이너)", 10.5, GREY)
    save(fig, "docker_build_flow")


def docker_compose():
    fig, ax = canvas(27, 10.5)
    box(ax, 0.4, 2.0, 7.6, 7.8, "", "orange")
    text(ax, 4.2, 9.2, "compose.yaml", 12, ORANGE, True)
    yaml = ["services:", "  web:", "    build: .", "    ports:", "      - \"8000:5000\"", "  redis:",
            "    image: redis:8-alpine", "    volumes:", "      - redis-data:/data"]
    for i, l in enumerate(yaml):
        ax.text(0.9, 8.4 - i * 0.68, l, fontsize=9.5, family=MONO, va="center")
    arrow(ax, 8.1, 5.9, 10.0, 5.9, NAVY, "docker\ncompose up", 9.5, loff=(0, 1.0))
    box(ax, 10.2, 2.0, 16.4, 7.8, "", "blue")
    text(ax, 18.4, 9.2, "네트워크 05_compose_default (자동 생성)", 11, BLUE, True)
    box(ax, 11.0, 4.6, 6.2, 3.4, "web\n(Flask 앱)\n\n:5000", "green", 10.5, True)
    box(ax, 19.6, 4.6, 6.2, 3.4, "redis\n(방문자 수 저장)\n\n:6379", "red", 10.5, True)
    arrow(ax, 17.25, 6.3, 19.55, 6.3, NAVY, "redis:6379", 9, loff=(0, 0.45))
    text(ax, 18.4, 3.6, "서비스 이름이 곧 주소 (host=\"redis\")", 9.5, NAVY)
    box(ax, 19.6, 2.3, 6.2, 1.0, "볼륨 redis-data", "green", 9.5, fill=False)
    arrow(ax, 22.7, 3.35, 22.7, 4.55, GREEN, lw=1.3, style="<|-|>")
    box(ax, 11.0, 0.2, 6.2, 1.2, "브라우저 localhost:8000", "orange", 9.5)
    arrow(ax, 14.1, 1.45, 14.1, 4.55, ORANGE, lw=1.4)
    text(ax, 4.2, 1.1, "명령 한 줄로 여러 컨테이너를\n함께 만들고·켜고·끈다", 9.5, GREY)
    save(fig, "docker_compose")


def final_workflow():
    fig, ax = canvas(27, 9)
    box(ax, 0.4, 0.4, 8.2, 8.2, "", "blue")
    text(ax, 4.5, 7.9, "개발자 A의 PC", 12, BLUE, True)
    text(ax, 4.5, 4.4, "1. 코드 수정\n2. docker compose up\n    로 확인\n3. git commit\n4. git push", 10.5)
    box(ax, 9.4, 2.4, 8.2, 4.2, "", "purple")
    text(ax, 13.5, 5.8, "GitHub", 12.5, PURPLE, True)
    text(ax, 13.5, 4.1, "소스 코드\n+ Dockerfile\n+ compose.yaml", 10.5)
    box(ax, 18.4, 0.4, 8.2, 8.2, "", "green")
    text(ax, 22.5, 7.9, "개발자 B / 서버", 12, GREEN, True)
    text(ax, 22.5, 4.4, "1. git clone\n    (또는 git pull)\n2. docker compose up\n\n→ A와 똑같이 실행!", 10.5)
    arrow(ax, 8.7, 4.6, 9.3, 4.6, GREEN, "push", 9.5, loff=(0, 0.45))
    arrow(ax, 17.7, 4.6, 18.3, 4.6, ORANGE, "clone", 9.5, loff=(0, 0.45))
    text(ax, 13.5, 1.2, "Git = 코드를 공유   Docker = 실행 환경을 공유", 11, NAVY, True)
    save(fig, "final_workflow")


# =====================================================================  더한 그림 (2026-11-27)
def git_fetch_pull():
    """fetch 는 origin/main 만 옮기고, pull 은 내 main(과 파일)까지 옮긴다."""
    fig, ax = canvas(27, 11.5)
    text(ax, 13.5, 11.0, "git fetch 와 git pull 은 '어디까지' 바꾸느냐가 다르다", 12, NAVY, True)
    rows = [(8.1, "① fetch 전", False, False,
             "학원 PC 가 GitHub 에 C 를 올렸다.\n집 노트북은 아직 C 를 모른다."),
            (4.75, "② git fetch 후", True, False,
             "C 를 받아 왔지만 내 main 과 파일은 그대로(B).\ngit status → behind 'origin/main' by 1 commit"),
            (1.4, "③ git pull 후", True, True,
             "pull = fetch + merge.\n내 main 도 C 로 옮겨 가고 파일도 바뀐다.")]
    for y, title, fetched, pulled, note in rows:
        box(ax, 0.4, y - 1.3, 26.2, 2.9, "", "grey", fill=False, lw=1.2)
        text(ax, 2.6, y + 0.1, title, 11, NAVY, True)
        for i, lab in enumerate(["A", "B"]):
            commit(ax, 6.0 + i * 2.6, y, lab)
            if i:
                arrow(ax, 6.0 + i * 2.6 - 0.42, y, 6.0 + (i - 1) * 2.6 + 0.42, y, GREY, lw=1.4)
        if fetched:
            commit(ax, 11.2, y, "C", ORANGE)
            arrow(ax, 10.78, y, 9.02, y, GREY, lw=1.4)
        tag(ax, 11.2 if fetched else 8.6, y + 0.95, "origin/main", PURPLE, 8.5)
        tag(ax, 11.2 if pulled else 8.6, y - 0.95, "main (내 것)", GREEN, 8.5)
        text(ax, 13.6, y, note, 10, ha="left")
    save(fig, "git_fetch_pull")


def git_push_rejected():
    """먼저 push 한 사람이 있으면 내 push 는 거절된다 → pull 로 합친 뒤 push."""
    fig, ax = canvas(27, 11)
    box(ax, 8.6, 7.3, 9.8, 3.2, "", "purple")
    text(ax, 13.5, 9.9, "GitHub (origin)", 11.5, PURPLE, True)
    commit(ax, 11.3, 8.5, "B")
    commit(ax, 14.0, 8.5, "X", ORANGE)
    arrow(ax, 13.58, 8.5, 11.72, 8.5, GREY, lw=1.4)
    text(ax, 16.4, 8.5, "학원 PC 가\n먼저 올림", 9, ORANGE)
    box(ax, 0.4, 0.5, 9.4, 4.6, "", "blue")
    text(ax, 5.1, 4.4, "집 노트북 (my-diary)", 11, BLUE, True)
    commit(ax, 3.8, 2.8, "B")
    commit(ax, 6.5, 2.8, "Y", GREEN)
    arrow(ax, 6.08, 2.8, 4.22, 2.8, GREY, lw=1.4)
    text(ax, 5.1, 1.3, "X 를 모른 채 Y 를 커밋", 9.5, GREY)
    box(ax, 17.2, 0.5, 9.4, 4.6, "", "orange")
    text(ax, 21.9, 4.4, "학원 PC (my-diary-2)", 11, ORANGE, True)
    commit(ax, 20.6, 2.8, "B")
    commit(ax, 23.3, 2.8, "X", ORANGE)
    arrow(ax, 22.88, 2.8, 21.02, 2.8, GREY, lw=1.4)
    arrow(ax, 22.0, 5.1, 16.4, 7.3, ORANGE, "① push 성공", 10, loff=(1.6, 0.1))
    arrow(ax, 6.2, 5.1, 9.6, 7.3, RED, "② push 거절!\n[rejected] (fetch first)", 10, loff=(-3.0, 0.4))
    ax.plot([8.0], [6.25], marker="x", markersize=16, color=RED, mew=3)
    box(ax, 10.4, 0.5, 6.2, 5.6, "", "green")
    text(ax, 13.5, 5.4, "해결 순서", 11, GREEN, True)
    text(ax, 13.5, 2.9, "③ git pull\n(X 를 받아 Y 와 병합)\n\n④ git push", 10.5)
    save(fig, "git_push_rejected")


def docker_image_name():
    """이미지 이름 읽는 법: [레지스트리/][계정/]이름[:태그]"""
    fig, ax = canvas(26, 8.5)
    text(ax, 13, 8.0, "이미지 이름 읽는 법", 12.5, NAVY, True)
    parts = [("docker.io/", "grey", "레지스트리 주소\n(생략하면 Docker Hub)"),
             ("library/", "purple", "만든 사람(계정)\n(공식 이미지는 생략)"),
             ("nginx", "blue", "이미지 이름\n(프로그램 이름)"),
             (":latest", "orange", "태그 = 버전\n(생략하면 latest)")]
    widths = [5.4, 4.4, 3.6, 4.4]
    x = 0.8
    for (s, col, note), w in zip(parts, widths):
        box(ax, x, 4.4, w, 1.9, "", col)
        ax.text(x + w / 2, 5.35, s, ha="center", va="center", fontsize=15, family=MONO, color=EDGE[col],
                fontweight="bold")
        text(ax, x + w / 2, 3.1, note, 9.5)
        x += w + 0.3
    box(ax, 20.6, 2.0, 4.8, 4.3, "", "green")
    text(ax, 23.0, 5.7, "그래서", 10.5, GREEN, True)
    ax.text(23.0, 3.9, "nginx\n=\nnginx:latest", ha="center", va="center", fontsize=10.5, family=MONO,
            linespacing=1.35)
    text(ax, 23.0, 2.45, "같은 이미지", 9.5, GREY)
    text(ax, 13, 1.0, "예: postgres:18 → postgres 18 버전   ·   python:3.13-slim → python 3.13 의 작은(slim) 판",
         9.5, GREY)
    save(fig, "docker_image_name")


def docker_run_anatomy():
    """docker run -d -p 8080:80 --name web1 nginx 를 조각내어 읽기"""
    fig, ax = canvas(27, 8.5)
    text(ax, 13.5, 8.0, "docker run 명령 한 줄 뜯어 보기", 12.5, NAVY, True)
    parts = [("docker run", "navy", "이미지로\n컨테이너를 만들고\n실행해라"),
             ("-d", "grey", "뒤에서 실행\n(터미널을\n돌려받는다)"),
             ("-p 8080:80", "orange", "내 PC 8080 →\n컨테이너 80\n(문 연결)"),
             ("--name web1", "green", "컨테이너 이름\n(안 주면 아무\n이름이 붙는다)"),
             ("nginx", "blue", "어떤 이미지로?\n(맨 끝에 쓴다)")]
    widths = [5.0, 2.4, 5.0, 5.6, 3.6]
    x = 1.0
    for (s, col, note), w in zip(parts, widths):
        box(ax, x, 4.6, w, 1.8, "", col)
        ax.text(x + w / 2, 5.5, s, ha="center", va="center", fontsize=13.5, family=MONO, color=EDGE[col],
                fontweight="bold")
        text(ax, x + w / 2, 3.0, note, 9.5)
        x += w + 0.35
    text(ax, 13.5, 0.9, "옵션(-d, -p, --name ...)은 순서를 바꿔도 되지만, 이미지 이름은 항상 맨 끝", 10.5, RED, True)
    save(fig, "docker_run_anatomy")


if __name__ == "__main__":
    for fn in [git_why, git_vs_github, git_three_areas, git_file_status, git_commit_chain, git_branch,
               git_merge, git_conflict, git_remote, git_github_flow, git_undo,
               docker_why, docker_container_analogy, docker_vm_vs_container, docker_image_container,
               docker_architecture, docker_lifecycle, docker_port, docker_volume, docker_layers,
               docker_build_flow, docker_compose, final_workflow,
               git_fetch_pull, git_push_rejected, docker_image_name, docker_run_anatomy]:
        fn()
