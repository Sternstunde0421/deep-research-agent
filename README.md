# 自动化深度研究智能体

输入研究主题，查看规划、并行搜索、子任务摘要和报告生成过程，最终得到带来源的 Markdown 报告。

## 运行

使用 Python 3.13、Node.js 和 [uv](https://docs.astral.sh/uv/getting-started/installation/)。在 PowerShell 中从仓库根目录执行。

```powershell
Copy-Item .env.example .env
uv sync --project backend --locked --no-install-project --no-dev
Push-Location frontend
npm.cmd ci
npm.cmd run build
Pop-Location
.\backend\.venv\Scripts\python.exe server.py
```

启动前在 `.env` 填写自己的 `LLM_API_KEY`，也可根据模型服务设置 `LLM_BASE_URL` 和 `LLM_MODEL_ID`。搜索默认使用 DuckDuckGo。使用 Tavily 时填写自己的 `TAVILY_API_KEY`，并设置 `SEARCH_API=tavily`。

打开 [深度研究助手](http://127.0.0.1:5174/)。报告和笔记保存在 `notes/`。在使用云模型和联网搜索时，相关主题、检索词和资料会传给所选服务。

## 技术实现

- **角色协作**。Python 协调器把工作分给规划、总结和报告角色。规划输出包含标题、意图和检索词的 TODO。流式路径并行检索和总结，全部任务汇合后生成报告。
- **实时进度**。FastAPI 通过 SSE 发送任务清单、搜索来源、摘要片段和最终报告，Vue 前端按任务编号更新界面。
- **来源与报告**。HelloAgents 的 SearchTool 提供结构化搜索结果，NoteTool 将研究笔记和报告保存为 Markdown。

## 来源与改动

基于 Datawhale《从零开始构建智能体》第十四章的配套实现，源版本为 `c52b39dc875ca67b973dfbb3ffa8b9b675654e77`。[上游第十四章源码](https://github.com/datawhalechina/hello-agents/tree/c52b39dc875ca67b973dfbb3ffa8b9b675654e77/code/chapter14)

本仓库新增同端口本地启动入口和独立配置样例，更新 Python 依赖锁文件，补充 HelloAgents 0.2.9 的启动依赖，修复非流式接口漏执行子任务的问题。

保留上游的 [CC BY-NC-SA 4.0 许可](LICENSE.txt) 和后端包配置中原有的 MIT 声明。上游许可见 [Datawhale 仓库许可文件](https://github.com/datawhalechina/hello-agents/blob/c52b39dc875ca67b973dfbb3ffa8b9b675654e77/LICENSE.txt)。
