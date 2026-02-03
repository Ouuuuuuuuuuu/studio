import streamlit as st
import requests
import json
import random
from datetime import datetime
import time

# =============================================================================
# PAGE CONFIG
# =============================================================================
st.set_page_config(
    page_title="Ouuuuuuuuuuu Studio 🎨",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================================================
# CUSTOM CSS
# =============================================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * { font-family: 'Inter', sans-serif; }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .glass-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        padding: 24px;
        margin: 12px 0;
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        background: rgba(255, 255, 255, 0.15);
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
    }
    
    .hero-title {
        font-size: 4rem;
        font-weight: 700;
        background: linear-gradient(135deg, #fff 0%, #e0e0e0 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    .hero-subtitle {
        font-size: 1.2rem;
        color: rgba(255, 255, 255, 0.8);
        text-align: center;
        margin-bottom: 3rem;
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: white;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: rgba(255, 255, 255, 0.7);
    }
    
    .project-tag {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 500;
        margin: 2px;
    }
    
    .tag-finance { background: #10b981; color: white; }
    .tag-ai { background: #8b5cf6; color: white; }
    .tag-data { background: #f59e0b; color: white; }
    .tag-tool { background: #ec4899; color: white; }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: rgba(0, 0, 0, 0.3) !important;
    }
    
    /* Chat messages */
    .user-msg {
        background: rgba(139, 92, 246, 0.3);
        border-radius: 18px 18px 4px 18px;
        padding: 12px 16px;
        margin: 8px 0;
        color: white;
    }
    
    .ai-msg {
        background: rgba(255, 255, 255, 0.15);
        border-radius: 18px 18px 18px 4px;
        padding: 12px 16px;
        margin: 8px 0;
        color: white;
    }
    
    /* Animated background particles */
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-20px); }
    }
    
    .floating {
        animation: float 6s ease-in-out infinite;
    }
</style>
""", unsafe_allow_html=True)

# =============================================================================
# DATA
# =============================================================================
PROJECTS = [
    {
        "name": "💰 Fee",
        "desc": "智能财务管理助手 - 基金追踪、支出分析、AI 财务建议",
        "tags": ["finance", "ai"],
        "version": "v1.0",
        "url": "https://github.com/Ouuuuuuuuuuu/fee",
        "icon": "💰"
    },
    {
        "name": "🌙 Poli",
        "desc": "生理周期智能分析 - 情绪预测、周期追踪、数据可视化",
        "tags": ["data", "ai"],
        "version": "v1.0", 
        "url": "https://github.com/Ouuuuuuuuuuu/poli",
        "icon": "🌙"
    },
    {
        "name": "🔮 Divination",
        "desc": "AI 占卜大师 - 智能命理分析、八字推算",
        "tags": ["ai", "tool"],
        "version": "v1.0",
        "url": "https://github.com/Ouuuuuuuuuuu/divination",
        "icon": "🔮"
    },
    {
        "name": "👨‍🏫 HKA",
        "desc": "师资效能评估系统 3.0 Pro - AI 驱动的教育数据分析",
        "tags": ["data", "ai"],
        "version": "v3.0 Pro",
        "url": "https://github.com/Ouuuuuuuuuuu/hka",
        "icon": "👨‍🏫"
    },
    {
        "name": "🏦 MASFinance",
        "desc": "联合研报终端 v5.0 - 金融数据分析与 AI 研报生成",
        "tags": ["finance", "ai"],
        "version": "v5.0",
        "url": "https://github.com/Ouuuuuuuuuuu/MASFinance",
        "icon": "🏦"
    },
    {
        "name": "🎭 Roop",
        "desc": "一键换脸工具 v2.0 - AI 人脸替换与增强",
        "tags": ["ai", "tool"],
        "version": "v2.0.0",
        "url": "https://github.com/Ouuuuuuuuuuu/roop",
        "icon": "🎭"
    }
]

# =============================================================================
# SIDEBAR
# =============================================================================
with st.sidebar:
    st.markdown("## 🎛️ 控制面板")
    st.markdown("---")
    
    page = st.radio(
        "导航",
        ["🏠 首页", "💬 AI 助手", "📊 项目统计", "⚙️ 系统状态"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    st.markdown("### 🔑 API 设置")
    
    # API Key input
    api_key = st.text_input(
        "SiliconFlow API Key",
        type="password",
        placeholder="sk-...",
        help="用于 AI 聊天功能"
    )
    
    if api_key:
        st.success("✅ API Key 已设置")
        st.session_state.api_key = api_key
    else:
        st.info("💡 输入 API Key 启用 AI 助手")
    
    st.markdown("---")
    st.markdown("### 📊 统计")
    st.metric("项目总数", len(PROJECTS))
    st.metric("AI 项目", sum(1 for p in PROJECTS if "ai" in p["tags"]))
    st.metric("财务项目", sum(1 for p in PROJECTS if "finance" in p["tags"]))

# =============================================================================
# PAGE: HOME
# =============================================================================
if page == "🏠 首页":
    # Hero Section
    st.markdown('<div class="hero-title floating">Ouuuuuuuuuuu Studio</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-subtitle">个人数字工作室 · AI 驱动 · 数据可视化</div>', unsafe_allow_html=True)
    
    # Quick Stats Row
    cols = st.columns(4)
    stats = [
        ("🚀", "项目数", len(PROJECTS)),
        ("🤖", "AI 功能", sum(1 for p in PROJECTS if "ai" in p["tags"])),
        ("💻", "代码行数", "10K+"),
        ("⭐", "总星标", "...")
    ]
    
    for col, (icon, label, value) in zip(cols, stats):
        with col:
            st.markdown(f"""
                <div class="glass-card" style="text-align: center;">
                    <div style="font-size: 2rem;">{icon}</div>
                    <div class="metric-value">{value}</div>
                    <div class="metric-label">{label}</div>
                </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Projects Grid
    st.markdown("## 🎯 项目展示")
    
    cols = st.columns(3)
    for i, project in enumerate(PROJECTS):
        with cols[i % 3]:
            tags_html = ""
            for tag in project["tags"]:
                tag_class = f"tag-{tag}"
                tags_html += f'<span class="project-tag {tag_class}">{tag.upper()}</span>'
            
            st.markdown(f"""
                <div class="glass-card">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
                        <span style="font-size: 2rem;">{project['icon']}</span>
                        <span style="color: rgba(255,255,255,0.6); font-size: 0.85rem;">{project['version']}</span>
                    </div>
                    <h3 style="color: white; margin: 0 0 8px 0;">{project['name']}</h3>
                    <p style="color: rgba(255,255,255,0.8); font-size: 0.9rem; margin: 0 0 12px 0; line-height: 1.5;">
                        {project['desc']}
                    </p>
                    <div style="margin-bottom: 12px;">{tags_html}</div>
                    <a href="{project['url']}" target="_blank" style="text-decoration: none;">
                        <button style="width: 100%; padding: 10px; border-radius: 10px; border: none; 
                            background: rgba(255,255,255,0.2); color: white; cursor: pointer;
                            transition: all 0.3s; font-weight: 500;">
                            查看项目 →
                        </button>
                    </a>
                </div>
            """, unsafe_allow_html=True)

# =============================================================================
# PAGE: AI CHAT
# =============================================================================
elif page == "💬 AI 助手":
    st.markdown("## 🤖 AI 助手")
    st.markdown("与你的个人 AI 助手对话，获取项目建议或闲聊~")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "你好！我是你的 AI 助手。我可以帮你分析项目、提供代码建议，或者聊聊技术话题。有什么想聊的吗？"}
        ]
    
    # Display chat messages
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f'<div class="user-msg">{msg["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="ai-msg">{msg["content"]}</div>', unsafe_allow_html=True)
    
    # Chat input
    user_input = st.chat_input("输入消息...", key="chat_input")
    
    if user_input:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Get AI response
        if "api_key" in st.session_state and st.session_state.api_key:
            with st.spinner("AI 思考中..."):
                try:
                    response = requests.post(
                        "https://api.siliconflow.cn/v1/chat/completions",
                        headers={
                            "Authorization": f"Bearer {st.session_state.api_key}",
                            "Content-Type": "application/json"
                        },
                        json={
                            "model": "deepseek-ai/DeepSeek-V2.5",
                            "messages": [
                                {"role": "system", "content": "你是一个有帮助的 AI 助手，擅长软件开发和数据分析。用户是 Ouuuuuuuuuuu，他有多个 Streamlit 项目。"},
                                *[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages[-10:]]
                            ],
                            "temperature": 0.7,
                            "max_tokens": 1000
                        },
                        timeout=30
                    )
                    
                    if response.status_code == 200:
                        ai_reply = response.json()["choices"][0]["message"]["content"]
                    else:
                        ai_reply = f"API 错误: {response.status_code}"
                        
                except Exception as e:
                    ai_reply = f"出错了: {str(e)}"
        else:
            ai_reply = "请先设置 SiliconFlow API Key 才能使用 AI 聊天功能~"
        
        # Add AI response
        st.session_state.messages.append({"role": "assistant", "content": ai_reply})
        st.rerun()

# =============================================================================
# PAGE: STATS
# =============================================================================
elif page == "📊 项目统计":
    st.markdown("## 📊 项目统计分析")
    
    # Tag distribution
    tag_counts = {}
    for p in PROJECTS:
        for tag in p["tags"]:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🏷️ 标签分布")
        for tag, count in sorted(tag_counts.items(), key=lambda x: -x[1]):
            percentage = count / len(PROJECTS) * 100
            st.markdown(f"""
                <div class="glass-card" style="display: flex; justify-content: space-between; align-items: center;">
                    <span>{tag.upper()}</span>
                    <div style="display: flex; align-items: center; gap: 12px;">
                        <div style="width: 100px; height: 8px; background: rgba(255,255,255,0.2); border-radius: 4px;">
                            <div style="width: {percentage}%; height: 100%; background: linear-gradient(90deg, #8b5cf6, #ec4899); border-radius: 4px;"></div>
                        </div>
                        <span>{count}</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 📈 项目时间线")
        st.info("项目开发时间线将在这里展示")
        
        timeline_data = [
            ("2024 Q1", "Fee 启动", "💰"),
            ("2024 Q2", "Poli 上线", "🌙"),
            ("2024 Q3", "HKA 3.0 Pro", "👨‍🏫"),
            ("2024 Q4", "MASFinance v5.0", "🏦"),
            ("2025 Q1", "Studio 发布", "🎨")
        ]
        
        for time, event, icon in timeline_data:
            st.markdown(f"""
                <div class="glass-card" style="display: flex; align-items: center; gap: 16px;">
                    <div style="font-size: 1.5rem;">{icon}</div>
                    <div>
                        <div style="color: rgba(255,255,255,0.6); font-size: 0.85rem;">{time}</div>
                        <div style="color: white; font-weight: 500;">{event}</div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

# =============================================================================
# PAGE: SYSTEM STATUS
# =============================================================================
elif page == "⚙️ 系统状态":
    st.markdown("## ⚙️ 系统状态监控")
    
    # Mock system metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
            <div class="glass-card" style="text-align: center;">
                <div style="font-size: 3rem;">🟢</div>
                <div class="metric-value">在线</div>
                <div class="metric-label">系统状态</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        uptime = random.randint(95, 99)
        st.markdown(f"""
            <div class="glass-card" style="text-align: center;">
                <div style="font-size: 3rem;">⚡</div>
                <div class="metric-value">{uptime}%</div>
                <div class="metric-label">API 可用性</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
            <div class="glass-card" style="text-align: center;">
                <div style="font-size: 3rem;">🔄</div>
                <div class="metric-value">{len(PROJECTS)}</div>
                <div class="metric-label">活跃项目</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
            <div class="glass-card" style="text-align: center;">
                <div style="font-size: 3rem;">🤖</div>
                <div class="metric-value">就绪</div>
                <div class="metric-label">AI 状态</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("### 📝 日志")
    
    logs = [
        ("✅", "系统启动", "刚刚"),
        ("🔄", "项目数据同步完成", "2分钟前"),
        ("✅", "API 连接正常", "5分钟前"),
        ("🤖", "AI 模型加载完成", "10分钟前")
    ]
    
    for icon, message, time_str in logs:
        st.markdown(f"""
            <div class="glass-card" style="display: flex; align-items: center; gap: 12px; padding: 12px 16px;">
                <span>{icon}</span>
                <span style="flex: 1; color: white;">{message}</span>
                <span style="color: rgba(255,255,255,0.5); font-size: 0.85rem;">{time_str}</span>
            </div>
        """, unsafe_allow_html=True)

# =============================================================================
# FOOTER
# =============================================================================
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: rgba(255,255,255,0.6); padding: 20px;">
        🎨 Ouuuuuuuuuuu Studio · Built with ❤️ by OpenClaw Agent · 2025
    </div>
""", unsafe_allow_html=True)
