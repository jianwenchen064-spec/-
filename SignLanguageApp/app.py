import streamlit as st
import os

# --- 页面配置（让它看起来像个真正的软件） ---
st.set_page_config(
    page_title="SignBridge - 智能手语助手",
    page_icon="🤟",
    layout="centered", # 居中布局，更有呼吸感
)

# --- 侧边栏（放置设置和说明） ---
with st.sidebar:
    st.title("⚙️ 软件设置")
    st.info("欢迎使用 SignBridge v1.0")
    st.divider()
    st.markdown("### 词库状态")
    st.success("✅ 已加载: 你好, 谢谢, 再见")
    st.markdown("---")
    if st.button("清理缓存"):
        st.rerun()

# --- 主界面设计 ---
st.title("🤟 SignBridge 手语翻译官")
st.markdown("##### 将语言转化为触手可及的动作")
st.divider()

# 使用容器包装输入区，增加层次感
with st.container():
    col1, col2 = st.columns([3, 1])
    with col1:
        user_input = st.text_input("", placeholder="请输入你想查询的词语...", label_visibility="collapsed")
    with col2:
        search_btn = st.button("开始翻译", use_container_width=True)

# --- 核心显示区域 ---
if user_input or search_btn:
    # 模拟搜索匹配
    dictionary = {
        "你好": "你好.gif",
        "谢谢": "谢谢.gif",
        "再见": "再见.gif"
    }
    
    # 模糊匹配：如果输入“你好啊”也能匹配到“你好”
    match = None
    for key in dictionary:
        if key in user_input:
            match = key
            break

    if match:
        st.balloons() # 成功匹配时的动画小彩蛋
        st.subheader(f"正在演示：{match}")
        
        # 使用卡片式布局展示 GIF
        with st.container():
            st.image(dictionary[match], use_column_width=True)
            
        st.caption(f"提示：这是一个关于 '{match}' 的标准手语动作演示。")
    else:
        st.warning("🔍 词库中暂未找到该词语，请尝试输入'你好'、'谢谢'或'再见'。")
else:
    # 首页引导图或欢迎语
    st.info("💡 请在上方输入框输入词语，并点击翻译。")
    # 如果你有 waiting.png 也可以放在这里
    # st.image("waiting.png", alpha=0.5)

# --- 页脚 ---
st.divider()
st.markdown("<center style='color:gray;'>Powered by Streamlit | 2026 创新项目</center>", unsafe_allow_html=True)