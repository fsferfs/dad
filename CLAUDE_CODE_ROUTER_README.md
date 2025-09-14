# Claude Code Router 安装和配置指南

## 已完成的安装步骤

✅ 已安装 claude-code-router 工具
✅ 已创建配置文件目录
✅ 已创建基本配置文件
✅ 已创建启动脚本

## 配置文件位置

配置文件位于：`%USERPROFILE%\.claude-code-router\config.json`

## 下一步配置

### 1. 设置 API 密钥

编辑配置文件，将 `"your-openai-api-key-here"` 替换为您的实际 API 密钥：

```json
{
  "OPENAI_API_KEY": "sk-your-actual-api-key-here"
}
```

### 2. 支持的模型提供商

根据文档，claude-code-router 支持多种模型提供商：

- **OpenAI**: 使用 OpenAI API
- **Anthropic**: 使用 Claude 模型
- **OpenRouter**: 访问多种模型
- **DeepSeek**: 使用 DeepSeek 模型
- **本地模型**: 支持 Ollama、LM Studio 等

### 3. 启动服务

运行启动脚本：
```bash
start_claude_router.bat
```

或者直接使用命令：
```bash
claude-code-router start
```

### 4. 在 Claude Code 中使用

启动后，claude-code-router 会在 `http://localhost:3456` 运行。在 Claude Code 中设置：

- **Base URL**: `http://localhost:3456`
- **API Key**: 任意字符串（因为路由会处理实际的 API 调用）

### 5. 高级配置

#### 自定义路由规则

您可以创建自定义路由脚本来根据请求内容选择不同的模型：

```javascript
// custom-router.js
module.exports = async function router(req, config) {
  const userMessage = req.body.messages.find((m) => m.role === "user")?.content;
  
  if (userMessage && userMessage.includes("代码解释")) {
    return "openai,gpt-4";
  }
  
  return null; // 使用默认路由
};
```

#### 子代理模型指定

在子代理提示的开头添加：
```
<CCR-SUBAGENT-MODEL>openai,gpt-4</CCR-SUBAGENT-MODEL>
请帮我分析这段代码...
```

## 常用命令

### 基本命令
- `npx @musistudio/claude-code-router start` - 启动服务
- `npx @musistudio/claude-code-router stop` - 停止服务
- `npx @musistudio/claude-code-router restart` - 重启服务
- `npx @musistudio/claude-code-router status` - 查看服务状态
- `npx @musistudio/claude-code-router -v` - 查看版本信息
- `npx @musistudio/claude-code-router -h` - 查看帮助

### 高级功能
- `npx @musistudio/claude-code-router ui` - 打开 Web UI 界面
- `npx @musistudio/claude-code-router code "你的代码请求"` - 直接执行代码命令
- `npx @musistudio/claude-code-router statusline` - 集成状态栏

### Claude Code 中的命令
- `/model provider,model` - 动态切换模型
- 例如: `/model openai,gpt-4` 或 `/model anthropic,claude-3.5-sonnet`

### 便捷脚本
- `claude_router_commands.bat` - 交互式控制面板
- `start_claude_router.bat` - 快速启动脚本

## 故障排除

1. **端口冲突**: 默认端口 3456 被占用，可以修改配置文件中的端口设置
2. **API 密钥错误**: 检查配置文件中的 API 密钥是否正确
3. **模型不可用**: 确认您有访问所选模型的权限

## 更多信息

- 项目地址: https://github.com/musistudio/claude-code-router
- 详细文档: 查看项目 README