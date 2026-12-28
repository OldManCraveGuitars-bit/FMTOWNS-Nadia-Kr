<p align="center"><img src="screenshots/title.png" width="720" alt="신비한 바다의 나디아 한글 타이틀"></p>

# 신비한 바다의 나디아 · FM TOWNS 한글 패치 v0.71

**[Windows 패처 R3 다운로드](https://github.com/OldManCraveGuitars-bit/FMTOWNS-Nadia-Kr/releases/download/v0.71/FMTOWNS-Nadia-Kr-v0.71-Windows-R3.zip)** · [릴리스 안내](https://github.com/OldManCraveGuitars-bit/FMTOWNS-Nadia-Kr/releases/tag/v0.71) · [트랙별 해시](docs/HASHES.md) · [오류 제보](https://github.com/OldManCraveGuitars-bit/FMTOWNS-Nadia-Kr/issues)

FM TOWNS 일본판 《신비한 바다의 나디아》 CD 3장에 적용하는 비공식 한글 패치입니다. 장과 나디아의 대화부터 노틸러스호 함교의 명령, 그라탱을 조사할 때 나오는 지문까지 한국어로 읽을 수 있습니다.

## v0.71에서 고친 문제

음성 자막과 본문이 같은 줄에 겹쳐 첫 글자가 뭉개지던 문제를 수정했습니다. 본문이 시작되면 겹치는 자막을 먼저 지우고, 음성이 이어지면 빈 줄에 다시 표시합니다. 네 줄이 모두 차면 자막이 대화창 위로 이동합니다.

**v0.7에서 업데이트할 때** 일본판 원본에 R3 패처를 적용하세요. 게임 안에서 저장하고 종료한 뒤 세이브를 백업하세요. 기존 폴더에서는 **NADIA-A.bin, NADIA-B.bin, NADIA-C.bin 세 파일만 교체**하세요. 저장용 HDM과 D77은 그대로 두고 새로 부팅한 뒤 게임 안에서 불러오세요. 이전 버전에서 만든 에뮬레이터 저장 상태에는 수정 전 코드가 남아 있습니다.

| v0.7 | v0.71 |
|:---:|:---:|
| ![함교 글자 겹침](screenshots/bridge-before.png) | ![함교 글자 수정](screenshots/bridge-after.png) |

전투 장면도 비교할 수 있습니다.

| 대사 | v0.7 | v0.71 |
| --- | --- | --- |
| 여덟 발 중 먼저 날아온… | [수정 전](screenshots/torpedoes-before.png) | [수정 후](screenshots/torpedoes-after.png) |
| 조타장이 필사적으로… | [수정 전](screenshots/helm-before.png) | [수정 후](screenshots/helm-after.png) |

세 장면을 PC에서 재생해 본문 글자가 원래 글꼴과 일치하는지 확인했습니다. 음성 자막 3,647개는 본문과 첫 줄이 겹치는 조건으로 자동 검사했습니다.

## 한글화 범위

| 항목 | v0.71에 적용한 내용 |
| --- | --- |
| 대사와 메뉴 | 본문 2,404건, 메뉴 1,115건, 명령과 화면 지문 225건을 번역했습니다. 시스템 문구 26건과 크레디트 80줄도 반영했습니다. |
| 타이틀과 글꼴 | 원작의 붓글씨를 살린 한글 로고와 Neo둥근모 기반 글꼴을 적용했습니다. 띄어쓰기는 반각으로 맞췄고 상단의 영문 명령은 유지했습니다. |
| 음성 자막 | CD 음성 3,647구간과 장면 전환 노래 한 곳에 자막을 넣었습니다. 게임이 재생 위치에 맞춰 최대 두 줄까지 그립니다. |
| 원본 보존 | 게임 실행 파일 안에서 한글과 자막을 처리합니다. 에뮬레이터 훅이 필요 없으며 영상과 음성을 재인코딩하지 않습니다. CD-DA 35개 트랙은 원본과 바이트 단위로 같습니다. |

## 게임 화면

PC와 Retroid Pocket Nova에서 개발 중 촬영한 화면입니다. 일부 문구는 공개판에서 다듬었습니다.

| 노틸러스호 함교의 침로 지시 | 그라탱 제어 구역 조사 |
|:---:|:---:|
| ![노틸러스호 함교의 침로 지시](screenshots/course.png) | ![그라탱 제어 구역 조사](screenshots/panel.png) |

| 블루워터에 관한 지문 | 핸슨과 그라탱 |
|:---:|:---:|
| ![블루워터에 관한 지문](screenshots/blue-water.png) | ![핸슨과 그라탱](screenshots/hanson.png) |

| 샌슨의 대사 | 장과 에코의 말장난 |
|:---:|:---:|
| ![샌슨의 대사](screenshots/sanson.png) | ![장과 에코의 말장난](screenshots/echo.png) |

| 도입부 음성 자막 | 가고일 쪽으로 이동하는 장면 |
|:---:|:---:|
| ![도입부 음성 자막](screenshots/intro.png) | ![가고일 쪽으로 이동하는 장면](screenshots/gargoyle.png) |

| 시작과 불러오기 | 장면 전환 노래 자막 |
|:---:|:---:|
| ![시작과 불러오기](screenshots/menu.png) | ![장면 전환 노래 자막](screenshots/song.png) |

## 패치 방법

### Windows 패처 R3 · 병합부터 한 번에 진행하기

**[자동 병합 패처 R3 다운로드](https://github.com/OldManCraveGuitars-bit/FMTOWNS-Nadia-Kr/releases/download/v0.71/FMTOWNS-Nadia-Kr-v0.71-Windows-R3.zip)** · [ZIP과 EXE의 SHA-256](https://github.com/OldManCraveGuitars-bit/FMTOWNS-Nadia-Kr/releases/download/v0.71/SHA256SUMS-v0.71-R3.txt)

1. Windows 64비트에서 R3 ZIP을 풀고 `NadiaPatcher.exe`를 실행하세요.
2. 일본판 CD 3장이 들어 있는 **Nadia 폴더 하나**를 선택하세요. 원본이 압축되어 있다면 먼저 풀어 주세요. 파일은 PC 안에서 처리합니다.
3. 결과를 저장할 상위 폴더를 고르세요. 작업당 약 1.5 GB가 필요합니다.
4. **병합 후 한글 패치**를 누르세요. CD별로 원본을 합치고 세 장의 SHA-256을 확인한 뒤 데이터 트랙만 패치합니다. 결과는 새 폴더 `Nadia-KR-v0.71`에 저장됩니다.

~~~text
Nadia                       ← 이 폴더를 선택
├─ Disc A    트랙 01~10     BIN 10개 + CUE 1개
├─ Disc B    트랙 01~13     BIN 13개 + CUE 1개
└─ Disc C    트랙 01~15     BIN 15개 + CUE 1개
~~~

분할본은 **BIN 38개**가 필요합니다. 트랙 01은 데이터, 02부터는 음성·음악입니다. 합본은 오디오까지 포함된 BIN이 CD마다 한 개면 됩니다. 파일명과 폴더명은 바꾸지 않아도 됩니다. 원본 CUE는 그대로 두세요. 패처가 BIN의 해시로 트랙 순서를 찾아 합본용 CUE를 새로 만듭니다.

- **원본 검사**로 누락되거나 내용이 다른 트랙 번호를 확인할 수 있습니다.
- **원본 병합만**을 누르면 `Nadia-JP-Merged`에 일본판 BIN/CUE 3쌍을 저장합니다. 한글판을 만들 때 이 버튼을 먼저 누를 필요는 없습니다.

**원본 게임 CD와 BIOS는 배포 파일에 포함되어 있지 않습니다.** 원본과 기존 결과 폴더는 덮어쓰지 않습니다.

원본 검사에서 특정 CD와 트랙 번호가 표시되면 해당 BIN이 없거나 내용이 다른 경우입니다. [원본 트랙별 해시](docs/HASHES.md)로 확인하세요. ISO, CHD, 이미 패치한 BIN은 직접 입력할 수 없습니다.

## 실행 방법

### RetroArch

**Fujitsu - FM Towns (Geartowns)** 코어에서 `NADIA-KR.m3u`를 여세요. 처음 설치할 때는 결과 폴더의 파일 8개를 함께 복사하세요. v0.7에서 업데이트할 때는 위 안내대로 BIN 세 개만 교체하세요.

- 테스트 환경에서는 시스템 디렉터리의 `geartowns` 폴더에 `FMT_SYS.ROM`, `FMT_DOS.ROM`, `FMT_FNT.ROM`, `FMT_DIC.ROM`, `FMT_F20.ROM`, `MYTOWNS.ROM`을 두고 메모리 4 MB, CD-ROM 부팅으로 설정했습니다.
- CD 교체 안내가 뜨면 **빠른 메뉴 → 디스크 제어 → 꺼내기 → NADIA B 또는 C 선택 → 넣기**를 진행한 뒤 게임의 안내창을 클릭하세요.
- `NADIA Save (FD0)`는 저장용 플로피입니다. CD를 교체할 때는 이 항목을 건너뛰세요. 기존 판에서 옮길 때는 게임 안에서 저장하고 세이브를 백업한 뒤 새로 부팅하세요. 이전 판의 강제 저장 상태에는 이전 실행 코드가 남을 수 있습니다.

### FM TOWNS 실기

혼합 모드 CD 기록 프로그램에서 `NADIA-A.cue`, `NADIA-B.cue`, `NADIA-C.cue`를 각각 열어 한 장씩 기록하세요. 같은 이름의 BIN을 CUE 옆에 두고 트랙 간격은 그대로 유지하세요. ISO로 변환하면 음성 트랙이 빠집니다.

A로 부팅하고 교체 안내에 따라 B와 C를 넣습니다. 저장하려면 0번 드라이브에 쓰기 가능한 게임용 플로피를 준비하세요. M3U와 HDM은 CD 기록에 사용하지 않습니다. **실제 본체의 CD-R 인식과 플레이는 아직 확인하지 못했습니다.**

## 패치 전후 SHA-256

일본판은 각 CD의 원본 BIN을 **CUE의 FILE 순서대로** 이어 붙인 값입니다. 간격이나 패딩을 추가하지 않습니다. 패치 후는 완성된 `NADIA-A.bin`, `NADIA-B.bin`, `NADIA-C.bin` 전체의 값입니다. 분할본은 아래의 데이터 트랙 해시와 비교하세요.

| CD | 구분 | SHA-256 |
|:--:|:--:|:--|
| A | 패치 전 | `08470370d4ed9cc6362fe30e9cadfd8142713a507d03932873aaf0230f871ca2` |
| A | 패치 후 | `e7e2381b5673afe2465b667ffa7148e8a4bff7725ad603ca3feb97f023fb31e6` |
| B | 패치 전 | `73e8ef171d383803d9e769893189b842db362ae288b31bdf431d8c31180f281f` |
| B | 패치 후 | `5be70a782014fcc18593415b10ccfd9abb09f16a11ff21240d9308810b6426a0` |
| C | 패치 전 | `70fe5c5e5ac8a8cc00a4110d7af3b4393a71c4e1054a67e1b9ed95b4d2338257` |
| C | 패치 후 | `52b6f43473c050625b814913e4bdea31eeee0fa0c0d63ea2686278aab9b5957a` |

<details>
<summary>트랙 01 패치 전후 SHA-256 · 각 62,445,600바이트</summary>

| CD | 구분 | SHA-256 |
|:--:|:--:|:--|
| A | 패치 전 | `a5d2f3d7a314cb38c1a1256c4d43a11e2735ae19021c2e8b206c9494c9f89fea` |
| A | 패치 후 | `2ddd13006d73090cd95519f1592245767acdf5e8428ee29303411d65cd374ee4` |
| B | 패치 전 | `28880bf0d786c76ffb8748985374cac54194d492059984edf29a62402edbafb4` |
| B | 패치 후 | `5f432d9d4bd003a1f17708863f1ab5488f7a5c0c38e6d28eb1210c52bc29780a` |
| C | 패치 전 | `047c15d97e50b384e1ee8a96c550f07b3564df4283b7c1d2452d753e759fdc8b` |
| C | 패치 후 | `88d88db84312b70d49867c8e706d3eedd67efd4ef44c45347a3691ccd2de4eb9` |

</details>

[전체 해시 목록](docs/HASHES.md)에는 분할 원본 38개 트랙과 BPS, CUE, M3U, 빈 저장 플로피의 해시도 있습니다. Windows PowerShell에서 결과 폴더를 열고 다음 명령으로 대조할 수 있습니다.

```powershell
Get-FileHash -Algorithm SHA256 -Path .\NADIA-*.bin | Format-List Path, Hash
```

## 가고일 장면과 검증 범위

오프닝에서 가고일 쪽으로 이동할 때 일본판은 화면을 55단계로 나눠 움직입니다. 이 속도감은 유지하면서, 화면 두 장을 번갈아 표시할 때 양쪽에 자막을 미리 그리도록 수정했습니다. PC에서 같은 구간을 측정한 결과입니다.

| 비교 대상 | 초당 화면 이동 횟수 | 이동 중 자막이 사라진 프레임 |
| --- | ---: | ---: |
| 일본판 | 3.03 | 자막 없음 |
| 수정 전 한글판 | 2.82 | 63 |
| v0.7 측정값 | 2.92 | 0 |

기계번역 초안을 수동으로 교정했습니다. 전 분기 완주와 모든 음성의 자막 타이밍, 배경에 남은 일본어는 검수 중입니다. 오류를 제보할 때는 CD 문자, 직전 선택지, 화면과 실행 환경을 함께 적어 주세요. 원본 이미지나 BIOS는 첨부하지 마세요.

## 패처 소스와 수동 적용

[패처 소스](tools/patch.py)는 Python 3.10 이상에서 표준 라이브러리로 실행됩니다. 저장소 전체를 내려받고 루트에서 아래와 같이 실행하세요. 첫 인자는 원본 폴더, 두 번째 인자는 새로 만들 결과 폴더입니다. 인자 없이 실행하면 Tk 화면이 열립니다.

```powershell
python tools/patch.py "D:\Nadia-JP" "D:\Nadia-KR-v0.71"
```

아래 두 명령으로 원본 검사와 일본판 병합만 실행할 수도 있습니다.

~~~powershell
python tools/patch.py --check "D:\Nadia-JP"
python tools/patch.py --merge-only "D:\Nadia-JP" "D:\Nadia-JP-Merged"
~~~

다른 BPS 패처로 작업할 때는 [patch 폴더](patch)의 디스크별 BPS를 **분할본의 해당 트랙 01에만** 적용하세요. 분할본을 그대로 쓸 경우 기존 CUE가 가리키는 파일명과 원본 오디오 트랙을 유지하세요. 저장소의 CUE는 합본 BIN 전용입니다.

원작의 저작권은 각 권리자에게 있습니다. 한글 글꼴은 [Neo둥근모의 SIL Open Font License](NeoDunggeunmo-OFL.txt)를 따릅니다.
