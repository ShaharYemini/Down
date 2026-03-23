@echo off
REM ─────────────────────────────────────────────────────────────────────────
REM  build.bat  –  builds Down.exe from Down2.py using PyInstaller
REM
REM  Expected folder layout next to this script:
REM    Down2.py
REM    imgs\          (all .png files)
REM    sounds\        (boom.wav, laser.wav, background-music.mp3)
REM    high_score     (optional – created automatically on first run if absent)
REM ─────────────────────────────────────────────────────────────────────────

pip install -r requirements.txt

pyinstaller ^
    --onefile ^
    --windowed ^
    --name "Down" ^
    --add-data "imgs;imgs" ^
    --add-data "sounds;sounds" ^
    --icon "imgs\icon.ico" ^
    Down2.py

echo.
echo Build complete.  Your executable is at:  dist\Down.exe
pause
