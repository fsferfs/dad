# 天气查询 Agent

使用 Open-Meteo 免费 API，根据城市名称查询当前天气，并以中文输出。

## 安装

1. 安装依赖（建议使用虚拟环境）

```bash
pip install -r requirements.txt
```

## 使用

三种方式运行：

1) 直接运行示例（在 `weather_agent.py` 内部演示查询“上海”）：

```bash
python weather_agent.py
```

2) 使用命令行，指定城市：

```bash
python main.py --city "上海"
python main.py --city "Beijing"
python main.py --city "Tokyo"
```

3) 对话模式：

```bash
python chat.py               # 进入交互式对话
python chat.py --once "北京现在天气怎么样"  # 单次问句
```

在对话中：
- 设置默认城市：输入 `城市=上海` 或 `set city 上海`
- 直接提问：`北京现在天气怎么样`、`天气`（若已设置默认城市）
- 清除默认城市：`清除城市` / `unset city`
- 帮助：输入 `帮助`
- 退出：输入 `退出` / `quit` / `exit`

4) Web 页面与 API：

启动本地服务（默认 http://127.0.0.1:8000 ）：

```bash
pip install -r requirements.txt
python server.py
```

打开浏览器访问主页：

```
http://127.0.0.1:8000/
```

直接调用 API：

```bash
curl "http://127.0.0.1:8000/api/weather?city=上海"
```

输出示例：

```text
城市: 上海 (China)
坐标: 31.2222, 121.4581  时区: Asia/Shanghai

观测时间: 2025-09-11T12:00
天气: 多云 (代码: 2)
气温: 29.1°C  体感: 31.0°C
相对湿度: 68%  风速: 3.2 m/s
```

## 实现说明

- 地理编码：使用 Open-Meteo Geocoding API 将城市名解析为经纬度
- 天气数据：使用 Open-Meteo Forecast API 的 `current` 字段
- 错误处理：带有限次重试的 HTTP 请求与清晰错误信息

### 记忆功能（默认城市持久化）

- 程序会在 `agent/memory.json` 记录 `default_city`，用于跨会话记住默认城市。
- 命令 `城市=上海` 或 `set city 上海` 会更新该值；`清除城市`/`unset city` 会移除该值。

## 许可证

MIT

