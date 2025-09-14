@echo off
echo ========================================
echo    Claude Code Router 控制面板
echo ========================================
echo.
echo 请选择要执行的操作:
echo.
echo 1. 启动服务 (start)
echo 2. 停止服务 (stop)
echo 3. 重启服务 (restart)
echo 4. 查看状态 (status)
echo 5. 打开 Web UI (ui)
echo 6. 执行代码命令 (code)
echo 7. 查看版本信息 (version)
echo 8. 退出
echo.
set /p choice=请输入选项 (1-8): 

if "%choice%"=="1" goto start
if "%choice%"=="2" goto stop
if "%choice%"=="3" goto restart
if "%choice%"=="4" goto status
if "%choice%"=="5" goto ui
if "%choice%"=="6" goto code
if "%choice%"=="7" goto version
if "%choice%"=="8" goto exit
goto invalid

:start
echo.
echo 启动 Claude Code Router 服务...
npx @musistudio/claude-code-router start
goto end

:stop
echo.
echo 停止 Claude Code Router 服务...
npx @musistudio/claude-code-router stop
goto end

:restart
echo.
echo 重启 Claude Code Router 服务...
npx @musistudio/claude-code-router restart
goto end

:status
echo.
echo 查看服务状态...
npx @musistudio/claude-code-router status
goto end

:ui
echo.
echo 打开 Web UI...
npx @musistudio/claude-code-router ui
goto end

:code
echo.
set /p command=请输入要执行的代码命令: 
echo 执行命令: %command%
npx @musistudio/claude-code-router code "%command%"
goto end

:version
echo.
echo 查看版本信息...
npx @musistudio/claude-code-router -v
goto end

:invalid
echo.
echo 无效选项，请重新选择！
echo.
goto start

:end
echo.
pause
goto start

:exit
echo.
echo 再见！
exit