@echo off
setlocal
cd /d %~dp0\agent
python server.py
endlocal
