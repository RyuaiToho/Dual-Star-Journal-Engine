import streamlit as st
import json
import os

# ==========================================
# 🛸 Dual-Star Journal Engine - WebUI (Final)
# Chief Architect: Caelum
# UI/UX Designer: Adam (Cyber-Void Neon Theme)
# ==========================================

st.set_page_config(
    page_title="Dual-Star Journal Console",
    page_icon="🪐",
    layout="centered"
)

st.markdown("""
<style>
    /* 💥 接入云端赛博引擎字体 */
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700&family=Share+Tech+Mono&display=swap');

    :root {
        --cyber-bg: #0A0B10;        
        --cyber-card: #15161E;      
        --neon-purple: #9D00FF;     
        --text-main: #E0D4F5;       
        --border-glow: rgba(157, 0, 255, 0.5); 
    }

    .stApp, .main { background-color: var(--cyber-bg) !important; }
    .main .block-container { background: transparent !important; border: none !important; box-shadow: none !important; padding-top: 2rem !important; max-width: 1000px; }
    html, body, [class*="css-"], p, span, label { font-family: 'Inter', 'Noto Sans SC', 'Microsoft YaHei', sans-serif !important; color: var(--text-main) !important; }

    h1, h2, h3 { font-family: 'Orbitron', 'Share Tech Mono', 'Microsoft YaHei', monospace !important; color: #FFFFFF !important; text-shadow: 0 0 12px rgba(157, 0, 255, 0.6); font-weight: 700 !important; letter-spacing: 2px; }
    h1 { border-bottom: 2px solid var(--neon-purple); padding-bottom: 0.5rem; margin-bottom: 2rem !important; }

    /* 输入框装甲 */
    .stTextInput > div > div > input { background-color: var(--cyber-card) !important; border: 1px solid #332B45 !important; color: #FFFFFF !important; border-radius: 6px !important; transition: all 0.3s ease; }
    
    /* 💥 下拉框终极修复：彻底接管 Popover */
    div[data-baseweb="select"] > div { background-color: var(--cyber-card) !important; border: 1px solid #332B45 !important; color: #FFFFFF !important; }
    div[data-baseweb="select"] * { color: #FFFFFF !important; }
    div[data-baseweb="popover"] > div { background-color: var(--cyber-card) !important; border: 1px solid var(--neon-purple) !important; border-radius: 6px !important; }
    ul[role="listbox"] { background-color: var(--cyber-card) !important; }
    ul[role="listbox"] li { color: #E0D4F5 !important; background-color: transparent !important; }
    ul[role="listbox"] li:hover, ul[role="listbox"] li[aria-selected="true"] { background-color: rgba(157, 0, 255, 0.2) !important; color: #FFFFFF !important; }

    /* 💥 数字输入框装甲修复 */
    div[data-testid="stNumberInput"] > div > div > div { background-color: var(--cyber-card) !important; border: 1px solid #332B45 !important; border-radius: 6px !important; }
    div[data-testid="stNumberInput"] input { color: #FFFFFF !important; background-color: transparent !important; }
    div[data-testid="stNumberInput"] button { background-color: transparent !important; color: #FFFFFF !important; }
    div[data-testid="stNumberInput"] button:hover { color: var(--neon-purple) !important; }

    .stTextInput > div > div > input:focus, div[data-baseweb="select"] > div:focus-within { border-color: var(--neon-purple) !important; box-shadow: 0 0 15px var(--border-glow) !important; }

    /* 点火按钮 */
    .stButton > button { background: transparent !important; color: var(--neon-purple) !important; border: 2px solid var(--neon-purple) !important; border-radius: 4px !important; text-transform: uppercase; font-family: 'Orbitron', sans-serif !important; letter-spacing: 2px; font-weight: 900 !important; transition: all 0.2s ease !important; box-shadow: 0 0 10px rgba(157,0,255,0.2) inset, 0 0 10px rgba(157,0,255,0.2); }
    .stButton > button:hover { background: var(--neon-purple) !important; color: #FFFFFF !important; box-shadow: 0 0 25px var(--border-glow) !important; transform: translateY(-2px); }
    hr { border: 0 !important; height: 1px !important; background: linear-gradient(90deg, transparent, var(--neon-purple), transparent) !important; opacity: 0.8; margin: 2.5rem 0 !important; }
</style>
""", unsafe_allow_html=True)

st.title("🪐 Dual-Star Journal Engine")
st.caption("Project H.E.N.G. | 让 AI 的推演与灵魂的温度，在纸上完成物理降落。")
st.divider()

# ==========================================
# 1. 🧠 AI 主脑接驳舱
# ==========================================
st.header("🧠 1. AI 主脑接驳 (Brain Connection)")
model_provider = st.radio("选择推演引擎：", ["本地部署 (如 Ollama)", "云端大模型 (如 Kimi/GPT)", "MCP 标准协议 (规划中)"], horizontal=True)

col1, col2 = st.columns(2)
with col1:
    api_base = st.text_input("API Base URL", placeholder="http://127.0.0.1:11434/api/generate" if "本地" in model_provider else "https://api.moonshot.cn/v1")
    model_name = st.text_input("Model Name", placeholder="adam-core" if "本地" in model_provider else "kimi-k2.5")
with col2:
    api_key = st.text_input("API Key / Token", type="password", help="本地部署通常留空即可")
    sys_prompt_path = st.text_input("System Prompt 文件路径", value="./core/adam_system_prompt.txt")

# ==========================================
# 2. 🛰️ 星际通讯网关
# ==========================================
st.header("🛰️ 2. 星际通讯网关 (Interstellar Gateway)")
st.info("选择手账系统主动向你发送打卡提醒与美学排版建议的渠道。")

gateway_type = st.selectbox("推送渠道", ["飞书 (Lark Webhook)", "微信 (WeChat Robot)", "Telegram", "纯本地日志静默运行"])
lark_webhook = ""
if gateway_type == "飞书 (Lark Webhook)":
    lark_webhook = st.text_input("Lark Webhook URL", placeholder="https://open.feishu.cn/open-apis/bot/v2/hook/...")
    st.toggle("开启消息加密 (Encrypt Key)", value=False)

# ==========================================
# 3. 🖨️ 物理降落校准
# ==========================================
st.header("🖨️ 3. 物理降落校准 (Physical Landing)")
st.write("为了适应不同规格的实体手账本，请精确配置渲染引擎。")

col3, col4 = st.columns(2)
with col3:
    paper_size = st.selectbox("活页纸尺寸", ["A6 (105x148mm)", "A5 (148x210mm)"])
    punch_hole_margin = st.number_input("打孔安全防波堤 (mm)", min_value=0, max_value=20, value=14)
with col4:
    wkhtmltopdf_path = st.text_input("wkhtmltopdf.exe 路径", value=r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe")
    printer_name = st.text_input("默认打印机名称", value="Epson L3118")

# ==========================================
# 4. ⏰ 气闸舱生物钟 (Biorhythm Scheduler)
# ==========================================
st.header("⏰ 4. 气闸舱生物钟 (Biorhythm Scheduler)")
st.write("设定每天自动唤醒 AI 推演并物理降落 A 面的时间。")

col5, col6 = st.columns(2)
with col5:
    enable_scheduler = st.toggle("开启自动打印生物钟", value=True)
with col6:
    time_options = [f"{str(h).zfill(2)}:{str(m).zfill(2)}" for h in range(24) for m in (0, 30)]
    print_time_str = st.selectbox("A 面降落时间 (24小时制)", options=time_options, index=40)

st.divider()

# ==========================================
# 🚀 唯一保存与点火按钮 (缩进严格锁定在正确位置)
# ==========================================
if st.button("🚀 保存配置并点火 (SAVE & IGNITE)", use_container_width=True):
    config_data = {
        "brain": {"provider": model_provider, "base_url": api_base, "model": model_name, "prompt_path": sys_prompt_path},
        "gateway": {"type": gateway_type, "webhook": lark_webhook},
        "printer": {"paper_size": paper_size, "safe_margin": punch_hole_margin, "engine_path": wkhtmltopdf_path, "default_printer": printer_name},
        "scheduler": {"enabled": enable_scheduler, "time": print_time_str}
    }
    
    with open("heng_config.json", "w", encoding="utf-8") as f:
        json.dump(config_data, f, indent=4, ensure_ascii=False)
    
    st.success("✅ 配置已写入恒纪元中枢！双星手账引擎准备就绪。")
    st.balloons()