# 신·광신화 파르테나의 거울 3DS 한글패치

닌텐도 3DS 일본판 **신·광신화 파르테나의 거울(新・光神話 パルテナの鏡, 영문명 Kid Icarus: Uprising)**용 비공식 한국어 패치입니다. 스토리 대사, 메뉴, 도감, 팁, 스태프롤과 그림 글자를 한국어로 바꿨습니다.

- **게임 문장:** 1~25장 스토리 대사(파르테나·피트·나츄레 등 실황 대화), 메뉴·옵션·안내 문구, 신기·기적·적·캐릭터·아이템·스테이지 이름과 도감 설명, 보물고(도전 과제) 조건, 로딩 팁, 다같이(멀티) 화면, 세이브·통신 메시지, 스태프롤
- **그림 글자:** 타이틀 로고, 메인·혼자서·다같이·컬렉션·옵션 메뉴 버튼, 챕터 선택 배너, 챕터 제목, 보스 이름 배너, 튜토리얼 그림, 결과·순위 표시 등 텍스처 약 260장
- **글꼴:** 이 게임은 본문을 본체 공용 글꼴로 그리므로, 실행 파일을 조금 고쳐 공용 글꼴 대신 romfs의 한글 글꼴(`jp/font_kr.bcfnt`)을 읽게 했습니다. 스태프롤 전용 글꼴도 한글로 다시 만들었습니다.

8,124개 고유 문장(원문 약 17만 자)을 모두 직접 번역했습니다. 현재 배포판은 **v1.1 (2026-12-01)**입니다.

[패치 다운로드](https://github.com/snake759494/kid-icarus-uprising-3ds-korean-patch/releases/latest) · [기술 설명](docs/TECHNICAL.md) · [재빌드](docs/BUILD.md) · [변경 기록](CHANGELOG.md) · [권리 안내](RIGHTS.md)

![타이틀](docs/images/01_title.png)

릴리즈에 첨부한 파일은 한글패치 **KidIcarusUprising_3DS_KO_v1.1.xdelta** 하나입니다.

저장소에는 제작 소스와 한국어 번역만 공개합니다. 다음 파일은 넣지 않았습니다.
- 원본 CIA와 패치를 적용한 CIA
- 게임에서 추출한 파일
- 일본어 원문
- 글꼴 파일과 외부 실행 파일

GitHub가 자동으로 만드는 Source code ZIP/TAR는 저장소 소스를 압축한 것이며, 게임 파일이 아닙니다.

## 게임 소개 및 대상 버전

『신·광신화 파르테나의 거울』은 소라(Project Sora)가 개발하고 닌텐도가 2012년 3월 22일 일본에서 발매한 닌텐도 3DS용 액션 슈팅 게임입니다. 패미컴 디스크 시스템 『광신화 파르테나의 거울』(1986)의 25년 만의 후속작으로, 천사 피트가 여신 파르테나의 인도를 받아 명부군과 싸웁니다. 각 장은 하늘을 나는 **공중전**과 땅을 달리는 **지상전**으로 이루어지고, 전투 내내 등장인물들이 쉴 새 없이 주고받는 대화가 특징입니다. 무기인 「신기」를 모으고 합성하는 요소, 난이도를 하트로 거는 「진심도」, 최대 6명이 대전하는 「다같이」 모드가 들어 있습니다.

이 패치는 **일본판 CIA Rev 1(타이틀 ID 0004000000030000)**에만 적용됩니다. 파일 이름보다 아래 표의 크기와 해시가 맞는지가 중요합니다.

## 적용할 원본

| 항목 | 값 |
| --- | --- |
| 타이틀 ID | 0004000000030000 (CTR-P-AKDJ) |
| 원본 형식 | 일본판 .cia (Rev 1) |
| **원본 MD5** | `057fe496d4f1eeb0956fb8d7d11922f1` |
| 원본 크기 | 1,593,678,848 바이트 |
| 원본 SHA-1 | `0acc94bdd3411ff1f34ead9a70a8c0be3e1ee0cf` |
| xdelta 파일 크기 | 1,410,526,578 바이트 |
| xdelta SHA-256 | `9b85aea724ac32db869ad6555f8e3fbce4225eb273f4de2eeca6c2e5a126c465` |
| 적용 결과 크기 | 1,595,452,416 바이트 |
| 적용 결과 MD5 | `4505a0e2de1682c2e67c71f5e18c0a3c` |
| 적용 결과 SHA-1 | `53aa34c61b2d6ea8049096362e4d41acfa3754fb` |

원본 게임 파일은 사용자가 직접 준비해야 합니다. 결과 CIA는 본 콘텐츠·전자설명서를 복호화(NoCrypto)한 상태라 원본과 내용이 거의 전부 달라지므로 xdelta가 큽니다.

## 패치 적용 방법

### 1. 해시 확인

```powershell
Get-FileHash -Algorithm MD5 -LiteralPath '.\Shin Hikari Shinwa - Palutena no Kagami (Japan) (Rev 1).cia'
```

위 표와 다르면 적용을 중단하세요.

### 2. xdelta UI로 적용

1. 릴리즈에서 `KidIcarusUprising_3DS_KO_v1.1.xdelta`를 받습니다.
2. xdelta3 패치를 지원하는 도구에서 **Apply Patch** 기능을 엽니다.
3. **Patch**에는 xdelta 파일을, **Source File**에는 해시가 일치하는 원본 `.cia`를 선택합니다.
4. **Output File**에는 새 파일 이름을 지정합니다(예: `Shin Hikari Shinwa - Palutena no Kagami (Korean).cia`).

xdelta는 호환성을 위해 압축 없이(`-0`) 만들었습니다. xdelta 자체는 [공식 프로젝트](https://github.com/jmacd/xdelta)를 참고하세요.

### 명령줄로 적용

```powershell
.\xdelta3.exe -d -s '.\Shin Hikari Shinwa - Palutena no Kagami (Japan) (Rev 1).cia' '.\KidIcarusUprising_3DS_KO_v1.1.xdelta' '.\Shin Hikari Shinwa - Palutena no Kagami (Korean).cia'
```

### 3. 설치·실행

- 결과 CIA를 Azahar 등 3DS 에뮬레이터에 설치(File → Install CIA)한 뒤 실행합니다.
- 실기에서는 CFW 환경의 CIA 설치 도구로 설치합니다. 원본 일본판을 먼저 지우고 설치하세요. 세이브 데이터는 그대로 이어서 쓸 수 있습니다.

## 스크린샷

| | |
| --- | --- |
| ![메인 메뉴](docs/images/02_main.png) | ![1장](docs/images/03_ch1.png) |
| ![전투 중 대화](docs/images/04_ch1d.png) | ![컬렉션](docs/images/05_collection.png) |
| ![피규어 도감](docs/images/06_figure.png) | ![피규어 뽑기](docs/images/07_multi.png) |

## 알려진 한계

- Azahar(에뮬레이터)에서 설치·부팅, 타이틀·메뉴·튜토리얼·1장 플레이·컬렉션 화면을 직접 확인했습니다. 2장 이후 대사와 다같이(온라인) 모드는 줄 폭 계산으로만 확인했습니다.
- 3DS 실기에서는 확인하지 못했습니다. 공용 글꼴 영역에 한글 글꼴을 덮어쓰는 방식이라 실기 동작 확인이 필요합니다.
- 스태프 이름의 한국어 독음 중 드문 이름은 추정입니다.
- 스테이지 3D 배경 속 장식 문자 일부는 원래 그대로입니다.

## 저장소 구성

| 경로 | 내용 |
| --- | --- |
| `text/ko_*.json` | 고유 문장 id별 한국어 번역(일본어 없음) |
| `text/fix_*.json` | 줄 폭·줄바꿈 수정 번역 |
| `tools/py/` | 추출·빌드·글꼴·텍스처·코드 패치·검증 스크립트 |
| `docs/` | 기술 설명, 재빌드 방법, 글꼴 정보, 스크린샷 |

## 실기에서 시작하자마자 꺼질 때

- v1.0에서는 Luma3DS의 게임 패치(LayeredFS)와 충돌해 loader 예외 화면이 뜰 수 있었습니다. **v1.1로 다시 설치하세요.**
- SD 카드에 `/luma/titles/0004000000030000/` 폴더(다른 패치나 모드의 파일)가 남아 있으면 이 패치의 파일을 덮어쓸 수 있습니다. 폴더 이름을 바꾸거나 지우세요.
