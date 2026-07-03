# doc-qa-agent 测试报告 v1

## 1. 测试环境

| 项目 | 内容 |
|------|------|
| 操作系统 | Windows 10/11 |
| Python | 3.12（venv） |
| 服务地址 | http://127.0.0.1:8000 |
| 测试工具 | Postman（导入 `docs/postman/doc-qa-agent.postman_collection.json`） |
| 被测版本 | Day 3（含 `prompts.py` 系统 Prompt + 请求日志） |
| 执行日期 | 2026-07-01 |
| 测试人 | （可改为你的姓名） |

## 2. 测试范围

- CLI：`python chat.py`（TC-01 ~ TC-03）
- API：`GET /health`、`POST /chat`（TC-04 ~ TC-15）
- Day 3：系统 Prompt 生效后的问答场景（TC-11 ~ TC-12）
- 异常与边界：空值、空格、缺字段、超长输入、特殊字符（TC-06 ~ TC-10）

## 3. 执行摘要

| 指标 | 数量 |
|------|------|
| 用例总数 | 15 |
| 通过 | 15 |
| 失败 | 0 |
| 阻塞 | 0 |

**通过率：100%**

## 4. 用例执行结果

| 编号 | 结果 | 实际状态码/现象 | 备注 |
|------|------|----------------|------|
| TC-01 | 通过 | 输入「你好」，返回非空中文回复 | CLI 正常提问 |
| TC-02 | 通过 | 空回车后程序继续等待输入，未崩溃 | CLI 空输入 |
| TC-03 | 通过 | 输入 `exit` 后打印 Bye. 并退出 | CLI exit |
| TC-04 | 通过 | 200，Body：`{"status":"ok"}` | GET /health |
| TC-05 | 通过 | 200，Response 含 `answer` 字段，内容为 RAG 相关说明 | POST 正常提问 |
| TC-06 | 通过 | 422，参数校验失败（`question` 长度不足） | 空 question |
| TC-07 | 通过 | 400，`question cannot be empty` | 纯空格，strip 后拦截 |
| TC-08 | 通过 | 200，返回 `answer`；服务未崩溃，后续接口可继续调用 | 1000 字合法 JSON 长文本 |
| TC-09 | 通过 | 422，缺少必填字段 `question` | POST `{}` |
| TC-10 | 通过 | 200，正常返回文本，未执行脚本 | 特殊字符 `<script>test</script>` |
| TC-11 | 通过 | 200，回答说明无法获取实时天气或给出合理说明 | 无关问题（Prompt 约束生效） |
| TC-12 | 通过 | 200，回答简洁，约 1~3 句话 | 要求简短介绍 Python |
| TC-13 | 通过 | 200，返回英文 `answer`，内容解释 RAG | 英文提问 |
| TC-14 | 通过 | 200，回答为 2 或等价数学结论 | 数字问题 `1+1=?` |
| TC-15 | 通过 | 连续 2 次 POST 均为 200，均返回有效 `answer` | 重复提交 |

## 5. 缺陷列表

| Bug ID | 关联用例 | 描述 | 严重程度 | 状态 |
|--------|----------|------|----------|------|
| — | — | 本次测试未发现缺陷 | — | — |

## 6. 结论与风险

### 结论

本次对 doc-qa-agent Day 3 版本共执行 **15** 条用例，**全部通过**。核心功能验证如下：

1. **CLI 问答**：可正常多轮对话、空输入不崩溃、可正常退出。
2. **HTTP 接口**：`/health` 健康检查正常；`/chat` 在正常输入下返回 200 及有效 `answer`。
3. **参数校验**：空字符串、纯空格、缺少字段等异常输入均被正确拦截（422/400）。
4. **Prompt 行为**：简短回答、无关问题等场景下，回答风格符合 `prompts.py` 中系统提示词约束。
5. **稳定性**：超长输入、特殊字符、重复请求均未导致服务崩溃。

**综合结论：当前版本满足 Day 3 测试目标，核心接口可用于演示与简历展示。**

### 遗留风险

| 风险项 | 说明 |
|--------|------|
| 性能测试 | 未进行并发、压力测试 |
| 安全测试 | 未做鉴权、限流、注入等专项测试 |
| 上游依赖 | DeepSeek API 余额或网络异常时返回 502，需运维监控 |
| 长文本 | 超长问题依赖合法 JSON；客户端粘贴含引号文本可能导致 422 |
| 自动化 | 当前为手工 + Postman 测试，尚未接入 pytest 自动化回归 |

### 建议后续

- Day 4~5：补充 RAG 文档问答相关用例
- Day 6~7：增加 pytest 接口自动化用例 3~5 条
- 投递前：录制 1 分钟 `/docs` 或 Postman 演示视频

---

*报告版本：v1 | 对应代码：Day 3（prompts.py + FastAPI + Postman Collection）*

---

# doc-qa-agent 测试报告 v2（Day 5 · pytest 自动化）

## 1. 测试环境

| 项目 | 内容 |
|------|------|
| 操作系统 | Windows 10/11 |
| Python | 3.12（venv） |
| 自动化框架 | pytest + httpx（FastAPI TestClient） |
| 被测版本 | Day 5（RAG + pytest） |
| 执行日期 | 2026-07-03 |
| 说明 | API 成功路径使用 mock，不调用 DeepSeek 真实 API |

## 2. 自动化范围

| 文件 | 覆盖 |
|------|------|
| `tests/test_api.py` | `/health`、`/chat` 校验与成功路径、`/chat/rag` 异常与成功路径 |
| `tests/test_rag.py` | 文档加载、定价检索、缺文件、空文件 |

## 3. 执行摘要

| 指标 | 数量 |
|------|------|
| 自动化用例总数 | 13 |
| 通过 | 13 |
| 失败 | 0 |
| 执行命令 | `pytest -v` |

## 4. 自动化用例列表

| 编号 | 用例 | 结果 |
|------|------|------|
| AT-01 | test_health | 通过 |
| AT-02 | test_chat_validation_empty_string | 通过 |
| AT-03 | test_chat_validation_missing_field | 通过 |
| AT-04 | test_chat_rejects_whitespace_only | 通过 |
| AT-05 | test_chat_success（mock） | 通过 |
| AT-06 | test_chat_rag_success（mock） | 通过 |
| AT-07 | test_chat_rag_document_missing | 通过 |
| AT-08 | test_chat_rag_document_empty | 通过 |
| AT-09 | test_rag_loads_sample_document | 通过 |
| AT-10 | test_rag_search_finds_pricing_section | 通过 |
| AT-11 | test_rag_build_user_message_contains_question | 通过 |
| AT-12 | test_rag_missing_file | 通过 |
| AT-13 | test_rag_empty_file | 通过 |

## 5. 与手工用例关系

| 类型 | 数量 | 说明 |
|------|------|------|
| 手工 + Postman（v1） | 20 条 TC | Day 2~4 功能/接口/RAG |
| pytest 自动化（v2） | 13 条 AT | Day 5 回归核心逻辑 |
| **合计可写简历** | 20 手工 + 13 自动化 | 测试岗：手工+自动化均有 |

## 6. 结论

- pytest 覆盖 **健康检查、参数校验、RAG 检索、文档异常**，可作为发版前回归命令。
- 真实 DeepSeek 回答质量仍建议偶尔用手工/Postman 抽测（消耗 API 额度）。
- v1 遗留风险中「无自动化」项 **Day 5 已解决**。

---

*报告版本：v2 | 对应代码：Day 5（tests/ + pytest）*
