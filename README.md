# 📈 MarketScout: B2B 竞品与行业动态自动化监控 Agent 编排系统

基于 **Multi-Agent（多智能体协作）** 和 **长上下文大语言模型** 构建的企业级商业情报分析流。MarketScout 旨在替代传统耗时费力的人工行业剪报，为企业管理层提供 0 延迟的市场决策大脑。

## 🎯 核心解决痛点
B2B 企业的市场分析师每天需要阅读海量的行业新闻、竞品 PR 稿件、财报电话会 Transcript（逐字稿）。人工处理存在极大的信息遗漏风险，且难以将碎片化的外部信息与公司内部的战略进行快速对齐和对比分析。

## 🧠 核心逻辑流 (基于 CrewAI 的多 Agent 协作)
本项目设计了包含 3 个特定 Persona（人设）的 Agent，构成标准的信息监控自动化流水线（Sequential Process）：

1. **🕵️ 情报收集 Agent (Gatherer):** 结合外部搜索工具（DuckDuckGo/Tavily），全网抓取目标竞品的最新动态，并将网页内容清洗成支持长链推理的干净长文本。
2. **📝 降噪与摘要 Agent (Analyzer):** 利用大模型的长上下文能力，进行 Map-Reduce 式的降噪，过滤公关废话，精准提取"新功能发布"、"定价调整"等核心硬核信号。
3. **👔 战略对齐 Agent (Strategist):** 将提取的竞品情报与企业本地知识库（RAG/内部战略文本）进行交叉对比推理，输出威胁等级评估，并直接为产研和销售部门生成具体的《应对行动建议日报》。

## 🚀 业务落地与数据表现
在模拟的业务线应用中，该架构实现了：
- **效率提升：** 将以往每周需要耗费 10 小时以上的人工竞品追踪与报告撰写工作，压缩至每日清晨自动化运行。
- **Token 消耗规模：** 在高频全景监控模式下（监控 10+ 竞品），系统每日处理文本量超过 50 万字，日均产生约 150 万 Token 的长链推理请求。

## 🛠️ 快速开始

### 1. 环境安装
```bash
git clone https://github.com/yourusername/MarketScout.git
cd MarketScout
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 .env.example 文件并重命名为 .env，填入你的大模型 API Key：

```bash
cp .env.example .env
```

在 .env 中配置:
```
OPENAI_API_KEY="your-api-key-here"
```

### 3. 启动工作流

```bash
python market_scout.py
```

终端将打印出完整的 Multi-Agent 思考过程及最终生成的 Markdown 格式决策报告。

## 📊 输出示例

运行后将生成类似以下结构的报告：

```markdown
# 竞品动态与应对日报

## 核心动态摘要
- HubSpot 发布 AI 销售助手新功能
- Salesforce 宣布进军东南亚市场

## 战略对齐分析
- AI 功能与我方"AI自动化销售跟进"战略直接竞争
- 东南亚市场布局与我方出海战略重合

## 威胁等级：高

## 应对建议
### 产品部
- 加速 WhatsApp 集成开发
- 优化 AI 跟进算法

### 销售部
- 准备竞品对比材料
- 加强东南亚市场渗透
```

## 🔧 技术栈

- **框架：** CrewAI
- **LLM：** OpenAI GPT-4o
- **搜索：** DuckDuckGo Search
- **配置：** Python-dotenv

## 📝 许可证

MIT License

---

**MarketScout - 让商业情报分析更智能、更高效**