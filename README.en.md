# Netlify One-Click Kit · macOS

[한국어](README.md) | **English**

A helper that puts a website folder on your Mac onto [Netlify](https://www.netlify.com/) (a service that publishes websites on the internet) **by clicking buttons**. You do not need to know commands. The text on screen is **Korean only**; this document gives the meaning of each button next to its Korean name.

## Read this before you start

> [!IMPORTANT]
> **If your Netlify account has no site at all**, `내 사이트 올리기` (Upload my site) and `내 사이트 관리` (Manage my sites) fail with "작업이 끝까지 되지 않았어요" (the task did not finish).
> First click **`처음이라면: 연습으로 올려 보기`** (First time: try a practice upload) **once**. After one practice site exists, both buttons work.

> [!WARNING]
> **This has not been tested on a real Mac yet.** Screens and behaviour were checked on a Windows PC by running the Mac code against fake Netlify tools. Login and upload with a real Netlify account were not checked either. Try it with an unimportant folder first.

## Table of contents

- [1. About the project](#1-about-the-project)
- [2. Main features](#2-main-features)
- [3. Requirements](#3-requirements)
- [4. How to download](#4-how-to-download)
- [5. Quick start](#5-quick-start)
- [6. Installation](#6-installation)
- [7. Starting and stopping](#7-starting-and-stopping)
- [8. Settings](#8-settings)
- [9. How to use](#9-how-to-use)
- [10. How it works and workflows](#10-how-it-works-and-workflows)
- [11. Architecture](#11-architecture)
- [12. Security and data flow](#12-security-and-data-flow)
- [13. Commands](#13-commands)
- [14. Testing, building, distributing](#14-testing-building-distributing)
- [15. Updating and removing](#15-updating-and-removing)
- [16. Update history](#16-update-history)
- [17. Files and documents](#17-files-and-documents)
- [18. Problems and errors](#18-problems-and-errors)
- [19. Frequently asked questions](#19-frequently-asked-questions)
- [20. Legal, copyright, license, commercial use](#20-legal-copyright-license-commercial-use)
- [21. If a diagram shows as text](#21-if-a-diagram-shows-as-text)

## 1. About the project

This is the [Netlify One-Click Kit for Windows](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit) adapted for macOS. Double-clicking a file opens **a page that only your Mac can reach** in your web browser, and the buttons on that page run Netlify's official tool (Netlify CLI) for you.

Words worth knowing:

| Word | Plain meaning |
|---|---|
| Deploy (upload) | Putting the website files from your computer onto the internet |
| Preview | Uploading to a temporary check address; the real address stays as it was |
| Publish for real | Changing what everyone sees at the site address |
| CLI | A program used by typing commands. The kit types them for you |
| Node.js / npm | The program that runs Netlify CLI, and the tool that downloads it |
| Python | The program that shows the kit's page |
| Terminal | The Mac's text command window. It opens together with the kit |

## 2. Main features

| Feature | What it does |
|---|---|
| Install the tool | Installs Netlify CLI 27.33.0 into a folder used only by the kit |
| Log in / out / other account | You approve the Netlify login in your browser |
| Upload my site | Pick a folder, have the files checked, then preview or publish |
| Practice upload | Uploads the bundled practice page as a preview to a practice site in your account |
| Sample preview | Opens the practice page on this Mac only, without logging in |
| Manage my sites | Create an empty site, environment variables, deploy history, function list, logs (1 hour, 1 day, 7 days) |
| Run on my computer | Preview server, build, functions server |
| Diagnosis | Checks Node.js, the tool, login and internet connection (changes nothing) |
| Remove | Removes only the Netlify CLI the kit installed |

## 3. Requirements

### 3.1 Required

| Item | Condition | Where to get it | Cost |
|---|---|---|---|
| Mac | macOS 13.5 or later recommended (official minimum for Node.js 24) | - | - |
| Python | **3.11 or later** | [python.org downloads for macOS](https://www.python.org/downloads/macos/) | Free |
| Node.js + npm | **22.13 or later** | [nodejs.org download](https://nodejs.org/en/download) (choose LTS) | Free |
| Internet connection | Needed to install, log in and upload | - | - |
| Netlify account | Needed to upload and manage | [Sign up](https://app.netlify.com/signup) | Has a free plan |
| Web browser | The kit's page opens here | Safari or another | Free |

- With Node.js 22, Node.js itself also supports macOS 11 and later. The kit was not tested on those versions.
- It looks in the usual places for both Apple Silicon (M series) and Intel Macs, but neither has been tested on real hardware.
- Minimum memory and disk space were not measured.

### 3.2 Optional

| Program | Why it helps | Where to get it |
|---|---|---|
| [Homebrew](https://brew.sh/) (an installer helper for Mac) | The `설치하고 계속` (Install and continue) button can install Node.js 24 | [Requirements](https://docs.brew.sh/Installation): officially supported on Apple Silicon with macOS 15 or later |
| Git | For developers who use `git clone` | macOS offers to install it when you type `git` |

### 3.3 Cost

- The kit, Python, Node.js and Netlify CLI are free.
- The Netlify service uses **credits** (usage points). Checked on the [pricing page](https://www.netlify.com/pricing/) on 2027-01-01: the free plan ($0) has a **limit of 300 credits a month**, and one production deploy costs 15 credits. Prices and terms can change, so check them yourself before use.

## 4. How to download

This repository is **private**. You must be signed in to an invited GitHub account to see and download it. Without sign-in or permission you get a `404` (page not found).

1. Open the [latest release page](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit_MacOS/releases/latest).
2. Under **Assets** at the bottom, click **Source code (zip)**.
3. Double-click the ZIP in your `Downloads` folder to unpack it. Do not unpack over an older version.
4. Expected result: you see `시작하기.command` inside the `Netlify-CLI_One-Click_Kit_MacOS-1.0.0` folder.

Developers can also use `git clone https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit_MacOS.git`.

## 5. Quick start

1. Install [Python](https://www.python.org/downloads/macos/) and [Node.js](https://nodejs.org/en/download).
2. Unpack the ZIP and double-click **`시작하기.command`** (same as `START.command`).
3. If macOS says it cannot be opened, allow it as in [6.2](#62-when-a-security-warning-appears).
4. When Terminal and the browser page open, click **`설치하기`** (Install), then **`Netlify 로그인`** (Netlify login).
5. Click **`처음이라면: 연습으로 올려 보기`** (practice upload).
6. Expected result: a **`연습 성공`** (practice succeeded) screen with an `https://...netlify.app` address.
7. Now use **`내 사이트 올리기`** (Upload my site) for your own website folder.

## 6. Installation

### 6.1 General users

1. **Python**: open the downloaded installer (`.pkg`) and follow the steps.
2. **Node.js**: install the LTS installer. If you have Homebrew, you can click `설치하고 계속` on the kit's page instead.
3. **Netlify CLI**: open `시작하기.command`, click `설치하기` (Install) and choose **OK** in the confirmation box. Opening `설치하기.command` shows that box right away.
4. Expected result: a green `Netlify 도구 ...` (Netlify tool) label appears at the top.

It is installed in `~/Library/Application Support/SoDam Netlify/cli` (`~` means your user folder). If you already have another Netlify CLI, the kit can find and use it; the kit's own copy is used first when present.

### 6.2 When a security warning appears

The kit is **not signed or notarized by Apple.** macOS may block the first start.

1. Close the warning.
2. Open **System Settings → Privacy & Security**.
3. Near the bottom, click **Open Anyway** next to the blocked notice.
4. Double-click `시작하기.command` again.

Allow it only if you trust where you got it. Details: [Apple guide](https://support.apple.com/102445). Starting with `Netlify Kit.app` may ask once more.

### 6.3 When it says you do not have permission

The file's permission to run was lost (this can happen after re-zipping or copying through another computer).

1. Open **Terminal** (Command+Space, type `Terminal`).
2. Type `cd ` (with a space), drag the kit folder into the Terminal window, and press Return.
3. Paste the line below and press Return.

```bash
chmod +x *.command "Netlify Kit.app/Contents/MacOS/NetlifyKit" "Netlify Kit.app/Contents/Resources/run-menu.command"
```

4. Expected result: the next line appears with no message. Double-click the file again.

## 7. Starting and stopping

### Files you can open

| Open this | Same as | What it does |
|---|---|---|
| `시작하기.command` | `START.command`, `Netlify Kit.app` | Opens the home screen |
| `설치하기.command` | `INSTALL.command` | Opens and asks whether to install the tool |
| `제거하기.command` | `UNINSTALL.command` | Opens the removal screen |

A **Terminal window** and a **browser page** open. Do not close the Terminal window. If the browser does not open, copy the `http://127.0.0.1:...` address shown in Terminal into the address bar. That address contains an access key, so do not send it to anyone.

### Stopping

- Click **`닫기`** (Close) at the top right, or press **Control+C** in Terminal.
- **Closing only the browser tab leaves the helper running.**

## 8. Settings

General users have **nothing to set up.**

### For developers and administrators: environment variables (named values passed to programs)

| Name | Set by | Meaning |
|---|---|---|
| `NETLIFY_TELEMETRY_DISABLED=1` | The kit | Turns off Netlify CLI usage statistics |
| `NO_UPDATE_NOTIFIER=1` | The kit | Turns off update notices |
| `NO_COLOR=1` | The kit | Turns off coloured text |
| `NETLIFY_SITE_ID` | The kit **removes** it and sets it only when needed | The target site |
| `NVM_BIN`, `PNPM_HOME`, `NPM_CONFIG_PREFIX` | You (if present) | Extra places to look for tools |
| `NETLIFY_AUTH_TOKEN` | You (if present) | Netlify CLI uses it instead of a login, so it may act as that account |

To set one yourself, run `export NAME=value` in Terminal and then start the kit **from the same window** with a command from [section 13](#13-commands). Environment variables of your uploaded site are covered in [9.3](#93-managing-my-sites).

## 9. How to use

The pictures below were taken **on a Windows PC, running the Mac screen code with example data**. Fonts and shapes may differ on a real Mac, and folder paths are examples.

### 9.1 Home screen

![Home screen: status labels, Upload my site, Practice upload and other buttons](docs/images/macos-1-home.png)

If something is not ready, the large button changes to `설치하기` (Install) or `Netlify 로그인` (Netlify login).

### 9.2 Uploading my website

1. Click **`내 사이트 올리기`** (Upload my site).
2. Choose your website folder in the folder window. If you cannot see it, check the Dock (the row of icons at the bottom).
3. If macOS asks for access to a folder such as Documents, read the message and **Allow** it.
4. If the project has server settings, you are asked **`이 프로젝트를 믿나요?`** (Do you trust this project?). Continue only for folders you made or trust.
5. Choose where to upload (a new site or one of your sites).

![Choosing the target: file count, new site name, preview button and red publish button](docs/images/macos-2-target.png)

6. Click **`미리보기로 올리기`** (Upload as preview) first.

![Result screen: preview address, open, copy address and publish buttons](docs/images/macos-3-result.png)

7. After checking, to publish click the red **`진짜 공개`** (Publish for real) button, type `YES` in the box and confirm.

**Which folders can be chosen**

- The folder must be **inside** your user folder (external drives do not work).
- The `Documents`, `Desktop`, `Downloads`, `Pictures`, `Music`, `Movies` and `Public` folders **themselves** are refused; project folders inside them are fine.
- `Library`, `Applications`, hidden folders (starting with `.`) and the kit folder itself are refused.
- Up to 20,000 files. Shortcuts (symbolic links) are refused.

**File check**

| File name | Result |
|---|---|
| Starts with `.env`, `.npmrc`, `.netrc`, `id_rsa`, `id_ed25519`, `credentials`, `service-account` / ends with `.pem` `.key` `.p12` `.pfx` `.kdbx` | **Upload refused** |
| Contains `secret`, `token`, `password`, `private`, `backup`, or ends with `.sql` | Warning shown (you check, then upload) |

![Screen refusing the upload because of a secret file](docs/images/macos-4-blocked.png)

The check looks at **file names only**. It cannot find passwords or keys written **inside** files.

**What gets uploaded**

| Folder contents | Behaviour |
|---|---|
| **No** `netlify.toml`, `package.json` or `netlify/functions` | Uploads the first of `dist`, `build`, `public` that has `index.html`, otherwise the chosen folder. Uploads **only a copy of the checked files** |
| **At least one** of the three | Asks whether you trust the folder, then Netlify CLI builds and uploads from that folder. The file list on screen is an **estimate** and may differ |

When copying, it leaves out `netlify.toml`, `package.json`, `package-lock.json`, `.gitignore`, `.DS_Store` and the `.git`, `.netlify`, `node_modules`, `.cache`, `.idea`, `.vscode`, `.github` folders.

> [!CAUTION]
> In the second case the kit only checks `base` and `publish` inside `[build]` in `netlify.toml`. If **a different folder is uploaded** because of context settings (`[context.*]`) or similar, it is not checked. Also, files are checked **before the build**, so files created during the build get no secret-file check. If in doubt, choose the build output folder (for example `dist`) directly. If that folder has none of the three files above, it is uploaded the first way.

### 9.3 Managing my sites

`내 사이트 관리` (Manage my sites), then `관리` (Manage) on a site:

- **환경변수** (environment variables, the settings your site uses): only names are shown, never values. You can add, overwrite and delete; a value is one line of up to 5,000 characters. Register sensitive values on the Netlify website instead (see [section 12](#12-security-and-data-flow)).
- **배포 기록** (deploy history), **함수 목록** (function list), **로그 보기** (logs: 1 hour / 1 day / 7 days)
- **`빈 사이트 만들기`** (create an empty site) on the list screen

### 9.4 Running on my computer

`내 컴퓨터에서 실행` (Run on my computer), choose a folder, then `미리보기 서버 켜기` (start preview server) / `빌드하기` (build) / `함수 서버 켜기` (start functions server). If needed it first runs `npm install` (installs the project's parts). Stop with the red **`중지`** (Stop) button.

Use it **only for projects you made or trust**. Commands and plugins written in the folder run on your Mac. The development server may be reachable from other devices on the same Wi-Fi, so do not start it on café or office Wi-Fi.

## 10. How it works and workflows

### Diagram 1. First start

On start it checks what is needed, one by one, and fills only what is missing.

```mermaid
flowchart TD
  A["Double-click 시작하기.command"] --> B{"Python 3.11 or later?"}
  B -->|"No"| B1["Show Python install notice and stop"]
  B -->|"Yes"| C["Page opens in the browser"]
  C --> D{"Node.js 22.13 or later?"}
  D -->|"No"| D1["Node.js install screen"]
  D1 --> D
  D -->|"Yes"| E{"Netlify CLI present?"}
  E -->|"No"| E1["Install button"]
  E1 --> E
  E -->|"Yes"| F{"Logged in?"}
  F -->|"No"| F1["Netlify login button"]
  F1 --> F
  F -->|"Yes"| G["Upload and manage"]
```

| Step | Check | If missing |
|---|---|---|
| 1 | Python 3.11 or later | Terminal shows a notice and asks to open the download page |
| 2 | Node.js 22.13 or later | Install with Homebrew, or open nodejs.org |
| 3 | Netlify CLI | `설치하기` (Install) |
| 4 | Login | `Netlify 로그인` (Netlify login) |

### Diagram 2. Uploading a website

The chosen folder is checked, then uploaded one of two ways depending on its settings files.

```mermaid
flowchart TD
  P["Choose a folder"] --> Q{"Allowed folder?"}
  Q -->|"No"| X["Refusal screen"]
  Q -->|"Yes"| R{"Settings files or functions?"}
  R -->|"None"| S["Check files"]
  R -->|"Present"| T["Ask whether you trust it"]
  T --> S
  S --> U{"Secret file found?"}
  U -->|"Yes"| X
  U -->|"No"| V["Choose the target site"]
  V --> W["Upload as preview"]
  V --> Y["Type YES and publish"]
  W --> Y
```

| Step | What happens |
|---|---|
| 1 | The folder location is checked; refused if not allowed |
| 2 | If `netlify.toml`, `package.json` or `netlify/functions` exists, you are asked whether you trust the folder |
| 3 | File names are checked; refused if a secret file exists |
| 4 | Choose a new or existing site |
| 5 | Preview, or publish after typing `YES` (also possible after a preview) |

## 11. Architecture

### Diagram 3. Components

Three parts are connected: the page, a small server and Netlify CLI. The first two stay inside your Mac.

```mermaid
flowchart LR
  subgraph MAC["My Mac"]
    L["Start files (.command, Netlify Kit.app)"] --> M["menu.sh: finds Python"]
    M --> S["server.py: server for this Mac only"]
    H["dashboard.html: page in the browser"] <--> S
    S --> N["Netlify CLI 27.33.0"]
    S --> F["sites.json: folder-to-site record"]
    S --> W["Chosen website folder"]
  end
  subgraph NET["Internet"]
    API["Netlify service"]
    REG["npm registry"]
  end
  N <--> API
  S -->|"CLI install and npm install"| REG
```

| Component | File | Role |
|---|---|---|
| Start files | `*.command`, `Netlify Kit.app` | Call `menu.sh` |
| Preparation | `Resources/menu.sh` | Collects tool locations and starts the server with Python 3.11 or later |
| Server | `Resources/server.py` | Serves the page, checks folders, runs the CLI |
| Page | `Resources/dashboard.html` | Buttons and guidance |
| Record | `sites.json` | Which folder was uploaded to which site |
| External | Netlify, npm registry | Stores your site; provides the tool download |

Node.js runs Netlify CLI and npm. Homebrew (optional) is used only to install Node.js.

## 12. Security and data flow

### Diagram 4. Login and upload

Netlify's official tool handles the login; you never type a password into the kit.

```mermaid
sequenceDiagram
  actor U as User
  participant B as Browser page
  participant S as server.py
  participant C as Netlify CLI
  participant N as Netlify
  U->>B: Click Netlify login
  B->>S: Login request
  S->>C: netlify login
  C->>N: Open login page
  U->>N: Approve in the browser
  N-->>C: Login information
  U->>B: Choose folder and upload
  B->>S: Upload request
  S->>S: Check file names
  S->>C: netlify deploy
  C->>N: Send files
  N-->>C: Address
  C-->>S: Address
  S-->>B: Show result
```

| Order | What happens |
|---|---|
| 1 | Login button, `netlify login`, you approve on Netlify's own page |
| 2 | Netlify CLI keeps the login information. It tries the macOS keychain; if that fails it may stay in the CLI's settings file. If asked about keychain access, read it and allow |
| 3 | Upload, file name check, `netlify deploy`, files are sent to Netlify |
| 4 | The resulting address is shown |

### What goes where

| Data | Where | Note |
|---|---|---|
| Uploaded files | Netlify servers | People who know the address may be able to see them |
| Site names, environment variables | Netlify servers | Variable values are passed as command arguments, so other programs on the same Mac can see them while the command runs |
| Login information | Kept by Netlify CLI | The kit's code does not read it |
| Folder path and site ID | `~/Library/Application Support/SoDam Netlify/sites.json` | Stays on your Mac |
| Install requests | npm registry, (optional) Homebrew | Tool downloads |
| Connection check | `https://app.netlify.com/` | When you click Diagnosis |

The kit has no server of its own and collects no statistics.

### Protections in the kit

- The server listens only on a random port at **`127.0.0.1` (your Mac)**.
- A new access key is made on every start; requests with a wrong key, address (Host) or origin (Origin) are refused.
- The page is restricted from loading scripts or images from outside sites.
- Publishing for real requires you to type `YES`.

### Known limits

1. With an account that has no site, `내 사이트 올리기` and `내 사이트 관리` fail (do a practice upload first).
2. For projects with settings files, the check covers only `base` and `publish` in `[build]`, and files created during the build are not checked (see the caution in [9.2](#92-uploading-my-website)).
3. The secret check looks at file names only.
4. Not tested on a real Mac or with a real Netlify account.

## 13. Commands

**General users do not need this section.** For developers and administrators: in Terminal, **move into the kit folder first** (`cd` kit-folder).

```bash
# home screen / install screen / removal screen
/bin/zsh "Netlify Kit.app/Contents/Resources/menu.sh" home
/bin/zsh "Netlify Kit.app/Contents/Resources/menu.sh" install
/bin/zsh "Netlify Kit.app/Contents/Resources/menu.sh" remove

# start the server with a Python of your choice
python3 -I -B "Netlify Kit.app/Contents/Resources/server.py" home
```

Using the kit's own Netlify CLI directly (run **from the website folder** you want to upload):

```bash
NF="$HOME/Library/Application Support/SoDam Netlify/cli/bin/netlify"
"$NF" --version
"$NF" login
"$NF" status
"$NF" deploy --dir . --no-build          # preview
"$NF" deploy --dir . --no-build --prod   # publish for real
```

Direct commands skip the kit's file check, and the setting that turns off usage statistics is not applied.

## 14. Testing, building, distributing

- **Build**: none. The files run as they are.
- **Automated tests and lint**: none are included in the repository.
- **Distribution**: Source code (zip) from [GitHub Releases](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit_MacOS/releases). There is no separate installer.
- **Checks done on 2027-01-01** (with temporary test code kept outside the repository):

| Check | Result |
|---|---|
| Flow test of the real `server.py` and page with fake tools, on Windows | 24 items passed (including reproducing the new-account failure and 4 path checks on the pictures) |
| Python 3.11 syntax of `server.py`, page script syntax, `Info.plist` | Passed |
| zsh syntax of `.command` files and `menu.sh` | **Not checked** |
| Real Mac, real Netlify account | **Not checked** |

To check it yourself: Diagnosis → Sample preview → Practice upload → Preview of a small folder.

## 15. Updating and removing

### Updating

- **The kit**: download the ZIP from the [latest release](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit_MacOS/releases/latest) and unpack it into a new folder. The installed CLI and `sites.json` are outside the kit folder and stay.
- **Netlify CLI**: the `설치 · 업데이트` (Install · Update) button installs **27.33.0**, the version the kit pins. It does not move to the newest version by itself.

### Removing

1. Open `제거하기.command` and click the red **`지우기`** (Remove). Only the kit's own Netlify CLI is removed.
2. To remove the login as well, click `로그아웃` (Log out) on the home screen **before** removing.
3. To remove the record too: Finder → **Go → Go to Folder** → move `~/Library/Application Support/SoDam Netlify` to the Trash.
4. Move the kit folder to the Trash.
5. Sites on the internet (including the practice site) remain. Delete them on the Netlify website if you want.

## 16. Update history

<details>
<summary><b>v1.0.0 · 2027-01-01 · First release of the macOS edition</b></summary>

- macOS edition based on the Windows one: zsh start files, `Netlify Kit.app`, Python server
- macOS folder window, install only when you click, local sample preview, `YES` check before publishing
- Korean and English README, Mac screen pictures, guidance for avoiding the new-account problem

</details>

The history of the Windows edition is in the [Windows repository](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit) and is separate from the Mac history.

## 17. Files and documents

```text
Kit folder
├─ README.md                 Korean guide
├─ README.en.md              English guide (this document)
├─ README.mac.md             Short Korean note opened by the "사용설명서" (User guide) button
├─ LICENSE                   Apache License 2.0
├─ NOTICE                    Copyright and third-party notice
├─ 시작하기.command           = START.command
├─ 설치하기.command           = INSTALL.command
├─ 제거하기.command           = UNINSTALL.command
├─ sample-site/              Practice page
├─ docs/                     Windows-edition reference documents and screen pictures
└─ Netlify Kit.app/Contents/
   ├─ Info.plist
   ├─ MacOS/NetlifyKit       App start script
   └─ Resources/             menu.sh, server.py, dashboard.html, sample, copies of documents
```

| Document | Contents |
|---|---|
| [README.mac.md](README.mac.md) | Short macOS note (Korean) |
| [docs/README.md](docs/README.md), [docs/사용설명서.md](docs/사용설명서.md) | Original **Windows-edition** references (Korean). Some parts do not apply to Mac |
| [docs/README.en.md](docs/README.en.md), [docs/GUIDE.en.md](docs/GUIDE.en.md) | English versions of the above (**Windows edition**) |
| [LICENSE](LICENSE), [NOTICE](NOTICE) | License and notice |

## 18. Problems and errors

| Symptom | Cause and fix |
|---|---|
| "Unidentified developer" / cannot be opened | [6.2](#62-when-a-security-warning-appears) |
| "You do not have permission" | [6.3](#63-when-it-says-you-do-not-have-permission) |
| `Python 3.11 이상이 필요합니다` (Python 3.11 or later is needed) | [Install Python](https://www.python.org/downloads/macos/) and start again. The Python that comes with macOS may be too old |
| `Node.js 가 먼저 필요해요` (Node.js is needed first) | Install 22.13 or later. If it stays after installing, close the kit and start again |
| New account shows `작업이 끝까지 되지 않았어요` (task did not finish) | Do the **practice upload** first |
| `도우미가 꺼졌어요` / `연결이 끊겼어요` (helper stopped / connection lost) | Close the page and open `시작하기.command` again |
| Browser does not open | Open the `http://127.0.0.1:...` address from Terminal yourself |
| Folder window not visible | Check the Dock |
| Folder refused | Check the conditions in [9.2](#92-uploading-my-website) |
| Diagnosis says no internet connection but the browser works | Possibly a certificate problem in Python installed from python.org. Run `Install Certificates.command` in the Python folder under Applications ([Python macOS download page](https://www.python.org/downloads/macos/)) |
| Login expired | Log out and log in again |
| You suspect Netlify itself is down | [Status page](https://www.netlifystatus.com/) |

Check **`자세히 보기`** (Show details) on the error screen and the text in Terminal. Before sending them to someone, delete access addresses, tokens, email addresses and folder paths.

## 19. Frequently asked questions

**Q. Do I need to know programming?** No. You only need a website folder to upload.

**Q. I have no website yet.** Try the sample preview and the practice upload first.

**Q. Does it cost money?** The kit is free. For Netlify see [3.3](#33-cost).

**Q. Can only I see a preview?** Not necessarily. People who know the address may be able to see it (depends on account settings).

**Q. Is there an English screen?** No. The screen is in Korean; this document gives the meanings of the button names.

**Q. Does it work on Windows or a phone?** This edition is for macOS. On Windows use the [Windows edition](https://github.com/sodam-ai/Netlify-CLI_One-Click_Kit). There is no phone version.

**Q. If I remove it, are my sites deleted?** No. Only the tool is removed; your files and online sites remain.

## 20. Legal, copyright, license, commercial use

> The following is a plain-language aid and does not guarantee legal effect or safety. For important decisions read the original texts and consult a lawyer or other professional.

### License of this kit

**Apache License, Version 2.0** (SPDX: `Apache-2.0`) · Copyright 2026 **SoDam AI Studio**
Full text in [LICENSE](LICENSE), notice in [NOTICE](NOTICE), official text at [apache.org](https://www.apache.org/licenses/LICENSE-2.0). It covers the code, documents, practice page and screen pictures made for this repository.

| What you want to do | Allowed | What you must do |
|---|---|---|
| Use it, personally or at work | Yes | - |
| Modify, copy, fork | Yes | Mark the files you changed |
| Redistribute, sell | Yes | Pass on LICENSE and NOTICE, keep copyright notices |
| Publish your modified source | Not required | - |
| Use names and trademarks | Not granted by the license | Do not make it look endorsed or official |
| Warranty | None ("as is") | Results are your responsibility |

The license includes a patent grant, which ends if you file a patent lawsuit over this software.

This repository is private. A recipient's rights follow the license above, but **access to the repository** is decided separately by its owner.

### Third-party programs

This repository does **not contain** the programs below. You download them from their own sources.

| Program | License |
|---|---|
| [Netlify CLI](https://github.com/netlify/cli) 27.33.0 | MIT |
| [Node.js](https://nodejs.org/) | MIT-style (Node.js license) |
| [Python](https://www.python.org/) | PSF License |
| [Homebrew](https://brew.sh/) (optional) | BSD 2-Clause |

Netlify CLI downloads many further parts. The list calculated on 2027-01-01 (1,017 packages, including those for every operating system) is mostly MIT, Apache-2.0, ISC and BSD, with some **LGPL-3.0-or-later** (image processing parts), one MPL-2.0, and a few with no license shown or marked `UNLICENSED`. If you want to **redistribute or sell the installed folder as a whole**, review that separately.

### Using the Netlify service

Netlify's [Terms of Use](https://www.netlify.com/legal/terms-of-use/), [Acceptable Use Policy](https://www.netlify.com/legal/acceptable-use-policy/) and [Privacy Policy](https://www.netlify.com/privacy/) apply separately. The kit's license does not set the conditions for commercial use of Netlify.

### Your responsibility for what you upload

- Check your rights before uploading material protected by copyright, likeness rights or trademarks.
- A site that receives visitors' personal data may bring privacy duties, and because servers are abroad a notice about **transfer abroad** may be required (ask a professional). Korean law: [Korean Law Information Center](https://www.law.go.kr/)
- Do not upload passwords, tokens or files with personal data.

### Trademarks

Netlify is a trademark of Netlify, Inc.; Node.js of the OpenJS Foundation; Python of the Python Software Foundation; macOS and Mac of Apple Inc. This kit is an independent helper **not affiliated with, endorsed or sponsored by** them.

## 21. If a diagram shows as text

The diagrams in sections 10 to 12 are written in a text code called `mermaid`. GitHub web pages draw them as pictures. Some editors and viewers may show the code as it is. In that case open the file on GitHub, or read the **table below each diagram**, which holds the same information.
