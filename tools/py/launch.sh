cd "D:/3ds/키드이카루스_파르테나의거울/_work"
ROM="${1:-D:\3ds\키드이카루스_파르테나의거울\_work\p0.cxi}"
powershell -NoProfile -Command "Start-Process -FilePath 'tools\azahar\azahar-windows-msvc-2127.0.1\azahar.exe' -ArgumentList '\"$ROM\"' "
sleep 8
python -c "import ctypes,sys;sys.path.insert(0,'scripts');import emu;ctypes.windll.user32.ShowWindow(emu.find_main(),4)"
