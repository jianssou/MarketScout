import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun

# 加载环境变量 (读取 .env 文件中的 OPENAI_API_KEY)
load_dotenv()

# ==========================================
# 0. 配置与初始化
# ==========================================
# 检查 API Key 是否配置
if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "your-openai-api-key-here":
    raise ValueError("⚠️ 请在 .env 文件中配置有效的 OPENAI_API_KEY")

# 使用 GPT-4o 或其他支持长上下文的模型
llm = ChatOpenAI(model="gpt-4o", temperature=0.3)
search_tool = DuckDuckGoSearchRun()

# 假设这是企业内部的 RAG 知识库提取出的"我方产品规划"
INTERNAL_STRATEGY = """
【内部规划】：我们公司主打SaaS CRM系统，今年的核心战略是"AI自动化销售跟进"和"出海东南亚"。
我们目前的弱点是系统集成度不高，不支持 WhatsApp 消息群发。
"""

# ==========================================
# 1. 定义多智能体 (Agents)
# ==========================================

gatherer_agent = Agent(
    role='高级商业情报分析师',
    goal='全网监控并收集目标竞品（如 Salesforce, HubSpot）在过去 24 小时内的最新动态、新闻发布和功能更新。',
    backstory='你是一个敏锐的市场侦察兵，擅长从海量的互联网信息中寻找竞争对手的蛛丝马迹，绝不漏掉任何关键新闻。',
    verbose=True,
    allow_delegation=False,
    tools=[search_tool],
    llm=llm
)

analyzer_agent = Agent(
    role='资深科技行业编辑',
    goal='对收集到的海量竞品新闻进行深度降噪，剔除公关废话，提炼出具有商业价值的硬核信息（如：价格变动、核心新功能、高管变动）。',
    backstory='你拥有极强的信息提炼能力，能够在一大堆冗长的公关稿和新闻中，敏锐地抓住对商业竞争真正有影响的核心信号。',
    verbose=True,
    allow_delegation=False,
    llm=llm
)

strategist_agent = Agent(
    role='首席战略官 (CSO)',
    goal='将竞品的最新动态与我方的内部战略规划进行交叉比对，评估威胁等级，并给出具体的应对行动建议。',
    backstory='你是一位身经百战的战略家。你不仅了解对手，更深刻理解公司的内部战略。你能将外部情报转化为直接指导内部产研和销售的行动指南。',
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# ==========================================
# 2. 定义工作流任务 (Tasks)
# ==========================================

task1 = Task(
    description='使用搜索工具，查找"HubSpot AI 更新"和"Salesforce 东南亚市场"相关的最新英文或中文新闻报道，收集至少 3 条实质性动态。',
    expected_output='一段包含详细新闻链接、标题和原文摘要的长文本报告。',
    agent=gatherer_agent
)

task2 = Task(
    description='阅读情报收集员提交的报告，提取核心商业信号。不要任何客套话，输出结构化的列表。',
    expected_output='Markdown 格式的要点列表，分为：[新功能]、[市场动作]、[定价变化] 三个维度。',
    agent=analyzer_agent
)

task3 = Task(
    description=f'''
    基于分析师提取的竞品动态，结合以下【我方内部战略规划】，撰写一份《竞品动态与应对日报》。
    【我方内部战略规划】：{INTERNAL_STRATEGY}
    
    必须包含：
    1. 竞品动态核心摘要
    2. 战略对齐分析（对我方核心战略的直接影响）
    3. 威胁等级评估（高/中/低）
    4. 具体的应对建议（给产品部和销售部的建议）
    ''',
    expected_output='一份排版精美、可直接发送给高管团队的 Markdown 格式商业决策参考报告。',
    agent=strategist_agent
)

# ==========================================
# 3. 组建 Crew 并启动工作流
# ==========================================

market_scout_crew = Crew(
    agents=[gatherer_agent, analyzer_agent, strategist_agent],
    tasks=[task1, task2, task3],
    process=Process.sequential, 
    verbose=True
)

if __name__ == "__main__":
    print("🚀 启动 MarketScout 监控任务...\n")
    result = market_scout_crew.kickoff()
    
    print("\n========================================")
    print("📊 最终生成的《竞品动态与应对日报》：")
    print("========================================")
    print(result)