@echo off
setlocal
cd /d %~dp0
REM 通过 waitress 以 0.0.0.0:8001 启动生产服务
python -m waitress --host=0.0.0.0 --port=8001 agent.server:app
endlocal
