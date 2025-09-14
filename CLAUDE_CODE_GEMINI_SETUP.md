# 在 Claude Code 中直接配置 Gemini API

## 🚫 问题说明
claude-code-router 存在 ImageAgent 错误，无法正常使用。我们已经完全移除了它。

## ✅ 解决方案：直接在 Claude Code 中配置 Gemini

### 步骤 1: 打开 Claude Code 设置

1. **启动 Claude Code**
2. **打开设置**：
   - 点击右上角的设置图标 ⚙️
   - 或使用快捷键 `Ctrl+,` (Windows) / `Cmd+,` (Mac)
   - 或点击菜单 "File" → "Preferences" → "Settings"

### 步骤 2: 找到 API 配置部分

在设置中查找以下选项之一：
- "API Configuration"
- "Model Settings" 
- "AI Provider Settings"
- "Claude Settings"

### 步骤 3: 配置 Gemini API

设置以下参数：

```
Provider: Custom/Other
Base URL: https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent
API Key: AIzaSyBzYtC_pX_UWU-LQzaKXNNNzGg84nn3Cnk
Model: gemini-1.5-flash
```

### 步骤 4: 保存并测试

1. **保存配置**
2. **发送测试消息**：
   ```
   Hello, this is a test message. Please respond in Chinese.
   ```

## 🔧 如果找不到设置选项

### 方法 1: 查找设置文件
Claude Code 的设置可能存储在：
- Windows: `%APPDATA%\Claude Code\settings.json`
- 或: `%USERPROFILE%\.claude-code\config.json`

### 方法 2: 使用环境变量
在启动 Claude Code 前设置环境变量：
```bash
set CLAUDE_API_BASE_URL=https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent
set CLAUDE_API_KEY=AIzaSyBzYtC_pX_UWU-LQzaKXNNNzGg84nn3Cnk
```

### 方法 3: 命令行参数
启动 Claude Code 时使用参数：
```bash
claude-code --api-base-url="https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent" --api-key="AIzaSyBzYtC_pX_UWU-LQzaKXNNNzGg84nn3Cnk"
```

## 🎯 验证配置

如果配置正确，您应该能够：
1. 发送消息给 Claude Code
2. 收到 Gemini 的回复
3. 回复应该是中文或英文

## 🆘 如果仍然有问题

请告诉我：
1. 您使用的 Claude Code 版本
2. 设置界面的具体选项
3. 任何错误信息

## 📝 重要提醒

- ✅ 我们已经验证了您的 Gemini API 密钥是有效的
- ✅ 直接配置比使用 claude-code-router 更稳定
- ✅ 这种方法避免了所有中间层的 bug