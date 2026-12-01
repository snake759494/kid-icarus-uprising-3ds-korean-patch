#!/bin/bash
# out_romfs + 한글폰트 -> romfs 재빌드, 폰트 오프셋으로 code.bin 패치, new.cxi 생성
set -e
cd "D:/3ds/키드이카루스_파르테나의거울/_work"
T=tools/3dstool/3dstool.exe
rm -rf _rb && mkdir _rb
cp -al romfs _rb/romfs
( cd out_romfs && find . -type f ) | while read f; do rm -f "_rb/romfs/$f"; cp "out_romfs/$f" "_rb/romfs/$f"; done
cp font_kr.bcfnt _rb/romfs/jp/font_kr.bcfnt
$T -cvtf romfs _rb/romfs.bin --romfs-dir _rb/romfs >/dev/null
FF=$(python scripts/findfont.py _rb/romfs.bin font_kr.bcfnt); read OFF SIZE <<< "$FF"
python scripts/codepatch.py $OFF $SIZE
$T -cvtf cxi new.cxi --not-encrypt --header ncchheader.bin --exh exh_kr.bin --plain plain.bin --exefs out_exefs.bin --romfs _rb/romfs.bin >/dev/null
rm -rf _rb
ls -la new.cxi
