# Netlify 원클릭 키트 · macOS

**한국어** | [English](README.en.md)

내 Mac에 있는 웹사이트 폴더를 **버튼만 눌러서** [Netlify](https://www.netlify.com/)(웹사이트를 인터넷에 올려 주는 서비스)에 올리는 도우미입니다. 명령어를 몰라도 됩니다. 화면의 글자는 **한국어**입니다.

## 시작하기 전에 꼭 읽어 주세요

> [!IMPORTANT]
> **Netlify 계정에 사이트가 하나도 없으면** `내 사이트 올리기`와 `내 사이트 관리`가 실패합니다("작업이 끝까지 되지 않았어요").
> 먼저 **`처음이라면: 연습으로 올려 보기`를 한 번** 누르세요. 연습 사이트가 하나 만들어지면 두 버튼이 정상으로 동작합니다.

> [!WARNING]
> **실제 Mac에서는 아직 시험하지 않았습니다.** 화면과 동작은 Windows PC에서 Mac판 코드를 가짜 Netlify 도구에 연결해 확인했습니다. 실제 Netlify 계정 로그인·업로드도 확인하지 않았습니다. 처음에는 중요하지 않은 폴더로 시험하세요.

## 목차

- [1. 프로젝트 소개](#1-프로젝트-소개)
- [2. 주요 기능](#2-주요-기능)
- [3. 사전 준비물과 필요 프로그램](#3-사전-준비물과-필요-프로그램)
- [4. 다운로드 방법](#4-다운로드-방법)
- [5. 빠른 시작](#5-빠른-시작)
- [6. 설치 방법](#6-설치-방법)
- [7. 실행과 종료](#7-실행과-종료)
- [8. 설정 방법](#8-설정-방법)
- [9. 사용 방법](#9-사용-방법)
- [10. 작동 방법과 워크플로우](#10-작동-방법과-워크플로우)
- [11. 아키텍처](#11-아키텍처)
- [12. 보안과 데이터 흐름](#12-보안과-데이터-흐름)
- [13. 명령어](#13-명령어)
- [14. 테스트, 빌드, 배포](#14-테스트-빌드-배포)
- [15. 업데이트와 제거](#15-업데이트와-제거)
- [16. 업데이트 내역](#16-업데이트-내역)
- [17. 파일과 문서 위치](#17-파일과-문서-위치)
- [18. 문제와 오류 대처](#18-문제와-오류-대처)
- [19. 자주 묻는 질문](#19-자주-묻는-질문)
- [20. 법률, 저작권, 라이선스, 상업적 이용](#20-법률-저작권-라이선스-상업적-이용)
- [21. 그림이 글자로만 보일 때](#21-그림이-글자로만-보일-때)

## 1. 프로젝트 소개

[Windows용 Netlify 원클릭 키트](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit)를 macOS에 맞게 고친 판입니다. 파일을 두 번 눌러 켜면 **내 Mac 안에서만 열리는 화면**이 인터넷 브라우저에 나타나고, 그 화면의 버튼이 Netlify의 공식 도구(Netlify CLI)를 대신 실행합니다.

먼저 알아 두면 좋은 말:

| 말 | 쉬운 뜻 |
|---|---|
| 배포(올리기) | 내 컴퓨터의 웹사이트 파일을 인터넷에 올리는 일 |
| 미리보기 | 진짜 주소는 그대로 두고, 확인용 임시 주소에 올리는 것 |
| 진짜 공개 | 누구나 보는 사이트 주소의 내용을 바꾸는 것 |
| CLI | 글자 명령으로 쓰는 프로그램. 이 키트가 대신 써 줍니다 |
| Node.js / npm | Netlify CLI를 움직이는 프로그램과, 그것을 내려받는 도구 |
| Python | 이 키트의 화면을 띄워 주는 프로그램 |
| 터미널 | Mac의 글자 명령 창. 키트를 켜면 함께 열립니다 |

## 2. 주요 기능

| 기능 | 하는 일 |
|---|---|
| 도구 설치 | Netlify CLI 27.33.0을 키트 전용 폴더에 설치 |
| 로그인 / 로그아웃 / 다른 계정 | 브라우저에서 Netlify 로그인 승인 |
| 내 사이트 올리기 | 폴더를 고르고 파일을 검사한 뒤 미리보기 또는 진짜 공개 |
| 연습으로 올려 보기 | 들어 있는 연습 페이지를 내 계정의 연습 사이트에 미리보기로 올림 |
| 샘플 미리보기 | 로그인 없이 연습 페이지를 이 Mac에서만 열기 |
| 내 사이트 관리 | 빈 사이트 만들기, 환경변수, 배포 기록, 함수 목록, 로그(1시간·하루·7일) |
| 내 컴퓨터에서 실행 | 미리보기 서버, 빌드, 함수 서버 |
| 문제 진단 | Node.js, 도구, 로그인, 인터넷 연결 확인(아무것도 바꾸지 않음) |
| 지우기 | 키트가 설치한 Netlify CLI만 제거 |

## 3. 사전 준비물과 필요 프로그램

### 3.1 필수

| 준비물 | 조건 | 받는 곳 | 비용 |
|---|---|---|---|
| Mac | macOS 13.5 이상 권장 (Node.js 24의 공식 최소 버전) | - | - |
| Python | **3.11 이상** | [python.org macOS 내려받기](https://www.python.org/downloads/macos/) | 무료 |
| Node.js + npm | **22.13 이상** | [nodejs.org 내려받기](https://nodejs.org/en/download) (LTS 선택) | 무료 |
| 인터넷 연결 | 설치, 로그인, 올리기에 필요 | - | - |
| Netlify 계정 | 올리기와 관리에 필요 | [가입](https://app.netlify.com/signup) | 무료 요금제 있음 |
| 웹 브라우저 | 키트 화면이 여기에 열림 | Mac 기본 Safari 등 | 무료 |

- Node.js 22를 쓴다면 macOS 11 이상에서도 Node.js 자체는 지원됩니다. 이 키트를 그 버전에서 시험하지는 않았습니다.
- Apple Silicon(M 시리즈)과 Intel Mac 경로를 모두 찾도록 만들었지만, 두 기종 모두 실기 시험 전입니다.
- 최소 메모리·저장 공간 요구치는 측정하지 않았습니다.

### 3.2 선택

| 프로그램 | 있으면 좋은 점 | 받는 곳 |
|---|---|---|
| [Homebrew](https://brew.sh/) (Mac용 설치 도우미) | 화면의 `설치하고 계속` 버튼으로 Node.js 24를 설치 | [설치 조건](https://docs.brew.sh/Installation): 공식 지원은 Apple Silicon + macOS 15 이상 |
| Git | 개발자가 `git clone`으로 받을 때 | macOS에서 `git` 입력 시 안내 |

### 3.3 비용

- 이 키트와 Python, Node.js, Netlify CLI는 무료입니다.
- Netlify 서비스는 **크레딧(사용량 점수)** 방식입니다. 2027-01-01에 [요금 페이지](https://www.netlify.com/pricing/)를 확인한 내용: 무료 요금제($0)는 **월 300 크레딧 한도**, 진짜 공개(production deploy) 1회에 15 크레딧. 요금과 조건은 바뀔 수 있으니 쓰기 전에 직접 확인하세요.

## 4. 다운로드 방법

이 저장소는 **비공개(Private)** 입니다. 초대받은 GitHub 계정으로 로그인해야 보이고 받을 수 있습니다. 로그인하지 않았거나 권한이 없으면 `404`(없는 페이지)로 나옵니다.

1. [최신 릴리즈 페이지](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit_MacOS/releases/latest)를 엽니다.
2. 아래쪽 **Assets**에서 **Source code (zip)** 을 누릅니다.
3. `다운로드` 폴더의 ZIP 파일을 두 번 눌러 풉니다. 예전 판 위에 덮어쓰지 마세요.
4. 정상 결과: `Netlify-CLI_One-Click_Kit_MacOS-1.0.0` 폴더 안에 `시작하기.command`가 보입니다.

개발자는 `git clone https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit_MacOS.git` 으로 받아도 됩니다.

## 5. 빠른 시작

1. [Python](https://www.python.org/downloads/macos/)과 [Node.js](https://nodejs.org/en/download)를 설치합니다.
2. ZIP을 풀고 **`시작하기.command`** 를 두 번 누릅니다.
3. "열 수 없음" 안내가 나오면 [6.2](#62-보안-알림이-뜰-때)를 따라 허용합니다.
4. 터미널과 브라우저 화면이 열리면 **`설치하기`** → **`Netlify 로그인`** 순서로 누릅니다.
5. **`처음이라면: 연습으로 올려 보기`** 를 누릅니다.
6. 정상 결과: **`연습 성공`** 화면과 `https://...netlify.app` 주소가 나타납니다.
7. 이제 **`내 사이트 올리기`** 로 내 웹사이트 폴더를 올립니다.

## 6. 설치 방법

### 6.1 일반 사용자

1. **Python**: 내려받은 설치 파일(`.pkg`)을 열고 안내대로 설치합니다.
2. **Node.js**: LTS 설치 파일을 설치합니다. Homebrew가 있다면 키트 화면의 `설치하고 계속`을 눌러도 됩니다.
3. **Netlify CLI**: `시작하기.command`를 켜고 `설치하기`를 누른 뒤 확인 창에서 **확인**을 누릅니다. `설치하기.command`로 켜면 확인 창이 바로 뜹니다.
4. 정상 결과: 화면 위에 초록색 `Netlify 도구 ...` 표시가 생깁니다.

설치 위치는 `~/Library/Application Support/SoDam Netlify/cli` 입니다(`~`는 내 사용자 폴더). 이미 다른 Netlify CLI가 있으면 그것도 찾아 쓰며, 키트 전용 설치본이 있으면 그것을 먼저 씁니다.

### 6.2 보안 알림이 뜰 때

이 키트는 **Apple의 서명·공증을 받지 않았습니다.** macOS가 처음 실행을 막을 수 있습니다.

1. 알림 창을 닫습니다.
2. **시스템 설정 → 개인정보 보호 및 보안**을 엽니다.
3. 아래쪽의 차단 안내에서 **그래도 열기**를 누릅니다.
4. 다시 `시작하기.command`를 두 번 누릅니다.

받은 곳을 믿을 수 있을 때만 허용하세요. 자세한 내용: [Apple 안내](https://support.apple.com/102445). `Netlify Kit.app`으로 켜면 허용을 한 번 더 물을 수 있습니다.

### 6.3 "권한이 없다"고 나올 때

파일의 실행 권한이 빠진 경우입니다(압축을 다시 하거나 다른 컴퓨터를 거치면 생길 수 있습니다).

1. **터미널**을 엽니다(Command+스페이스 → `터미널` 입력).
2. `cd ` 를 입력하고(뒤에 빈칸), 키트 폴더를 터미널 창으로 끌어 놓은 뒤 Return을 누릅니다.
3. 아래를 붙여 넣고 Return을 누릅니다.

```bash
chmod +x *.command "Netlify Kit.app/Contents/MacOS/NetlifyKit" "Netlify Kit.app/Contents/Resources/run-menu.command"
```

4. 정상 결과: 아무 메시지 없이 다음 줄이 나옵니다. 다시 두 번 눌러 보세요.

## 7. 실행과 종료

### 실행 파일

| 누를 것 | 같은 일 | 하는 일 |
|---|---|---|
| `시작하기.command` | `START.command`, `Netlify Kit.app` | 처음 화면 열기 |
| `설치하기.command` | `INSTALL.command` | 열면서 도구 설치 여부 묻기 |
| `제거하기.command` | `UNINSTALL.command` | 지우기 화면 열기 |

켜면 **터미널 창**과 **브라우저 화면**이 열립니다. 터미널 창은 닫지 마세요. 브라우저가 안 열리면 터미널에 보이는 `http://127.0.0.1:...` 주소를 복사해 주소창에 붙여 넣으세요. 이 주소에는 접속 열쇠가 들어 있으니 남에게 보내지 마세요.

### 종료

- 화면 오른쪽 위 **`닫기`** 를 누르거나, 터미널에서 **Control+C** 를 누릅니다.
- **브라우저 탭만 닫으면 도우미는 계속 켜져 있습니다.**

## 8. 설정 방법

일반 사용자는 **설정할 것이 없습니다.**

### 개발자·관리자용: 환경 변수(프로그램에 값을 전달하는 이름표)

| 이름 | 누가 정하나 | 뜻 |
|---|---|---|
| `NETLIFY_TELEMETRY_DISABLED=1` | 키트가 자동 설정 | Netlify CLI 사용 통계 끄기 |
| `NO_UPDATE_NOTIFIER=1` | 키트가 자동 설정 | 업데이트 알림 끄기 |
| `NO_COLOR=1` | 키트가 자동 설정 | 글자색 끄기 |
| `NETLIFY_SITE_ID` | 키트가 **제거** 후 필요할 때만 설정 | 작업 대상 사이트 |
| `NVM_BIN`, `PNPM_HOME`, `NPM_CONFIG_PREFIX` | 사용자(있을 때) | 도구를 찾는 추가 위치 |
| `NETLIFY_AUTH_TOKEN` | 사용자(있을 때) | Netlify CLI가 로그인 대신 사용. 설정돼 있으면 그 계정으로 동작할 수 있음 |

값을 직접 설정하려면 터미널에서 `export 이름=값` 후, **같은 창에서** [13장](#13-명령어)의 명령으로 실행합니다. 올리는 사이트의 환경 변수는 [9.3](#93-내-사이트-관리)에서 다룹니다.

## 9. 사용 방법

아래 그림은 Mac판 화면 코드를 **Windows PC에서 예시 데이터로 실행해 찍은 것**입니다. 글꼴과 모양은 실제 Mac과 다를 수 있고, 폴더 경로는 예시입니다.

### 9.1 처음 화면

![처음 화면: 준비 상태 표시와 내 사이트 올리기, 연습으로 올려 보기, 그 밖의 버튼](docs/images/macos-1-home.png)

준비가 안 된 항목이 있으면 큰 버튼이 `설치하기` 또는 `Netlify 로그인`으로 바뀝니다.

### 9.2 내 웹사이트 올리기

1. **`내 사이트 올리기`** 를 누릅니다.
2. 폴더 선택 창에서 웹사이트 폴더를 고릅니다. 창이 안 보이면 Dock(화면 아래 아이콘 줄)을 확인합니다.
3. "문서 폴더에 접근하려고 합니다" 같은 macOS 질문이 나오면 내용을 확인하고 **허용**합니다.
4. 프로젝트에 서버 설정이 있으면 **`이 프로젝트를 믿나요?`** 가 나옵니다. 내가 만들었거나 믿을 수 있는 폴더일 때만 계속합니다.
5. 올릴 곳(새 사이트 또는 내 기존 사이트)을 고릅니다.

![올릴 곳 고르기: 파일 개수, 새 사이트 이름, 미리보기 버튼과 빨간 진짜 공개 버튼](docs/images/macos-2-target.png)

6. 먼저 **`미리보기로 올리기`** 를 누릅니다.

![결과 화면: 미리보기 주소, 열어 보기, 주소 복사, 진짜 공개 버튼](docs/images/macos-3-result.png)

7. 확인한 뒤 공개하려면 빨간 **`진짜 공개`** 버튼 → 입력 창에 `YES` → 확인.

**어떤 폴더를 고를 수 있나**

- 내 사용자 폴더 **안**에 있어야 합니다(외장 디스크는 안 됨).
- `문서`, `데스크탑`, `다운로드`, `사진`, `음악`, `동영상`, `공용` 폴더 **자체**는 안 되고, 그 안의 프로젝트 폴더는 됩니다.
- `라이브러리`, `응용 프로그램`, 숨김 폴더(`.`으로 시작), 키트 폴더 자체는 안 됩니다.
- 파일은 2만 개까지이고, 바로가기(심볼릭 링크)가 있으면 거부합니다.

**파일 검사**

| 파일 이름 | 결과 |
|---|---|
| `.env`로 시작, `.npmrc`, `.netrc`, `id_rsa`, `id_ed25519`, `credentials`, `service-account`로 시작 / `.pem` `.key` `.p12` `.pfx` `.kdbx`로 끝 | **올리기 거부** |
| `secret`, `token`, `password`, `private`, `backup`이 들어가거나 `.sql`로 끝 | 경고 표시(내가 확인하고 올림) |

![비밀 파일이 있어 올리기를 거부하는 화면](docs/images/macos-4-blocked.png)

검사는 **파일 이름만** 봅니다. 파일 **속**에 적힌 비밀번호나 열쇠는 찾지 못합니다.

**올라가는 범위**

| 폴더 상태 | 동작 |
|---|---|
| `netlify.toml`, `package.json`, `netlify/functions`가 **없음** | `dist`, `build`, `public` 순으로 `index.html`이 있는 폴더를, 없으면 고른 폴더를 올림. **검사한 파일의 복사본만** 올림 |
| 위 셋 중 하나라도 **있음** | 믿는 폴더인지 물은 뒤 Netlify CLI가 그 폴더에서 빌드하고 올림. 화면의 파일 목록은 **예상**이며 실제와 다를 수 있음 |

복사해서 올릴 때는 `netlify.toml`, `package.json`, `package-lock.json`, `.gitignore`, `.DS_Store`와 `.git`, `.netlify`, `node_modules`, `.cache`, `.idea`, `.vscode`, `.github` 폴더를 뺍니다.

> [!CAUTION]
> 두 번째 방식에서 키트는 `netlify.toml`의 `[build]` 안 `base`와 `publish`만 확인합니다. 상황별 설정(`[context.*]`) 등으로 **다른 폴더가 올라가면 검사하지 못합니다.** 또 파일 검사는 **빌드하기 전에** 하므로, 빌드하면서 새로 생기는 파일은 비밀 파일 검사를 받지 않습니다. 걱정되면 빌드 결과 폴더(예: `dist`)를 직접 고르세요. 그 폴더에 위 설정 파일이 없으면 첫 번째 방식으로 올라갑니다.

### 9.3 내 사이트 관리

`내 사이트 관리` → 사이트의 `관리`에서:

- **환경변수**(사이트가 쓰는 설정값): 이름만 보이고 값은 보이지 않습니다. 추가·덮어쓰기·삭제할 수 있고, 값은 한 줄, 5,000자까지입니다. 민감한 값은 Netlify 웹사이트의 관리 화면에서 등록하세요([12장](#12-보안과-데이터-흐름) 참고).
- **배포 기록**, **함수 목록**, **로그 보기**(1시간 / 하루 / 7일)
- 목록 화면의 **`빈 사이트 만들기`**

### 9.4 내 컴퓨터에서 실행

`내 컴퓨터에서 실행` → 폴더 선택 → `미리보기 서버 켜기` / `빌드하기` / `함수 서버 켜기`. 필요하면 먼저 `npm install`(부품 설치)을 합니다. 멈출 때는 빨간 **`중지`** 를 누릅니다.

**내가 만들었거나 믿는 프로젝트에서만** 쓰세요. 폴더에 적힌 명령과 플러그인이 내 Mac에서 실행됩니다. 개발 서버는 같은 와이파이의 다른 기기에서도 접속될 수 있으니 카페·회사 와이파이에서는 켜지 마세요.

## 10. 작동 방법과 워크플로우

### 그림 1. 처음 실행

켜면 필요한 것을 차례로 확인하고, 없는 것만 채웁니다.

```mermaid
flowchart TD
  A["시작하기.command 두 번 누르기"] --> B{"Python 3.11 이상?"}
  B -->|"아니요"| B1["Python 설치 안내 후 종료"]
  B -->|"예"| C["브라우저에 화면 열림"]
  C --> D{"Node.js 22.13 이상?"}
  D -->|"아니요"| D1["Node.js 설치 화면"]
  D1 --> D
  D -->|"예"| E{"Netlify CLI 있음?"}
  E -->|"아니요"| E1["설치하기 버튼"]
  E1 --> E
  E -->|"예"| F{"로그인됨?"}
  F -->|"아니요"| F1["Netlify 로그인 버튼"]
  F1 --> F
  F -->|"예"| G["올리기와 관리 사용"]
```

| 단계 | 확인 | 없으면 |
|---|---|---|
| 1 | Python 3.11 이상 | 터미널에서 설치 안내, 다운로드 페이지 열기 질문 |
| 2 | Node.js 22.13 이상 | Homebrew로 설치하거나 nodejs.org 열기 |
| 3 | Netlify CLI | `설치하기` |
| 4 | 로그인 | `Netlify 로그인` |

### 그림 2. 웹사이트 올리기

고른 폴더를 검사한 뒤, 설정 파일 유무에 따라 두 갈래로 올립니다.

```mermaid
flowchart TD
  P["폴더 고르기"] --> Q{"고를 수 있는 폴더?"}
  Q -->|"아니요"| X["거부 화면"]
  Q -->|"예"| R{"설정 파일이나 함수 있음?"}
  R -->|"없음"| S["파일 검사"]
  R -->|"있음"| T["믿는 폴더인지 확인"]
  T --> S
  S --> U{"비밀 파일 있음?"}
  U -->|"예"| X
  U -->|"아니요"| V["올릴 사이트 고르기"]
  V --> W["미리보기로 올리기"]
  V --> Y["YES 입력 후 진짜 공개"]
  W --> Y
```

| 단계 | 내용 |
|---|---|
| 1 | 폴더 위치 조건 확인. 안 되면 거부 |
| 2 | `netlify.toml`, `package.json`, `netlify/functions`가 있으면 믿는 폴더인지 확인 |
| 3 | 파일 이름 검사. 비밀 파일이 있으면 거부 |
| 4 | 새 사이트 또는 기존 사이트 선택 |
| 5 | 미리보기 또는 `YES` 입력 후 진짜 공개(미리보기 뒤에도 가능) |

## 11. 아키텍처

### 그림 3. 구성 요소

화면, 작은 서버, Netlify CLI 세 부분이 이어져 있고 앞의 둘은 내 Mac 안에만 있습니다.

```mermaid
flowchart LR
  subgraph MAC["내 Mac"]
    L["실행 파일 (.command, Netlify Kit.app)"] --> M["menu.sh: Python 찾기"]
    M --> S["server.py: 내 Mac 전용 서버"]
    H["dashboard.html: 브라우저 화면"] <--> S
    S --> N["Netlify CLI 27.33.0"]
    S --> F["sites.json: 폴더와 사이트 연결 기록"]
    S --> W["고른 웹사이트 폴더"]
  end
  subgraph NET["인터넷"]
    API["Netlify 서비스"]
    REG["npm 저장소"]
  end
  N <--> API
  S -->|"CLI 설치와 npm install"| REG
```

| 구성 요소 | 파일 | 하는 일 |
|---|---|---|
| 실행 파일 | `*.command`, `Netlify Kit.app` | `menu.sh`를 부름 |
| 준비 | `Resources/menu.sh` | 도구 위치를 모으고 Python 3.11 이상으로 서버 실행 |
| 서버 | `Resources/server.py` | 화면 제공, 폴더 검사, CLI 실행 |
| 화면 | `Resources/dashboard.html` | 버튼과 안내 |
| 기록 | `sites.json` | 어느 폴더를 어느 사이트에 올렸는지 |
| 외부 | Netlify, npm 저장소 | 사이트 저장과 도구 내려받기 |

Node.js는 Netlify CLI와 npm을 움직이며, Homebrew(선택)는 Node.js 설치에만 씁니다.

## 12. 보안과 데이터 흐름

### 그림 4. 로그인과 올리기

로그인은 Netlify 공식 도구가 처리하고, 키트에는 비밀번호를 입력하지 않습니다.

```mermaid
sequenceDiagram
  actor U as 사용자
  participant B as 브라우저 화면
  participant S as server.py
  participant C as Netlify CLI
  participant N as Netlify
  U->>B: Netlify 로그인 누르기
  B->>S: 로그인 요청
  S->>C: netlify login
  C->>N: 로그인 페이지 열기
  U->>N: 브라우저에서 승인
  N-->>C: 로그인 정보
  U->>B: 폴더 고르고 올리기
  B->>S: 올리기 요청
  S->>S: 파일 이름 검사
  S->>C: netlify deploy
  C->>N: 파일 전송
  N-->>C: 주소
  C-->>S: 주소
  S-->>B: 결과 표시
```

| 순서 | 일어나는 일 |
|---|---|
| 1 | 로그인 버튼 → `netlify login` → 내가 Netlify 페이지에서 직접 승인 |
| 2 | 로그인 정보는 Netlify CLI가 보관. macOS 키체인 사용을 시도하며, 안 되면 CLI 설정 파일에 남을 수 있음. 키체인 접근 질문이 나오면 확인 후 허용 |
| 3 | 올리기 → 파일 이름 검사 → `netlify deploy` → 파일이 Netlify로 전송 |
| 4 | 결과 주소가 화면에 표시 |

### 무엇이 어디로 가나

| 데이터 | 어디에 | 비고 |
|---|---|---|
| 올리는 파일 | Netlify 서버 | 주소를 아는 사람이 볼 수 있을 수 있음 |
| 사이트 이름, 환경변수 | Netlify 서버 | 환경변수 값은 명령어 인수로 전달되어, 실행 중 같은 Mac의 다른 프로그램이 볼 수 있음 |
| 로그인 정보 | Netlify CLI가 보관 | 키트 코드는 읽지 않음 |
| 폴더 경로와 사이트 ID | `~/Library/Application Support/SoDam Netlify/sites.json` | 내 Mac에만 |
| 설치 요청 | npm 저장소, (선택) Homebrew | 도구 내려받기 |
| 연결 확인 | `https://app.netlify.com/` | `문제 진단`을 누를 때 |

키트 자체의 서버나 통계 수집 기능은 없습니다.

### 키트의 보호 장치

- 서버는 **`127.0.0.1`(내 Mac)** 의 임의 번호 포트에서만 열립니다.
- 켤 때마다 새 접속 열쇠를 만들고, 열쇠·주소(Host)·출처(Origin)가 맞지 않는 요청은 거부합니다.
- 화면은 바깥 사이트의 스크립트나 그림을 불러오지 않도록 제한되어 있습니다.
- 진짜 공개는 `YES`를 직접 입력해야 합니다.

### 알려진 한계

1. 사이트가 0개인 계정에서는 `내 사이트 올리기`·`내 사이트 관리`가 실패합니다(먼저 연습으로 올리기).
2. 설정 파일이 있는 프로젝트의 검사는 `[build]`의 `base`·`publish`까지이며, 빌드 중에 생긴 파일은 검사하지 않습니다([9.2](#92-내-웹사이트-올리기)의 주의 참고).
3. 비밀 검사는 파일 이름만 봅니다.
4. 실제 Mac과 실제 Netlify 계정에서 시험하지 않았습니다.

## 13. 명령어

**일반 사용자는 이 장이 필요 없습니다.** 개발자·관리자용이며, 터미널에서 **키트 폴더로 이동한 뒤**(`cd` 키트폴더) 실행합니다.

```bash
# 처음 화면 / 설치 화면 / 지우기 화면
/bin/zsh "Netlify Kit.app/Contents/Resources/menu.sh" home
/bin/zsh "Netlify Kit.app/Contents/Resources/menu.sh" install
/bin/zsh "Netlify Kit.app/Contents/Resources/menu.sh" remove

# Python을 직접 지정해 서버 실행
python3 -I -B "Netlify Kit.app/Contents/Resources/server.py" home
```

키트 전용 Netlify CLI를 직접 쓰는 방법(올릴 **웹사이트 폴더에서** 실행):

```bash
NF="$HOME/Library/Application Support/SoDam Netlify/cli/bin/netlify"
"$NF" --version
"$NF" login
"$NF" status
"$NF" deploy --dir . --no-build          # 미리보기
"$NF" deploy --dir . --no-build --prod   # 진짜 공개
```

직접 명령을 쓰면 키트의 파일 검사를 거치지 않고, 사용 통계 끄기 설정도 적용되지 않습니다.

## 14. 테스트, 빌드, 배포

- **빌드**: 없습니다. 파일 그대로 실행합니다.
- **자동 테스트·린트**: 저장소에 포함된 것이 없습니다.
- **키트 배포**: [GitHub Releases](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit_MacOS/releases)의 Source code (zip)입니다. 별도 설치 파일은 없습니다.
- **2027-01-01에 한 확인**(저장소 밖의 임시 시험 코드 사용):

| 확인 | 결과 |
|---|---|
| Windows에서 실제 `server.py`·화면 + 가짜 도구로 흐름 시험 | 24개 항목 통과(새 계정 실패 재현, 화면 그림의 경로 점검 4개 포함) |
| `server.py` Python 3.11 문법, 화면 스크립트 문법, `Info.plist` | 통과 |
| `.command`·`menu.sh`의 zsh 문법 | **확인 못 함** |
| 실제 Mac, 실제 Netlify 계정 | **확인 못 함** |

직접 확인하려는 분을 위한 순서: `문제 진단` → `샘플 미리보기` → `연습으로 올려 보기` → 작은 폴더 `미리보기`.

## 15. 업데이트와 제거

### 업데이트

- **키트**: [최신 릴리즈](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit_MacOS/releases/latest)에서 ZIP을 새로 받아 새 폴더에 풉니다. 설치한 CLI와 `sites.json`은 키트 폴더 밖에 있어 남습니다.
- **Netlify CLI**: `설치 · 업데이트` 버튼은 키트가 정한 **27.33.0**을 설치합니다. 최신 버전으로 자동으로 올리지는 않습니다.

### 제거

1. `제거하기.command`를 켜고 빨간 **`지우기`** 를 누릅니다. 키트 전용 Netlify CLI만 지워집니다.
2. 로그인까지 없애려면 지우기 **전에** 처음 화면에서 `로그아웃`을 누릅니다.
3. 기록까지 없애려면 Finder → **이동 → 폴더로 이동** → `~/Library/Application Support/SoDam Netlify` 를 휴지통으로 옮깁니다.
4. 키트 폴더를 휴지통으로 옮깁니다.
5. 인터넷의 사이트(연습 사이트 포함)는 남습니다. 지우려면 Netlify 웹사이트에서 직접 삭제합니다.

## 16. 업데이트 내역

<details>
<summary><b>v1.0.0 · 2027-01-01 · macOS판 첫 릴리즈</b></summary>

- Windows판을 바탕으로 만든 macOS판: zsh 실행 파일, `Netlify Kit.app`, Python 서버
- macOS 폴더 선택 창, 직접 누르는 설치, 로컬 샘플 미리보기, 진짜 공개 전 `YES` 확인
- 한국어·영어 README, Mac판 화면 그림, 새 계정 문제의 피하는 방법 안내

</details>

Windows판의 이력은 [Windows판 저장소](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit)에 있으며 Mac판의 이력과는 다릅니다.

## 17. 파일과 문서 위치

```text
키트 폴더
├─ README.md                 한국어 안내(이 문서)
├─ README.en.md              영어 안내
├─ README.mac.md             화면의 "사용설명서" 버튼이 여는 짧은 안내
├─ LICENSE                   Apache License 2.0
├─ NOTICE                    저작권과 외부 도구 고지
├─ 시작하기.command           = START.command
├─ 설치하기.command           = INSTALL.command
├─ 제거하기.command           = UNINSTALL.command
├─ sample-site/              연습용 페이지
├─ docs/                     Windows판 참고 문서와 화면 그림
└─ Netlify Kit.app/Contents/
   ├─ Info.plist
   ├─ MacOS/NetlifyKit       앱 실행 스크립트
   └─ Resources/             menu.sh, server.py, dashboard.html, 샘플, 문서 사본
```

| 문서 | 내용 |
|---|---|
| [README.mac.md](README.mac.md) | macOS 짧은 안내 |
| [docs/README.md](docs/README.md), [docs/사용설명서.md](docs/사용설명서.md) | **Windows판** 원본 참고 문서. Mac에는 맞지 않는 설명이 있습니다 |
| [docs/README.en.md](docs/README.en.md), [docs/GUIDE.en.md](docs/GUIDE.en.md) | 위의 영어판(**Windows판**) |
| [LICENSE](LICENSE), [NOTICE](NOTICE) | 라이선스와 고지 |

## 18. 문제와 오류 대처

| 증상 | 원인과 해결 |
|---|---|
| "확인되지 않은 개발자" / 열 수 없음 | [6.2](#62-보안-알림이-뜰-때) |
| "권한이 없어 열 수 없음" | [6.3](#63-권한이-없다고-나올-때) |
| `Python 3.11 이상이 필요합니다` | [Python 설치](https://www.python.org/downloads/macos/) 후 다시 실행. Mac에 원래 있는 파이썬은 버전이 낮을 수 있습니다 |
| `Node.js 가 먼저 필요해요` | 22.13 이상 설치. 설치했는데도 같으면 키트를 닫고 다시 켜기 |
| 새 계정에서 `작업이 끝까지 되지 않았어요` | **`연습으로 올려 보기`** 먼저 |
| `도우미가 꺼졌어요` / `연결이 끊겼어요` | 창을 닫고 `시작하기.command` 다시 실행 |
| 브라우저가 안 열림 | 터미널의 `http://127.0.0.1:...` 주소를 직접 열기 |
| 폴더 선택 창이 안 보임 | Dock 확인 |
| 폴더를 거부함 | [9.2](#92-내-웹사이트-올리기)의 조건 확인 |
| `문제 진단`에서 인터넷 연결 실패인데 브라우저는 됨 | python.org로 설치한 파이썬의 인증서 문제일 수 있습니다(가능성). 응용 프로그램의 Python 폴더에서 `Install Certificates.command` 실행 ([Python macOS 내려받기 페이지](https://www.python.org/downloads/macos/)) |
| 로그인 만료 | `로그아웃` 후 다시 로그인 |
| Netlify 자체 장애 의심 | [상태 페이지](https://www.netlifystatus.com/) |

오류 화면의 **`자세히 보기`** 와 터미널 글자를 확인하세요. 남에게 보낼 때는 접속 주소, 토큰, 이메일, 폴더 경로를 지우세요.

## 19. 자주 묻는 질문

**Q. 코딩을 몰라도 되나요?** 네. 올릴 웹사이트 폴더만 있으면 됩니다.

**Q. 웹사이트가 없는데요?** `샘플 미리보기`와 `연습으로 올려 보기`로 먼저 해 보세요.

**Q. 돈이 드나요?** 키트는 무료입니다. Netlify는 [3.3](#33-비용)을 확인하세요.

**Q. 미리보기는 나만 볼 수 있나요?** 아닐 수 있습니다. 주소를 아는 사람은 볼 수 있을 수 있습니다(계정 설정에 따라 다름).

**Q. 영어 화면이 있나요?** 없습니다. 화면은 한국어이며, [영어 README](README.en.md)에 버튼 이름의 뜻을 함께 적었습니다.

**Q. Windows나 휴대폰에서도 되나요?** 이 판은 macOS용입니다. Windows는 [Windows판](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit)을 쓰세요. 휴대폰용은 없습니다.

**Q. 지우면 내 사이트도 지워지나요?** 아니요. 도구만 지워지고 내 파일과 인터넷의 사이트는 남습니다.

## 20. 법률, 저작권, 라이선스, 상업적 이용

> 아래는 이해를 돕는 참고 설명이며 법적 효력이나 안전을 보장하지 않습니다. 중요한 결정은 원문을 확인하고 변호사 등 전문가에게 확인받으세요.

### 이 키트의 라이선스

**Apache License, Version 2.0** (SPDX: `Apache-2.0`) · Copyright 2026 **SoDam AI Studio**
본문은 [LICENSE](LICENSE), 고지는 [NOTICE](NOTICE), 공식 원문은 [apache.org](https://www.apache.org/licenses/LICENSE-2.0)입니다. 적용 범위는 이 저장소에서 직접 만든 코드, 문서, 연습 페이지, 화면 그림입니다.

| 하고 싶은 일 | 가능 여부 | 지킬 일 |
|---|---|---|
| 개인·회사에서 사용 | 가능 | - |
| 수정, 복사, 포크 | 가능 | 고친 파일에는 고쳤다고 표시 |
| 재배포, 판매 | 가능 | LICENSE와 NOTICE를 함께 전달, 저작권 표시 유지 |
| 고친 소스 공개 | 의무 없음 | - |
| 이름·상표 사용 | 라이선스가 허락하지 않음 | 후원·공식 제품처럼 보이게 하지 않기 |
| 보증 | 없음("있는 그대로") | 결과의 책임은 사용자에게 있음 |

특허 사용 허락 조항이 있으며, 이 소프트웨어에 대해 특허 소송을 제기하면 그 허락은 종료됩니다.

이 저장소는 비공개입니다. 받은 사람의 권리는 위 라이선스를 따르지만, **저장소 접근 권한**은 별개로 저장소 주인이 정합니다.

### 외부 프로그램

이 저장소는 아래 프로그램을 **담고 있지 않습니다.** 사용자가 각 배포처에서 내려받습니다.

| 프로그램 | 라이선스 |
|---|---|
| [Netlify CLI](https://github.com/netlify/cli) 27.33.0 | MIT |
| [Node.js](https://nodejs.org/) | MIT 계열(Node.js 라이선스) |
| [Python](https://www.python.org/) | PSF License |
| [Homebrew](https://brew.sh/) (선택) | BSD 2-Clause |

Netlify CLI는 다시 많은 부품을 내려받습니다. 2027-01-01에 계산한 목록(1,017개, 모든 운영체제용 포함)은 대부분 MIT·Apache-2.0·ISC·BSD이고, 일부 **LGPL-3.0-or-later**(이미지 처리 부품), MPL-2.0 1개, 라이선스 표시가 없거나 `UNLICENSED`인 것이 몇 개 있습니다. **설치된 폴더를 통째로 남에게 배포하거나 판매**하려면 따로 검토하세요.

### Netlify 서비스를 쓸 때

Netlify의 [이용 약관](https://www.netlify.com/legal/terms-of-use/), [허용 사용 정책](https://www.netlify.com/legal/acceptable-use-policy/), [개인정보 처리방침](https://www.netlify.com/privacy/)이 따로 적용됩니다. 이 키트의 라이선스가 Netlify의 상업적 이용 조건을 정하지 않습니다.

### 올리는 내용의 책임

- 저작권, 초상권, 상표권이 있는 자료는 권리를 확인하고 올리세요.
- 방문자의 개인정보를 받는 사이트라면 개인정보 보호 의무가 생길 수 있고, 서버가 국외에 있어 **국외 이전** 고지가 필요할 수 있습니다(전문가 확인 필요). 한국 법령: [국가법령정보센터](https://www.law.go.kr/)
- 비밀번호, 토큰, 개인정보 파일은 올리지 마세요.

### 상표

Netlify는 Netlify, Inc., Node.js는 OpenJS Foundation, Python은 Python Software Foundation, macOS와 Mac은 Apple Inc.의 상표입니다. 이 키트는 이들과 **제휴·보증·후원 관계가 없는** 독립 도우미입니다.

## 21. 그림이 글자로만 보일 때

10~12장의 그림은 `mermaid`라는 글자 코드로 그립니다. GitHub 웹페이지에서는 그림으로 표시됩니다. 일부 편집기나 뷰어에서는 코드 그대로 보일 수 있습니다. 그때는 GitHub에서 열거나, 각 그림 **아래의 표**를 읽으세요. 표에 같은 내용이 있습니다.
