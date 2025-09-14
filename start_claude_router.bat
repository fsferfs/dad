@echo off
echo 启动 Claude Code Router...
echo 请确保您已经在配置文件中设置了正确的 API 密钥
echo 配置文件位置: %USERPROFILE%\.claude-code-router\config.json
echo.
npx @musistudio/claude-code-router start
pause