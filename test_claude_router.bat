@echo off
echo ========================================
echo    Claude Code Router 安装测试
echo ========================================
echo.

echo 1. 检查版本信息...
npx @musistudio/claude-code-router -v
echo.

echo 2. 检查服务状态...
npx @musistudio/claude-code-router status
echo.

echo 3. 检查配置文件...
if exist "%USERPROFILE%\.claude-code-router\config.json" (
    echo ✅ 配置文件存在: %USERPROFILE%\.claude-code-router\config.json
) else (
    echo ❌ 配置文件不存在
)
echo.

echo 4. 显示帮助信息...
npx @musistudio/claude-code-router -h
echo.

echo ========================================
echo 测试完成！
echo.
echo 下一步操作:
echo 1. 编辑配置文件设置 API 密钥
echo 2. 运行 start_claude_router.bat 启动服务
echo 3. 或运行 claude_router_commands.bat 使用控制面板
echo ========================================
pause