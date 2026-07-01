# doc-qa-agent

基于 DeepSeek API 的文档问答 Agent 项目。Day 1 实现命令行多轮对话。

## 环境要求

- Python 3.10+

## 安装

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

## 配置

复制示例环境变量文件并填入你的 API Key：

```bash
copy .env.example .env   # Windows
cp .env.example .env   # macOS / Linux
```

编辑 `.env`：

```
DEEPSEEK_API_KEY=sk-your-real-key
```

> `.env` 已在 `.gitignore` 中，不会被提交到 Git。

## 运行

```bash
python chat.py
```

进入交互模式后输入问题，输入 `exit` 或 `quit` 退出。

## Day 1 文件说明

| 文件 | 说明 |
|------|------|
| `chat.py` | 命令行问答，调用 DeepSeek `deepseek-chat` 模型 |
| `.env.example` | 环境变量示例 |
| `requirements.txt` | Python 依赖 |
| `.gitignore` | Git 忽略规则 |

## API 说明

- 接口：`https://api.deepseek.com/chat/completions`
- 模型：`deepseek-chat`
