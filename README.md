# doc-qa-agent



基于 DeepSeek API 的文档问答 Agent 项目。



- **Day 1**：命令行多轮对话

- **Day 2**：DeepSeekClient 类封装 + FastAPI `/chat` 接口

- **Day 3**：System Prompt + 请求日志 + Postman 测试集

- **Day 4**：简单 RAG（txt 文档检索 + `/chat/rag`）

- **Day 5**：pytest 自动化测试（`tests/`）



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



### 方式 2：HTTP 接口（Day 2+）



```bash

uvicorn app:app --reload

```



浏览器打开：http://127.0.0.1:8000/docs



### 方式 3：RAG 文档问答（Day 4）



默认读取 `data/sample.txt`，调用：



```bash

POST http://127.0.0.1:8000/chat/rag

Content-Type: application/json



{"question": "DocQA企业版多少钱？"}

```



响应示例：



```json

{

  "answer": "企业版 9999 元/年...",

  "sources": ["...检索到的文档片段..."]

}

```



## 项目结构



| 文件 | 说明 |

|------|------|

| `data/sample.txt` | RAG 示例文档 |

| `rag.py` | 文档加载、切块、关键词检索 |

| `prompts.py` | 普通 Prompt + RAG Prompt 模板 |

| `deepseek_client.py` | DeepSeekClient 类 |

| `app.py` | FastAPI：`/chat`、`/chat/rag` |

| `chat.py` | 命令行多轮对话 |

| `docs/test_cases.md` | 测试用例（20 条） |

| `docs/test_report.md` | 测试报告 |

| `docs/postman/` | Postman Collection |

| `tests/` | pytest 自动化测试（Day 5） |



## RAG 流程（Day 4）



```text

用户提问 → 从 sample.txt 检索相关段落 → 拼入 Prompt → DeepSeek 生成回答

```



## Postman 测试



导入 `docs/postman/doc-qa-agent.postman_collection.json`，包含 `/chat/rag` 请求。



## 自动化测试（Day 5 · pytest）

```bash
pytest -v
```

- 使用 mock，**不消耗 DeepSeek API 额度**
- `tests/test_api.py`：接口与健康检查
- `tests/test_rag.py`：RAG 检索单元测试



## API 说明



- DeepSeek：`https://api.deepseek.com/chat/completions`

- 模型：`deepseek-chat`

- 本地：`http://127.0.0.1:8000`


