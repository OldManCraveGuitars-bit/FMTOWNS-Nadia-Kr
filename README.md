<p align="center"><img src="screenshots/title.png" width="720" alt="신비한 바다의 나디아 한글 타이틀"></p>

# 신비한 바다의 나디아 · FM TOWNS 한글 패치 v0.9

**[Windows 패처 R9 다운로드](https://github.com/OldManCraveGuitars-bit/FMTOWNS-Nadia-Kr/releases/download/v0.9/FMTOWNS-Nadia-Kr-v0.9-Windows-R9.zip)** · [릴리스](https://github.com/OldManCraveGuitars-bit/FMTOWNS-Nadia-Kr/releases/tag/v0.9) · [ZIP과 EXE 해시](https://github.com/OldManCraveGuitars-bit/FMTOWNS-Nadia-Kr/releases/download/v0.9/SHA256SUMS-v0.9-R9.txt) · [디스크 해시](docs/HASHES.md) · [오류 제보](https://github.com/OldManCraveGuitars-bit/FMTOWNS-Nadia-Kr/issues)

FM TOWNS 일본판 《신비한 바다의 나디아》 CD 3장에 적용하는 비공식 한글 패치입니다. Windows 패처에서 음성 방식을 고르면 원본 검사부터 트랙 병합, 한글 패치, 결과 검증까지 한 번에 진행합니다. 게임 원본과 BIOS는 포함하지 않습니다.

## 음성 선택

| 패처 설정 | 대사가 들리는 방식 | BIN 3장 합계 | 작업 공간 권장 |
| --- | --- | ---: | ---: |
| **모노** · 기본값 | 선택한 대사를 양쪽 스피커에서 똑같이 재생합니다. | 2.51 GB | 3.4 GB |
| **스테레오** · 원본 좌우 분리 | 일본판의 채널 배치를 유지합니다. 한쪽에서만 대사가 들릴 수 있습니다. | 1.49 GB | 1.6 GB |

원본은 서로 다른 대사를 왼쪽과 오른쪽에 저장하고 장면에 맞는 채널을 재생합니다. **이어폰 양쪽에서 대사를 들으려면 모노를 고르세요.** 모노판은 선택한 채널의 PCM 샘플을 양쪽으로 복사하고 게임에서 CD 재생 위치를 조정합니다. 스테레오판은 일본판의 CD 오디오 35개 트랙을 그대로 유지합니다. 두 방식 모두 번역과 자막은 같으며 영상과 음성을 재인코딩하지 않습니다.

## v0.9 변경점

- 일반 대사는 검정, 본편의 음성 자막은 스피커 표시와 남색 글자로 구별합니다. 대화창이 가득 차면 아래로 늘어나고 자막이 끝나면 원래 크기로 돌아옵니다. 오프닝은 흰색 자막만 표시합니다.
- ‘노’, ‘호’, ‘모’, ‘요’ 등의 획 간격을 손보고, 긴 문장은 문장과 어절의 경계에 맞춰 줄을 나눴습니다.
- 본문 21곳과 음성 자막 21곳의 번역을 다듬었습니다. 다음 대사의 시작 시각을 유지하면서 짧은 자막 공백 130곳을 줄였습니다.

| 함교 지문 | 어뢰 요격 장면의 문장 나누기 |
|:---:|:---:|
| ![함교 지문](screenshots/v09-bridge.png) | ![어뢰 요격 지문](screenshots/v09-torpedo.png) |
| **본편 음성 자막** | **오프닝 자막** |
| ![남색 음성 자막](screenshots/v09-voice.png) | ![흰색 오프닝 자막](screenshots/v09-opening.png) |

## 패치 방법

1. [패처 ZIP](https://github.com/OldManCraveGuitars-bit/FMTOWNS-Nadia-Kr/releases/download/v0.9/FMTOWNS-Nadia-Kr-v0.9-Windows-R9.zip)을 풀고 Windows 64비트에서 `NadiaCDPatcher.exe`를 실행하세요.
2. 일본판 CD A·B·C가 들어 있는 **상위 폴더 하나**를 선택하세요. 원본은 먼저 압축을 풀어 주세요.
3. 결과를 저장할 위치와 **모노** 또는 **스테레오**를 선택한 뒤 **한글 패치**를 누르세요.
4. 결과 폴더는 `Nadia-KR-v0.9-Mono` 또는 `Nadia-KR-v0.9-Stereo`입니다. 처음 설치할 때는 결과물 8개를 함께 복사하세요.

~~~text
Nadia                       ← 이 폴더를 선택
├─ Disc A    트랙 01~10     BIN 10개 + CUE 1개
├─ Disc B    트랙 01~13     BIN 13개 + CUE 1개
└─ Disc C    트랙 01~15     BIN 15개 + CUE 1개
~~~

분할본은 **BIN 38개**가 필요합니다. 트랙 01은 데이터, 02부터는 음성·음악입니다. 합본은 오디오까지 포함된 BIN이 CD마다 한 개면 됩니다. 파일명과 폴더명은 바꾸지 않아도 됩니다. 원본 CUE는 그대로 두세요. 패처가 BIN의 해시로 트랙 순서를 찾아 합본용 CUE를 새로 만듭니다.

- **원본 검사**로 누락되거나 내용이 다른 트랙 번호를 확인할 수 있습니다.
- **원본 병합만**을 누르면 `Nadia-JP-Merged`에 일본판 BIN/CUE 3쌍을 저장합니다. 한글판을 만들 때 이 버튼을 먼저 누를 필요는 없습니다.

ISO, CHD, 한글 패치가 이미 적용된 BIN은 입력할 수 없습니다. 누락된 트랙은 [일본판 트랙 해시](docs/HASHES.md)로 확인하세요.

## 이전 버전에서 업데이트하거나 음성 방식을 바꿀 때

1. 게임 안에서 저장하고 종료한 뒤 저장용 플로피와 에뮬레이터의 세이브 폴더를 백업하세요.
2. 일본판 원본으로 새 결과물을 만드세요. 기존 폴더의 **BIN 3개와 CUE 3개를 함께 교체**하세요. 특히 B와 C의 오디오 위치가 모드에 따라 달라집니다.
3. 기존 **HDM과 D77은 유지**하세요. 새로 부팅해 게임 안에서 불러오세요. 에뮬레이터 강제 저장 상태에는 이전 코드가 남을 수 있습니다.

## 실행 방법

### KairoTowns · 안드로이드

게임 폴더에 새 파일을 넣거나 기존 BIN과 CUE를 교체한 뒤에는 다음 순서로 디스크 정보를 다시 읽어 주세요.

1. 게임 목록 왼쪽 위 **☰ 메뉴**를 엽니다.
2. **라이브러리 관리**를 선택합니다.
3. **모든 파일 다시 확인**을 누릅니다.

같은 이름으로 파일을 교체하면 일반 **새로고침**만으로는 변경 사항이 반영되지 않을 수 있습니다.

- `NADIA-A.cue`에 해당하는 **CD-ROM** 항목을 선택하세요. `NADIA-USER`는 저장용 플로피입니다.
- **게임 설정 → 플로피 A**에서 기존 저장 디스크를 연결하세요. 처음 시작할 때는 패처가 만든 `NADIA-USER.hdm`을 사용할 수 있습니다.

### RetroArch

**Fujitsu - FM Towns (Geartowns)** 코어로 `NADIA-KR.m3u`를 여세요. CD 교체 안내가 뜨면 **빠른 메뉴 → 디스크 제어 → 꺼내기 → NADIA B 또는 C 선택 → 넣기**를 진행하고 게임의 안내창을 클릭하세요. `NADIA Save (FD0)`는 저장 플로피입니다.

### FM TOWNS 실기

혼합 모드 기록 프로그램에서 선택한 판의 CUE를 각각 열고 CD-R 한 장씩 기록하세요. 같은 이름의 BIN은 CUE 옆에 두세요. M3U와 HDM은 CD 기록에 사용하지 않습니다. A로 부팅한 뒤 저장용 플로피는 0번 드라이브에 넣습니다.

| CD | 모노 · 분/초/프레임 | 모노 필요 섹터 | 스테레오 · 분/초/프레임 |
|:--:|:--:|--:|:--:|
| A | 79:05:00 | 355,875 | 45:05:00 |
| B | 78:25:36 | 352,911 | 45:58:00 |
| C | 79:54:57 | 359,607 | 49:45:00 |

모노판은 80분 CD-R 3장을 기준으로 구성했습니다. 기록 프로그램에서 남은 용량을 확인하고 트랙 간격을 추가하지 마세요. **실물 FM TOWNS와 CD-R 기록은 아직 검증하지 못했습니다.**

## 패치 전후 SHA-256

일본판은 각 CD의 트랙을 원본 CUE 순서로 합친 값입니다. 한글판은 완성된 BIN 전체의 값입니다.

| CD | 파일 | SHA-256 |
|:--:|:--|:--|
| A | 일본판 원본 | `08470370d4ed9cc6362fe30e9cadfd8142713a507d03932873aaf0230f871ca2` |
| A | 모노 | `2b019de32ea0bfbe8b12b165116eb9673e8eaed768fdb309da7fdffd06039af1` |
| A | 스테레오 | `8908086f848aafeacb02808406af53514422c779223639c24a7d1f7a0d288f71` |
| B | 일본판 원본 | `73e8ef171d383803d9e769893189b842db362ae288b31bdf431d8c31180f281f` |
| B | 모노 | `79f8076a7f36754ab0e61013ed62aa202e6f35e63b46a0eb15cd01ec3fccb8a7` |
| B | 스테레오 | `292a44afd2294f4b4eb19d8bc6e99655a1d68030b74882bc8194ca3da4c7d9d7` |
| C | 일본판 원본 | `70fe5c5e5ac8a8cc00a4110d7af3b4393a71c4e1054a67e1b9ed95b4d2338257` |
| C | 모노 | `af74fc2d391e552006aae9fda7e099c08cb7b8c042ca994c63f207739b0cdd8a` |
| C | 스테레오 | `5ef0e37cf29b219ded825c6aff87afe509039613fc8b245e6ed550fee59fa726` |

[전체 해시 목록](docs/HASHES.md)에서 원본 38개 트랙과 두 방식의 개별 파일을 확인할 수 있습니다.

~~~powershell
Get-FileHash -Algorithm SHA256 -Path .\NADIA-*.bin | Format-List Path, Hash
~~~

## 한글화 범위

| 항목 | v0.9에 적용한 내용 |
| --- | --- |
| 대사와 메뉴 | 본문 2,404건, 메뉴 1,115건, 명령과 화면 지문 225건을 번역했습니다. 시스템 문구 26건과 크레디트 80줄도 반영했습니다. |
| 타이틀과 글꼴 | 원작의 붓글씨를 살린 한글 로고와 Neo둥근모 기반 글꼴을 적용했습니다. 띄어쓰기는 반각으로 맞췄고 상단의 영문 명령은 유지했습니다. |
| 음성 자막 | CD 음성 3,647구간과 장면 전환 노래 한 곳에 자막을 넣었습니다. 게임이 재생 위치에 맞춰 최대 두 줄까지 그립니다. |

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

## 가고일 장면과 검증 범위

오프닝에서 가고일 쪽으로 이동할 때 일본판은 화면을 55단계로 나눠 움직입니다. 이 속도감은 유지하면서, 화면 두 장을 번갈아 표시할 때 양쪽에 자막을 미리 그리도록 수정했습니다. PC에서 같은 구간을 측정한 결과입니다.

| 비교 대상 | 초당 화면 이동 횟수 | 이동 중 자막이 사라진 프레임 |
| --- | ---: | ---: |
| 일본판 | 3.03 | 자막 없음 |
| 수정 전 한글판 | 2.82 | 63 |
| v0.7 측정값 | 2.92 | 0 |

기계번역 초안을 수동으로 교정했습니다. 전 분기 완주와 모든 음성의 자막 타이밍, 배경에 남은 일본어는 검수 중입니다. 오류를 제보할 때는 CD 문자, 직전 선택지, 화면과 실행 환경을 함께 적어 주세요. 원본 이미지나 BIOS는 첨부하지 마세요.

## 패처 소스

[패처 소스](tools/patch.py)는 Python 3.10 이상에서 표준 라이브러리로 실행됩니다. 저장소 전체를 내려받고 루트에서 실행하세요. 인자를 생략하면 Tk 화면이 열립니다. 입력 폴더와 새 결과 폴더만 지정하면 기본값인 모노를 사용합니다.

~~~powershell
python tools/patch.py --check "D:\Nadia-JP"
python tools/patch.py --mono "D:\Nadia-JP" "D:\Nadia-KR-v0.9-Mono"
python tools/patch.py --stereo "D:\Nadia-JP" "D:\Nadia-KR-v0.9-Stereo"
python tools/patch.py --merge-only "D:\Nadia-JP" "D:\Nadia-JP-Merged"
~~~

모노판은 BPS 적용 후 음성 트랙을 재배치합니다. 완성된 CD를 만들 때는 패처를 사용하세요.

원작의 저작권은 각 권리자에게 있습니다. 한글 글꼴은 [Neo둥근모의 SIL Open Font License](NeoDunggeunmo-OFL.txt)를 따릅니다.
