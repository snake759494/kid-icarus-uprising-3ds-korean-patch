# 재빌드

## 준비물

- Python 3.11 이상, `pip install pillow numpy scipy numba keystone-engine capstone fonttools`
- Git for Windows의 bash
- [3dstool](https://github.com/dnasdw/3dstool)의 `3dstool.exe` (`tools/3dstool/`에 둡니다)
- 원본 일본판 CIA(Rev 1). MD5가 README 표의 값이어야 합니다.
- 글꼴(`docs/FONT_CREDITS.md`)
- (배포 파일을 만들 때) xdelta3

## 폴더 배치

```
상위 폴더/
  Shin Hikari Shinwa - Palutena no Kagami (Japan) (Rev 1).cia
  NanumSquareNeo-*.ttf, SeoulHangang*.ttf
  저장소/
    tools/py, text, ...
```

빌드 코드는 저장소를 작업 폴더로, `scripts/`와 `tr/` 경로를 가정합니다. `make_rom.sh`·`build.py` 안의 절대 경로는 자기 환경에 맞게 고칩니다.

## 순서

```bash
mkdir -p scripts tr && cp -r tools/py/* scripts/ && cp text/*.json tr/
T=tools/3dstool/3dstool.exe
# 1) CIA에서 content0/1 꺼내기 (make_cia.py의 오프셋 계산과 같은 방식, 헤더 0x2020 다음 64바이트 정렬)
python - <<'P'
import struct
f=open('../Shin Hikari Shinwa - Palutena no Kagami (Japan) (Rev 1).cia','rb'); h=f.read(0x20)
hs,_,_,cs,tk,tm,me,cz=struct.unpack_from('<IHHIIIIQ',h); al=lambda x:(x+63)//64*64
o=al(al(al(al(hs)+cs)+tk)+tm)
for n,sz in (('p0.cxi',1593288192),('p1.cfa',360960)):
    f.seek(o); open(n,'wb').write(f.read(sz)); o+=sz
P
$T -xvtf cxi p0.cxi --header ncchheader.bin --exh exh.bin --plain plain.bin --exefs exefs.bin --romfs romfs.bin
$T -xvtf romfs romfs.bin --romfs-dir romfs && $T -xvtf exefs exefs.bin --exefs-dir exefs --header exefsheader.bin
rm p0.cxi romfs.bin exefs.bin
# 2) 전자설명서 복호 재포장
$T -xvtf cfa p1.cfa --header m_h.bin --romfs m_r.bin && $T -xvtf romfs m_r.bin --romfs-dir m_d
$T -cvtf romfs m_r2.bin --romfs-dir m_d && $T -cvtf cfa p1_dec.cfa --not-encrypt --header m_h.bin --romfs m_r2.bin
# 3) 공용 글꼴 메트릭 원본: Azahar에서 게임 실행 중 0x18000080의 CFNU를 덤프·역재배치해 sharedfont_jp.bcfnt 로 저장
# 4) 일본어 대조표와 텍스처 색인
python scripts/make_src.py
python scripts/dumptex.py romfs/jp/menu romfs/jp/0.arc romfs/jp/00.arc romfs/jp/1.arc romfs/jp/info
# 5) 그림 글자: scripts/img_0~3/*.py, scripts/logo.py 실행 → img_ko/
# 6) 빌드
python scripts/build.py          # 번역 적용, MSBT·darc·zrc 재포장, 한글 글꼴 생성 → out_romfs/, font_kr.bcfnt
python scripts/imgbuild.py all   # 텍스처 교체
bash scripts/make_rom.sh         # romfs 재생성 → 글꼴 오프셋으로 code.bin 패치 → new.cxi
python scripts/make_cia.py "../Shin Hikari Shinwa - Palutena no Kagami (Japan) (Rev 1).cia" new.cxi "../Shin Hikari Shinwa - Palutena no Kagami (Korean).cia" p1_dec.cfa
```

## 배포 파일 만들기

```bash
xdelta3 -e -0 -B 2147483648 -s "../Shin Hikari Shinwa - Palutena no Kagami (Japan) (Rev 1).cia" "../Shin Hikari Shinwa - Palutena no Kagami (Korean).cia" KidIcarusUprising_3DS_KO_v1.0.xdelta
```

결과 CIA의 MD5가 README 표의 값과 같으면 배포판과 같은 결과입니다(LZ11 재압축·텍스처 인코딩이 결정적이므로 같은 입력이면 같은 결과).
