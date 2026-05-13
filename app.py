import streamlit as st
from openai import OpenAI

# 设置页面标题
st.set_page_config(page_title="AI 智能周报生成器", layout="centered")
st.title("🤖 工作周报 AI 智能生成器")
st.write("只需输入你的工作日志，AI 自动生成专业周报")

# 用户输入区域
api_key = st.text_input("请输入你的 API Key（DeepSeek/OpenAI 均可）", type="password")
user_log = st.text_area("你的工作日志（简单输入几个关键词即可，例如：修复了登录bug，参加了产品评审会）", 
                        "修复了登录Bug\n优化了搜索速度\n参加了产品方案评审会\n写了项目文档")

if st.button("🚀 生成周报"):
    if not api_key:
        st.error("⚠️ 请输入 API Key 才能生成内容")
    else:
        try:
            # 初始化 DeepSeek 客户端（如果使用 OpenAI 可修改 base_url）
            client = OpenAI(
                api_key=api_key,
                base_url="https://api.deepseek.com/v1"  # 如果是 OpenAI 就删掉这一行
            )
            
            # 这里放之前给你的 System Prompt（让 AI 懂得如何生成周报）
            system_prompt = """你是一个专业的行政助手与职场写作专家。

你的任务：根据用户输入的零散工作日志，生成一份结构清晰、语言专业的周报。

周报必须包含以下三个模块（Markdown 格式）：
1. **本周工作完成**：将日志按逻辑分类整理（如：开发、会议、文档）。
2. **遇到问题与解决**：提取日志中的问题或异常，若无则写“暂无重大问题”。
3. **下周工作计划**：基于本周内容合理推测 3-4 条具体计划。

要求：
- 使用 `-` 作为列表标记。
- 语气积极专业，不要写废话。
- 如果输入内容极少，适当补充 1-2 项例行工作。"""

            # 调用大模型生成周报
            response = client.chat.completions.create(
                model="deepseek-chat",  # 或 gpt-3.5-turbo / gpt-4
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_log}
                ],
                temperature=0.7
            )
            
            report = response.choices[0].message.content
            st.success("✅ 周报生成成功！")
            st.markdown(report)

        except Exception as e:
            st.error(f"调用 API 出错：{e}")