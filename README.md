# doc-qa-agent

基于 DeepSeek API 的文档问答 Agent 项目。

- **Day 1**：命令行多轮对话
- **Day 2**：DeepSeekClient 类封装 + FastAPI `/chat` 接口
- **Day 3**：System Prompt + 请求日志 + Postman 测试集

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
cp .env.example .env     # macOS / Linux
```

编辑 `.env`：

```
DEEPSEEK_API_KEY=sk-your-real-key
```

> `.env` 已在 `.gitignore` 中，不会被提交到 Git。

## 运行

### 方式 1：命令行（Day 1）

```bash
python chat.py
```

输入问题，输入 `exit` 或 `quit` 退出。Day 3 起默认使用 `prompts.py` 中的系统提示词。

### 方式 2：HTTP 接口（Day 2+）

启动服务：

```bash
uvicorn app:app --reload
```

浏览器打开文档：http://127.0.0.1:8000/docs

**健康检查：**

```bash
GET http://127.0.0.1:8000/health
```

**提问：**

```bash
POST http://127.0.0.1:8000/chat
Content-Type: application/json

{"question": "用一句话介绍什么是RAG"}
```

终端会打印请求日志，例如 `question_len=12`、`answer_len=80`。

## 项目结构

| 文件 | 说明 |
|------|------|
| `prompts.py` | 系统 Prompt（Day 3） |
| `deepseek_client.py` | DeepSeekClient 类，封装 API 调用 |
| `chat.py` | 命令行多轮对话 |
| `app.py` | FastAPI 服务，`POST /chat` |
| `docs/test_cases.md` | 测试用例（15 条） |
| `docs/test_report.md` | 测试报告模板 |
| `docs/postman/` | Postman Collection |
| `.env.example` | 环境变量示例 |
| `requirements.txt` | Python 依赖 |

## API 说明

- DeepSeek 接口：`https://api.deepseek.com/chat/completions`
- 模型：`deepseek-chat`
- 本地服务默认：`http://127.0.0.1:8000`

## Postman 测试

导入 `docs/postman/doc-qa-agent.postman_collection.json`，先启动 `uvicorn`，再逐个 Send 请求。
