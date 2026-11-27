# 1장. Docker 시작하기

## 학습 목표

- Docker 가 해결하는 문제("내 컴퓨터에서는 되는데…")를 설명할 수 있다.
- 가상 머신과 컨테이너의 차이를 그림으로 설명할 수 있다.
- 이미지와 컨테이너의 관계를 말할 수 있다.
- Docker Desktop 을 설치하고 첫 컨테이너(hello-world)를 실행한다.

## 1-1. Docker 는 왜 필요할까?

내 컴퓨터에서 잘 돌던 프로그램을 친구에게 보냈더니 실행이 안 된다. 흔한 일이다.

![Docker 가 없을 때와 있을 때](../images/docker_why.png)

원인은 대부분 **실행 환경의 차이**다.

- 파이썬·자바 같은 언어의 **버전**이 다르다.
- 필요한 **라이브러리**가 없거나 버전이 다르다.
- **운영체제**(Windows, macOS, 리눅스)가 다르다.
- 데이터베이스 같은 **다른 프로그램**의 설치·설정이 다르다.

Docker 는 프로그램과 **그 프로그램이 돌아가는 데 필요한 모든 것**(언어, 라이브러리, 설정)을 **하나의 상자(이미지)** 에 담는다. 상자째 옮기면 어느 컴퓨터에서든 **똑같이** 실행된다.

![화물 컨테이너 비유](../images/docker_container_analogy.png)

이름도 여기서 왔다. 화물선의 **컨테이너**는 안에 무엇이 들었든 규격이 같아서 어떤 배·트럭에도 그대로 실린다. Docker 컨테이너도 안에 무엇이 들었든 `docker run` 한 줄로 똑같이 실행된다.

### Docker 를 쓰면 좋은 점

| 상황 | Docker 없이 | Docker 로 |
|---|---|---|
| DB 설치 | 설치 파일 받기 → 설치 마법사 → 설정… (30분) | `docker run postgres` (1분) |
| 다 쓴 프로그램 지우기 | 제거해도 찌꺼기가 남음 | `docker rm` 한 번이면 깨끗 |
| 버전 여러 개 | 파이썬 3.9 와 3.13 을 같이 깔기 어려움 | 컨테이너마다 다른 버전을 동시에 |
| 팀원 개발 환경 | 사람마다 설치 순서가 달라 오류 | 같은 이미지 → 같은 환경 |
| 서버 배포 | 서버에 하나하나 다시 설치 | 같은 이미지를 서버에서 실행 |

## 1-2. 가상 머신(VM)과 컨테이너

"컴퓨터 안의 또 다른 컴퓨터" 라는 점에서 Docker 는 **가상 머신(VirtualBox, VMware 등)** 과 비슷해 보인다. 하지만 구조가 다르다.

![가상 머신과 컨테이너 비교](../images/docker_vm_vs_container.png)

| 구분 | 가상 머신 | 컨테이너 |
|---|---|---|
| 안에 든 것 | **운영체제 전체** + 앱 | 앱 + 필요한 라이브러리만 |
| 크기 | 수 GB | 수십~수백 MB |
| 켜지는 시간 | 수십 초 ~ 몇 분 | 1~2초 |
| 한 PC 에 띄울 수 있는 수 | 몇 개 | 수십 개 |

컨테이너는 운영체제의 핵심(리눅스 커널)을 **함께 나눠 쓰고**, 각자 자기만의 파일·프로세스·네트워크 공간을 가진다. 그래서 가볍고 빠르다.

> **Windows 에서는?** 컨테이너는 리눅스 커널이 필요하다. Docker Desktop 은 Windows 안에 **WSL 2**(Windows 안의 작은 리눅스)를 켜고 그 위에서 컨테이너를 실행한다. 사용자는 신경 쓰지 않아도 된다.

## 1-3. 꼭 알아야 할 용어: 이미지와 컨테이너

Docker 를 배울 때 가장 중요한 두 단어다.

![이미지와 컨테이너](../images/docker_image_container.png)

| 용어 | 설명 | 비유 |
|---|---|---|
| **이미지** (image) | 프로그램 실행에 필요한 모든 것을 담은 **읽기 전용 꾸러미** | 붕어빵 **틀**, 클래스 |
| **컨테이너** (container) | 이미지를 실행한 것. **실제로 돌아가는 프로그램** | 틀로 찍어 낸 **붕어빵**, 객체 |

- 이미지 하나로 컨테이너를 **여러 개** 만들 수 있다. 각 컨테이너는 서로 영향을 주지 않는다.
- 컨테이너 안에서 파일을 바꿔도 **이미지는 바뀌지 않는다.**
- 이미지는 **Docker Hub** 같은 창고(레지스트리)에서 받아 오거나(`pull`), 직접 만든다(`build`, 4장).

## 1-4. Docker 의 구조

![Docker 의 구조: 클라이언트, 엔진, 레지스트리](../images/docker_architecture.png)

1. 내가 터미널에 `docker run nginx` 같은 명령을 친다. (**클라이언트**)
2. 명령은 **Docker 엔진**(daemon, 백그라운드 프로그램)에게 전달된다. 실제 일은 엔진이 한다.
3. 엔진은 내 PC 에 `nginx` 이미지가 없으면 **Docker Hub**(https://hub.docker.com)에서 받아 온다.
4. 이미지로 컨테이너를 만들어 실행한다.

> **알아 두기** Docker Desktop 이 **꺼져 있으면** 엔진도 꺼져 있다. 그때 `docker` 명령을 치면 `failed to connect to the docker API` 같은 오류가 난다. 먼저 Docker Desktop 을 실행하고 고래 아이콘이 **Engine running** 이 될 때까지 기다린다.

## 1-5. Docker Desktop 설치

1. https://www.docker.com/products/docker-desktop 에서 **Download for Windows - AMD64** 를 누른다. (대부분의 PC. ARM 노트북이면 ARM64)
2. 받은 `Docker Desktop Installer.exe` 를 실행한다. "이 앱이 디바이스를 변경하도록 허용하시겠어요?" 에는 **예**.
3. 설정 화면에서 **Use WSL 2 instead of Hyper-V (recommended)** 가 체크되어 있는지 확인하고 **OK**. 설치에 몇 분 걸린다.
4. **Close and restart**(또는 Close) 가 나오면 눌러서 PC 를 **다시 시작**한다.
5. 시작 메뉴에서 **Docker Desktop** 을 실행한다.
   - 서비스 약관(Subscription Service Agreement) → **Accept**
   - 설정 추천 화면 → **Use recommended settings** → Finish
   - 로그인·설문 화면 → **Skip** (또는 **Continue without signing in**). 계정 없이도 이 교안의 실습을 모두 할 수 있다.
6. Docker Desktop 창 왼쪽 아래에 **Engine running**(초록) 이 보이고, 작업 표시줄 오른쪽 아래(^ 를 누르면 보이는 곳)에 **고래 아이콘**이 생기면 준비 완료.

![Docker Desktop 첫 화면. 왼쪽 아래 Engine running 이 보이면 명령을 쳐도 된다](../images/scr_dk_engine.png)

왼쪽 메뉴의 **Containers**(컨테이너), **Images**(이미지), **Volumes**(볼륨)는 앞으로 명령으로 만든 것을 **눈으로 확인**하는 곳이다. 오른쪽 위의 동그란 계정 단추는 로그인하지 않으면 **Sign in** 으로 보인다(그림은 가렸다). 로그인하지 않아도 된다.

> 설치 중 **WSL 2 설치·업데이트가 필요하다**는 안내가 나오면, 시작 메뉴에서 PowerShell 을 **오른쪽 클릭 → 관리자 권한으로 실행** 하고 `wsl --install` (이미 있으면 `wsl --update`)을 실행한 뒤 재부팅한다. `Virtualization support not detected` 가 나오면 BIOS 에서 가상화(Virtualization)를 켜야 한다. (부록 C)

> **매번 할 일** 수업을 시작할 때마다 **Docker Desktop 을 먼저 실행**하고, Engine running 이 될 때까지(보통 10~30초) 기다린 다음 명령을 친다. PC 를 켤 때 자동으로 실행되게 하려면 Docker Desktop 의 **Settings → General → Start Docker Desktop when you sign in** 을 체크한다.

설치를 확인한다. **VS Code 터미널**(또는 PowerShell)을 **새로 열고** 입력한다. (설치 전부터 열려 있던 창은 `docker` 명령을 못 찾을 수 있다)

**[PS]**

```powershell
docker --version
docker compose version
```

```text
Docker version 29.9.3, build 5457199
Docker Compose version v5.7.0
```

## 1-6. 첫 컨테이너: hello-world

**[PS]**

```powershell
docker run hello-world
```

```text
Unable to find image 'hello-world:latest' locally
latest: Pulling from library/hello-world
4f55086f7dd0: Pull complete
Digest: sha256:cf1b20a0c89a666b6950fecda7ccbc1b1a86520e7c53f908f3a21e79d0d60458
Status: Downloaded newer image for hello-world:latest

Hello from Docker!
This message shows that your installation appears to be working correctly.

To generate this message, Docker took the following steps:
 1. The Docker client contacted the Docker daemon.
 2. The Docker daemon pulled the "hello-world" image from the Docker Hub.
    (amd64)
 3. The Docker daemon created a new container from that image which runs the
    executable that produces the output you are currently reading.
 4. The Docker daemon streamed that output to the Docker client, which sent it
    to your terminal.
...
```

출력을 한 줄씩 읽어 보면 1-4 의 구조 그림과 똑같은 순서로 일이 일어났다.

| 출력 | 뜻 |
|---|---|
| `Unable to find image 'hello-world:latest' locally` | 내 PC 에 이미지가 없다 |
| `Pulling from library/hello-world` | Docker Hub 에서 받아 온다 |
| `Hello from Docker!` 이하 | 이미지로 만든 컨테이너가 실행되어 출력한 메시지 |

한 번 더 실행하면 이미 이미지가 있으므로 **받는 과정 없이 바로** 실행된다. hello-world 컨테이너는 메시지를 출력하고 곧바로 종료된다.

## 정리

- Docker 는 프로그램과 실행 환경을 **이미지**로 묶어 어디서나 똑같이 실행하게 한다.
- 컨테이너는 VM 보다 가볍고 빠르다 (OS 전체를 넣지 않는다).
- **이미지 = 틀, 컨테이너 = 틀로 찍어 낸 실행 중인 프로그램**
- 명령(클라이언트) → Docker 엔진 → 이미지가 없으면 Docker Hub 에서 pull → 컨테이너 실행

## 확인 문제

1. "내 컴퓨터에서는 되는데 다른 컴퓨터에서는 안 되는" 이유를 두 가지 들고, Docker 가 이를 어떻게 해결하는지 설명해 보자.
2. 이미지와 컨테이너의 관계를 붕어빵에 빗대어 설명해 보자.
3. `docker run hello-world` 를 처음 실행했을 때와 두 번째 실행했을 때 출력이 다른 이유는?
