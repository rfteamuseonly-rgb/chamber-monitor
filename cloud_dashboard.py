import streamlit as st
import pandas as pd
from streamlit_autorefresh import st_autorefresh

# 設定網頁標題與寬度 (初始隱藏側邊欄)
st.set_page_config(page_title="Chamber 環境雲端看板", layout="wide", initial_sidebar_state="collapsed")

# ==========================================
# 0. 網頁平滑自動重整機制
# ==========================================
st_autorefresh(interval=300000, limit=None, key="data_refresh")

st.markdown("<h2 style='margin-bottom:10px;'>🏭 Chamber 溫濕度雲端即時監控</h2>", unsafe_allow_html=True)

# ==========================================
# 1. 樓層定義與【網址列狀態強制同步】機制
# ==========================================
Chambers = {
    "5F": ["502", "503", "504", "505", "509", "510", "511"],
    "6F": ["602", "603", "604", "605", "607", "608"],
    "7F": ["703", "706", "707", "708"],
    "8F": ["803", "804", "808", "809", "810"]
}
all_floors = list(Chambers.keys())

STYLE_OPTIONS = [
    "經典簡約卡片", "深色工業戰情室", "清爽淺色卡片",
    "科技儀表板 (深色)", "新擬態風格 (柔和)", "極簡進度條 (直觀)",
    "賽博龐克 (霓虹科幻)", "玻璃擬物 (液體波紋)", "極簡光環 (脈動警報)"
]

# --- 讀取網址列先前的記憶 (抵抗瀏覽器休眠與 F5 刷新) ---
if "style" in st.query_params:
    init_style = st.query_params["style"]
    if init_style not in STYLE_OPTIONS:
        init_style = "經典簡約卡片"
else:
    init_style = "經典簡約卡片"

if "floors" in st.query_params:
    init_floors = st.query_params.get_all("floors")
    init_floors = [f for f in init_floors if f in all_floors]
    if not init_floors:
        init_floors = all_floors
else:
    init_floors = all_floors

# --- 定義 Callback：當選項改變時，立刻寫入網址列 ---
def sync_to_url():
    st.query_params["style"] = st.session_state.ui_style
    st.query_params["floors"] = st.session_state.floor_filter

with st.expander("⚙️ 點擊展開 / 隱藏介面設定 (風格切換)", expanded=False):
    style_choice = st.radio(
        "請選擇您喜歡的顯示風格：",
        STYLE_OPTIONS,
        index=STYLE_OPTIONS.index(init_style),
        key="ui_style", 
        on_change=sync_to_url,
        horizontal=True
    )
    
    selected_floors = st.multiselect(
        "🏢 請選擇要監控的樓層 (支援單選與多選)：",
        options=all_floors,
        default=init_floors,
        key="floor_filter",
        on_change=sync_to_url
    )

if "style" not in st.query_params or "floors" not in st.query_params:
    sync_to_url()

st.markdown("<hr style='margin-top: 5px; margin-bottom: 15px;'>", unsafe_allow_html=True)

# ==========================================
# 2. 完整展開的 CSS 樣式定義
# ==========================================
st.markdown("""
<style>
    #MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;} 
    .block-container { padding-top: 1.5rem !important; padding-bottom: 1rem !important; }
    h3 { margin-top: 5px !important; margin-bottom: 10px !important; }
</style>
""", unsafe_allow_html=True)

css_classic = """
<style>
    .sensor-card { border-radius: 8px; padding: 12px; margin-bottom: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); border: 1px solid #e0e0e0; background-color: white; color: #333; }
    .status-green { border-left: 6px solid #28a745; background-color: #f5faf6; }
    .status-yellow { border-left: 6px solid #ffc107; background-color: #ffffeb; }
    .status-red { border-left: 6px solid #dc3545; background-color: #f8d7da; }
    .status-offline { border-left: 6px solid #6c757d; background-color: #f2f2f2; }
    .card-header { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #eee; padding-bottom: 6px; margin-bottom: 8px;}
    .room-name { font-size: 1.25em; font-weight: bold; }
    .data-val { font-weight: bold; margin-left: 5px; font-size: 1.15em;}
    .data-row { margin: 3px 0; }
    .timestamp { font-size: 0.75em; color: #888; text-align: right; margin-top: 6px; }
</style>
"""

# 新增 1：深色工業戰情室風
css_dark_warroom = """
<style>
    .stApp { background-color: #0b1120; color: #f1f5f9; }
    h1, h2, h3, h4, h5, h6 { color: #f8fafc !important; }
    hr { border-color: #1e293b !important; }

    /* 修正 Expander 與表單元件在深色模式下的文字與背景對比 */
    [data-testid="stExpander"] {
        background-color: #0f172a !important;
        border: 1px solid #1e293b !important;
        border-radius: 10px !important;
    }
    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary span,
    [data-testid="stExpander"] label,
    [data-testid="stExpander"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stWidgetLabel"] label,
    [data-testid="stWidgetLabel"] p {
        color: #e2e8f0 !important;
    }
    [data-testid="stRadio"] div[role="radiogroup"] label div[data-testid="stMarkdownContainer"] p {
        color: #cbd5e1 !important;
    }
    [data-baseweb="select"] > div {
        background-color: #162032 !important;
        color: #f8fafc !important;
        border-color: #334155 !important;
    }
    [data-baseweb="select"] input {
        color: #f8fafc !important;
    }

    .war-card {
        background: linear-gradient(180deg, #162032 0%, #0f172a 100%);
        border: 1px solid #1e293b;
        border-top: 3px solid #10b981;
        border-radius: 10px;
        padding: 14px;
        margin-bottom: 14px;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.45);
    }
    .war-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10px;
    }
    .war-room { font-size: 1.3em; font-weight: 800; color: #ffffff; letter-spacing: 0.5px; }
    .war-dot { width: 9px; height: 9px; border-radius: 50%; display: inline-block; }
    .war-metrics {
        display: flex;
        justify-content: space-between;
        gap: 10px;
        margin-bottom: 10px;
    }
    .war-metric-box {
        flex: 1;
        background: rgba(15, 23, 42, 0.7);
        border: 1px solid #1e293b;
        border-radius: 6px;
        padding: 8px 10px;
    }
    .war-label { font-size: 0.75em; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.5px; }
    .war-val { font-size: 1.35em; font-weight: 700; color: #f8fafc; margin-top: 2px; font-family: 'Consolas', 'Roboto Mono', monospace; }
    .war-bar-bg { background: #1e293b; height: 4px; border-radius: 2px; width: 100%; margin-top: 6px; overflow: hidden; }
    .war-bar-fill { height: 100%; border-radius: 2px; }
    .war-footer {
        display: flex;
        justify-content: space-between;
        font-size: 0.75em;
        color: #64748b;
        border-top: 1px solid #1e293b;
        padding-top: 6px;
    }

    /* 狀態配色 */
    .war-green { border-top-color: #10b981; }
    .war-green .war-dot { background-color: #10b981; box-shadow: 0 0 8px #10b981; }
    .war-green .war-bar-fill { background: linear-gradient(90deg, #059669, #34d399); }

    .war-yellow { border-top-color: #f59e0b; background: linear-gradient(180deg, #231e14 0%, #0f172a 100%); }
    .war-yellow .war-dot { background-color: #f59e0b; box-shadow: 0 0 8px #f59e0b; }
    .war-yellow .war-val { color: #fbbf24; }
    .war-yellow .war-bar-fill { background: linear-gradient(90deg, #d97706, #fbbf24); }

    .war-red { border-top-color: #ef4444; background: linear-gradient(180deg, #261418 0%, #0f172a 100%); box-shadow: 0 0 15px rgba(239, 68, 68, 0.25); }
    .war-red .war-dot { background-color: #ef4444; box-shadow: 0 0 10px #ef4444; }
    .war-red .war-val { color: #f87171; }
    .war-red .war-bar-fill { background: linear-gradient(90deg, #dc2626, #f87171); }

    .war-offline { border-top-color: #475569; opacity: 0.75; }
    .war-offline .war-dot { background-color: #475569; }
    .war-offline .war-bar-fill { background: #475569; }
</style>
"""

# 新增 2：清爽淺色卡片風
css_clean_light = """
<style>
    .stApp { background-color: #f4f7f9; color: #1e293b; }
    h1, h2, h3 { color: #0f172a !important; }
    .clean-card {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 14px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        transition: all 0.2s ease;
    }
    .clean-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 12px;
    }
    .clean-room { font-size: 1.3em; font-weight: 800; color: #0f172a; }
    .clean-badge {
        font-size: 0.72em;
        font-weight: 700;
        padding: 3px 9px;
        border-radius: 999px;
        letter-spacing: 0.3px;
    }
    .clean-metrics {
        display: flex;
        justify-content: space-between;
        gap: 12px;
        margin-bottom: 10px;
    }
    .clean-metric-item { flex: 1; }
    .clean-label { font-size: 0.78em; color: #64748b; font-weight: 600; margin-bottom: 2px; }
    .clean-val { font-size: 1.45em; font-weight: 800; color: #0f172a; }
    .clean-footer {
        display: flex;
        justify-content: space-between;
        font-size: 0.75em;
        color: #94a3b8;
        border-top: 1px solid #f1f5f9;
        padding-top: 7px;
    }

    /* 狀態配色 */
    .clean-green .clean-badge { background-color: #dcfce7; color: #15803d; }

    .clean-yellow { border-color: #fde68a; background-color: #fffdf5; }
    .clean-yellow .clean-badge { background-color: #fef3c7; color: #b45309; }
    .clean-yellow .clean-val { color: #b45309; }

    .clean-red { border-color: #fecaca; background-color: #fff8f8; }
    .clean-red .clean-badge { background-color: #fee2e2; color: #b91c1c; }
    .clean-red .clean-val { color: #b91c1c; }

    .clean-offline { background-color: #f8fafc; opacity: 0.8; }
    .clean-offline .clean-badge { background-color: #e2e8f0; color: #475569; }
    .clean-offline .clean-val { color: #64748b; }
</style>
"""

css_modern = """
<style>
    .stApp { background-color: #121420; color: white; }
    h1, h2, h3, h4, h5, h6, span { color: #e2e8f0 !important; }
    .tech-card { background: linear-gradient(145deg, #2A2D43, #1e2030); border-radius: 10px; padding: 12px; margin-bottom: 12px; box-shadow: 0 6px 12px rgba(0,0,0,0.3); border: 1px solid #3b3f5c; }
    .tech-header { display: flex; justify-content: space-between; border-bottom: 1px solid #4b5070; padding-bottom: 6px; margin-bottom: 10px; }
    .tech-room { font-size: 1.25em; font-weight: bold; }
    .gauges-container { display: flex; justify-content: space-around; margin-bottom: 5px;}
    .gauge-wrapper { display: flex; flex-direction: column; align-items: center; }
    .gauge-ring { width: 70px; height: 70px; border-radius: 50%; display: flex; justify-content: center; align-items: center; background: #1e2030; border: 4px solid #4b5070; }
    .gauge-val { font-size: 1.1em; font-weight: bold; }
    .gauge-title { margin-top: 6px; font-size: 0.8em; color: #8fa1cd; }
    .status-green .gauge-ring { border-color: #00d2ff; box-shadow: 0 0 10px rgba(0,210,255,0.3); }
    .status-yellow .gauge-ring { border-color: #f6ad55; box-shadow: 0 0 10px rgba(246,173,85,0.4); }
    .status-red .gauge-ring { border-color: #fc8181; box-shadow: 0 0 10px rgba(252,129,129,0.5); }
    .tech-timestamp { font-size: 0.75em; color: #6b7280; text-align: center; margin-top: 8px; }
</style>
"""

css_neumorphism = """
<style>
    .stApp { background-color: #e0e5ec; color: #4a4a4a; }
    h1, h2, h3 { color: #4a4a4a !important; text-shadow: 1px 1px 2px rgba(163,177,198,0.5); }
    .neu-card { background-color: #e0e5ec; border-radius: 15px; padding: 15px; margin-bottom: 15px; box-shadow: 6px 6px 12px rgb(163,177,198,0.5), -6px -6px 12px rgba(255,255,255, 0.5); }
    .neu-header { display: flex; justify-content: space-between; margin-bottom: 10px; }
    .neu-room { font-size: 1.3em; font-weight: bold; color: #5a6a85; }
    .neu-data { background-color: #e0e5ec; border-radius: 8px; padding: 8px; margin-bottom: 8px; text-align: center; box-shadow: inset 4px 4px 8px rgb(163,177,198,0.5), inset -4px -4px 8px rgba(255,255,255, 0.5); font-size: 0.9em;}
    .neu-val { font-size: 1.3em; font-weight: 900; }
    .neu-green .neu-val { color: #2ecc71; }
    .neu-yellow .neu-val { color: #f39c12; }
    .neu-red .neu-val { color: #e74c3c; }
    .neu-timestamp { font-size: 0.75em; color: #8fa1cd; text-align: right; margin-top: 8px; }
</style>
"""

css_minimal = """
<style>
    .min-card { background: #fff; border-radius: 10px; padding: 15px; margin-bottom: 12px; border: 1px solid #f0f0f0; box-shadow: 0 2px 5px rgba(0,0,0,0.05); }
    .min-header { font-size: 1.1em; font-weight: bold; color: #222; margin-bottom: 12px; display: flex; justify-content: space-between; align-items: center;}
    .bar-bg { background: #f0f0f0; border-radius: 8px; height: 8px; width: 100%; margin: 4px 0 12px 0; overflow: hidden; }
    .bar-fill { height: 100%; border-radius: 8px; transition: width 0.5s ease-in-out; }
    
    .min-status-green { border-left: 6px solid #28a745; }
    .min-status-green .bar-fill { background: linear-gradient(90deg, #84fab0 0%, #8fd3f4 100%); }
    
    .min-status-yellow { border-left: 6px solid #ffc107; background-color: #fffffc; }
    .min-status-yellow .bar-fill { background: linear-gradient(90deg, #f6d365 0%, #fda085 100%); }
    
    .min-status-red { border-left: 6px solid #dc3545; background-color: #fffafa; }
    .min-status-red .bar-fill { background: linear-gradient(90deg, #ff9a9e 0%, #fecfef 100%); }
    
    .min-label { display: flex; justify-content: space-between; font-size: 0.85em; color: #666; font-weight: bold; margin-bottom: 4px; }
    .min-timestamp { font-size: 0.75em; color: #aaa; text-align: right; margin-top: 8px; }
</style>
"""

css_cyberpunk = """
<style>
    .stApp { background-color: #010103; color: #0ff; font-family: 'Courier New', Courier, monospace; }
    h1, h2, h3 { color: #0ff !important; text-shadow: 0 0 5px #0ff; }
    .cyber-card { background: #010103; border: 2px solid #0ff; border-radius: 8px; padding: 15px; margin-bottom: 15px; position: relative; }
    .cyber-header { font-size: 1.4em; font-weight: bold; display: flex; justify-content: space-between; margin-bottom: 10px; padding-bottom: 5px; border-bottom: 1px dashed; }
    
    .cyber-data-container { display: flex; justify-content: space-around; align-items: center; margin: 15px 0; }
    .cyber-data { font-size: 1.1em; text-align: center; } 
    .cyber-val { font-size: 2.2em; font-weight: bold; display: block; margin-top: 5px; }
    
    .cyber-warn-badge { display: none; color: #fff; padding: 2px 6px; font-size: 0.6em; border-radius: 3px; animation: blink 0.5s infinite;}
    
    .cyber-green { border-color: #0ff; box-shadow: 0 0 10px rgba(0,255,255,0.3); }
    .cyber-green .cyber-header { color: #0ff; border-bottom-color: #0ff; text-shadow: 0 0 5px #0ff; }
    .cyber-green .cyber-data { color: #0ff; text-shadow: 0 0 5px #0ff; }
    .cyber-green .cyber-val { color: #0f0; text-shadow: 0 0 8px #0f0; }
    
    .cyber-yellow { border-color: #ff0; box-shadow: 0 0 10px rgba(255,255,0,0.4); }
    .cyber-yellow .cyber-header { color: #ff0; border-bottom-color: #ff0; text-shadow: 0 0 5px #ff0; }
    .cyber-yellow .cyber-data { color: #e6a817; text-shadow: 0 0 5px #e6a817; }
    .cyber-yellow .cyber-val { color: #ff0; text-shadow: 0 0 8px #ff0; }
    .cyber-yellow .cyber-warn-badge { display: inline-block; background: #e6a817; }
    
    .cyber-red { border-color: #f00; box-shadow: 0 0 15px rgba(255,0,0,0.6); animation: glitch-border 0.5s infinite; }
    .cyber-red .cyber-header { color: #f00; border-bottom-color: #f00; text-shadow: 2px 0 #0ff, -2px 0 #f00; animation: glitch-text 0.3s infinite; }
    .cyber-red .cyber-data { color: #f00; text-shadow: 0 0 5px #f00; }
    .cyber-red .cyber-val { color: #f00; text-shadow: 0 0 8px #f00; }
    .cyber-red .cyber-warn-badge { display: inline-block; background: #f00; }

    @keyframes glitch-border { 0%, 100% { opacity: 1; transform: translateX(0); } 50% { opacity: 0.8; transform: translateX(1px); } }
    @keyframes glitch-text { 0%, 100% { transform: skew(0deg); } 50% { transform: skew(-5deg); } }
    @keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0; } }
</style>
"""

css_glassmorphism = """
<style>
    .stApp { background-color: #e6e6e6; color: #333; }
    h1, h2, h3 { color: #333 !important; }
    .glass-card { background: rgba(255, 255, 255, 0.4); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); border-radius: 16px; padding: 15px; margin-bottom: 15px; position: relative; overflow: hidden;}
    .glass-header { font-size: 1.2em; font-weight: bold; margin-bottom: 12px; z-index: 2; position: relative;}
    .glass-data-row { display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px; z-index: 2; position: relative;}
    .glass-data-block { border-radius: 8px; padding: 8px 12px; text-align: center; }
    .glass-label { font-size: 0.8em; color: #555; margin-bottom: 4px; }
    .glass-val { font-size: 1.5em; font-weight: 800; }
    .glass-liquid { position: absolute; bottom: -50%; left: -50%; width: 200%; height: 200%; border-radius: 40%; z-index: 0; }
    .glass-timestamp { font-size: 0.7em; color: #666; text-align: right; margin-top: 8px; z-index: 2; position: relative; }
    
    .glass-green { border: 1px solid rgba(255, 255, 255, 0.6); box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.1); }
    .glass-green .glass-data-block { background: rgba(52, 152, 219, 0.15); }
    .glass-green .glass-val { color: #2c3e50; }
    .glass-green .glass-liquid { background: rgba(52, 152, 219, 0.1); animation: liquid-spin 6s linear infinite; }
    
    .glass-yellow { background: rgba(255, 230, 150, 0.3); border: 1px solid rgba(255, 200, 50, 0.5); box-shadow: 0 8px 32px 0 rgba(243, 156, 18, 0.15); }
    .glass-yellow .glass-data-block { background: rgba(243, 156, 18, 0.2); }
    .glass-yellow .glass-val { color: #d35400; }
    .glass-yellow .glass-liquid { background: rgba(243, 156, 18, 0.2); animation: liquid-spin 4.5s linear infinite; }
    
    .glass-red { background: rgba(255, 200, 200, 0.4); border: 1px solid rgba(255, 100, 100, 0.6); box-shadow: 0 8px 32px 0 rgba(255, 50, 50, 0.25); }
    .glass-red .glass-data-block { background: rgba(231, 76, 60, 0.2); }
    .glass-red .glass-val { color: #c0392b; }
    .glass-red .glass-liquid { background: rgba(231, 76, 60, 0.25); animation: liquid-spin 3s linear infinite; }
    
    @keyframes liquid-spin { 0% { transform: translateY(50%) rotate(0deg); } 100% { transform: translateY(50%) rotate(360deg); } }
</style>
"""

css_ringpulse = """
<style>
    .stApp { background-color: #f7f9fa; color: #1f2937; }
    h1, h2, h3 { color: #1f2937 !important; }
    .ring-card { border-radius: 12px; padding: 16px; margin-bottom: 15px; box-shadow: 0 4px 15px rgba(0,0,0,0.03); display: flex; flex-direction: column; align-items: center; transition: transform 0.2s;}
    .ring-header { font-size: 1.1em; font-weight: bold; width: 100%; text-align: left; margin-bottom: 10px; color: #4a5568;}
    .ring-container { display: flex; gap: 15px; justify-content: center; width: 100%;}
    .ring-gauge { width: 70px; height: 70px; border-radius: 50%; display: flex; align-items: center; justify-content: center; position: relative; }
    .ring-inner { width: 56px; height: 56px; background: #ffffff; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 0.9em; box-shadow: inset 0 2px 4px rgba(0,0,0,0.05);}
    .ring-data-val { font-size: 1.1em; font-weight: bold; margin-top: 5px; }
    .ring-timestamp { font-size: 0.75em; color: #a0aec0; text-align: right; width: 100%; margin-top: 12px; }
    
    .ring-green { background: #ffffff; border: 1px solid #edf2f7; }
    .ring-yellow { background: #fffff0; border: 2px solid #ecc94b; }
    .ring-yellow .ring-inner { color: #b7791f; }
    .ring-red { background: #fff5f5; border: 2px solid #fc8181; animation: heartbeat 1.2s infinite; }
    .ring-red .ring-inner { color: #e53e3e; }
    
    @keyframes heartbeat { 0% { transform: scale(1); box-shadow: 0 0 0 0 rgba(229, 62, 62, 0.4); } 50% { transform: scale(1.03); box-shadow: 0 0 0 10px rgba(229, 62, 62, 0); } 100% { transform: scale(1); box-shadow: 0 0 0 0 rgba(229, 62, 62, 0); } }
</style>
"""

if style_choice == "經典簡約卡片": st.markdown(css_classic, unsafe_allow_html=True)
elif style_choice == "深色工業戰情室": st.markdown(css_dark_warroom, unsafe_allow_html=True)
elif style_choice == "清爽淺色卡片": st.markdown(css_clean_light, unsafe_allow_html=True)
elif style_choice == "科技儀表板 (深色)": st.markdown(css_modern, unsafe_allow_html=True)
elif style_choice == "新擬態風格 (柔和)": st.markdown(css_neumorphism, unsafe_allow_html=True)
elif style_choice == "極簡進度條 (直觀)": st.markdown(css_minimal, unsafe_allow_html=True)
elif style_choice == "賽博龐克 (霓虹科幻)": st.markdown(css_cyberpunk, unsafe_allow_html=True)
elif style_choice == "玻璃擬物 (液體波紋)": st.markdown(css_glassmorphism, unsafe_allow_html=True)
elif style_choice == "極簡光環 (脈動警報)": st.markdown(css_ringpulse, unsafe_allow_html=True)

# ==========================================
# 3. 資料獲取與處理邏輯
# ==========================================
SHEET_ID = "17msOHAvXZ9iND5fMJVUd7n3C_TFXD-uTFH4rvVLwJ7k".strip()
GID = "0" 
CSV_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&gid={GID}&tq=SELECT%20*%20ORDER%20BY%20A%20DESC%20LIMIT%2050"

@st.cache_data(ttl=60)
def get_latest_data():
    try:
        df = pd.read_csv(CSV_URL)

        if len(df.columns) >= 7:
            df = df.iloc[:, :7]
            df.columns = ['更新時間', 'Chamber', '溫度', '濕度', '狀態', '機型', 'IP']
        else:
            df = df.iloc[:, :5]
            df.columns = ['更新時間', 'Chamber', '溫度', '濕度', '狀態']
            df['機型'] = "---"
            df['IP'] = "---"

        df['Chamber'] = df['Chamber'].astype(str).str.replace(r'\.0$', '', regex=True).str.strip()
        latest_df = df.drop_duplicates(subset=['Chamber'], keep='first')

        data_dict = {}
        for _, row in latest_df.iterrows():
            data_dict[row['Chamber']] = {
                "temp": row['溫度'],
                "humi": row['濕度'],
                "time": row['更新時間'],
                "type": row['機型'],
                "ip": row['IP']
            }
        return data_dict
    except Exception as e:
        st.error(f"⚠️ 資料讀取異常：{e}")
        return {}

def get_status_color(temp, humi):
    if pd.isna(temp) or pd.isna(humi) or temp == "---" or humi == "---": return "offline"
    try:
        t, h = float(temp), float(humi)
        if t > 26 or h > 75: return "red"       
        if (17 <= t <= 24) and (10 <= h <= 65): return "green" 
        return "yellow"                         
    except: return "offline"

# ==========================================
# 4. 介面渲染函數
# ==========================================
def render_card(chamber_id, data_dict):
    room_data = data_dict.get(chamber_id, {})
    temp = room_data.get('temp', "---")
    humi = room_data.get('humi', "---")
    time_raw = room_data.get('time', "無資料")
    m_type_raw = room_data.get('type', "---")
    ip_raw = room_data.get('ip', "---")
    
    temp_disp = f"{float(temp):.1f}°C" if temp != "---" and not pd.isna(temp) else "--"
    humi_disp = f"{float(humi):.1f}%" if humi != "---" and not pd.isna(humi) else "--"
    m_type = "---" if pd.isna(m_type_raw) or str(m_type_raw).strip() == "" else str(m_type_raw).strip()
    ip_addr = "---" if pd.isna(ip_raw) or str(ip_raw).strip() == "" else str(ip_raw).strip()
    
    status = get_status_color(temp, humi) 
    time_disp = str(time_raw).split(" ")[-1] if " " in str(time_raw) else time_raw
    
    temp_pct = min((float(temp) / 40.0) * 100, 100) if temp != "---" and not pd.isna(temp) else 0
    humi_pct = min((float(humi) / 100.0) * 100, 100) if humi != "---" and not pd.isna(humi) else 0

    meta_info = f"{m_type} · {ip_addr}"

    if style_choice == "經典簡約卡片":
        return (
            f'<div class="sensor-card status-{status}">'
            f'<div class="card-header"><span class="room-name">{chamber_id}</span></div>'
            f'<div class="data-row">Temp: <span class="data-val">{temp_disp}</span></div>'
            f'<div class="data-row">Humidity: <span class="data-val">{humi_disp}</span></div>'
            f'<div style="display:flex; justify-content:space-between; font-size:0.75em; color:#888; margin-top:8px; border-top:1px solid #eee; padding-top:4px;">'
            f'<span>{meta_info}</span><span>{time_disp}</span></div></div>'
        )

    elif style_choice == "深色工業戰情室":
        return (
            f'<div class="war-card war-{status}">'
            f'<div class="war-header"><span class="war-room">{chamber_id}</span><span class="war-dot"></span></div>'
            f'<div class="war-metrics">'
            f'<div class="war-metric-box">'
            f'<div class="war-label">TEMP</div>'
            f'<div class="war-val">{temp_disp}</div>'
            f'<div class="war-bar-bg"><div class="war-bar-fill" style="width: {temp_pct}%;"></div></div>'
            f'</div>'
            f'<div class="war-metric-box">'
            f'<div class="war-label">HUMIDITY</div>'
            f'<div class="war-val">{humi_disp}</div>'
            f'<div class="war-bar-bg"><div class="war-bar-fill" style="width: {humi_pct}%;"></div></div>'
            f'</div>'
            f'</div>'
            f'<div class="war-footer"><span>{meta_info}</span><span>{time_disp}</span></div>'
            f'</div>'
        )

    elif style_choice == "清爽淺色卡片":
        badge_map = {
            "green": "NORMAL",
            "yellow": "ATTENTION",
            "red": "ALARM",
            "offline": "OFFLINE"
        }
        badge_text = badge_map.get(status, "OFFLINE")
        return (
            f'<div class="clean-card clean-{status}">'
            f'<div class="clean-header"><span class="clean-room">{chamber_id}</span><span class="clean-badge">{badge_text}</span></div>'
            f'<div class="clean-metrics">'
            f'<div class="clean-metric-item"><div class="clean-label">Temp</div><div class="clean-val">{temp_disp}</div></div>'
            f'<div class="clean-metric-item"><div class="clean-label">Humidity</div><div class="clean-val">{humi_disp}</div></div>'
            f'</div>'
            f'<div class="clean-footer"><span>{meta_info}</span><span>{time_disp}</span></div>'
            f'</div>'
        )
    
    elif style_choice == "科技儀表板 (深色)":
        return (
            f'<div class="tech-card status-{status}">'
            f'<div class="tech-header"><span class="tech-room">{chamber_id}</span></div>'
            f'<div class="gauges-container">'
            f'<div class="gauge-wrapper"><div class="gauge-ring"><span class="gauge-val">{temp_disp}</span></div></div>'
            f'<div class="gauge-wrapper"><div class="gauge-ring"><span class="gauge-val">{humi_disp}</span></div></div>'
            f'</div>'
            f'<div style="display:flex; justify-content:space-between; font-size:0.75em; color:#8fa1cd; margin-top:10px; border-top:1px solid #3b3f5c; padding-top:5px;">'
            f'<div>{meta_info}</div><div>{time_disp}</div></div></div>'
        )
    
    elif style_choice == "新擬態風格 (柔和)":
        return (
            f'<div class="neu-card neu-{status}">'
            f'<div class="neu-header"><span class="neu-room">{chamber_id}</span></div>'
            f'<div class="neu-data">溫度 <br><span class="neu-val">{temp_disp}</span></div>'
            f'<div class="neu-data">濕度 <br><span class="neu-val">{humi_disp}</span></div>'
            f'<div style="display:flex; justify-content:space-between; font-size:0.75em; color:#7f8c8d; margin-top:8px;">'
            f'<span>{meta_info}</span><span>{time_disp}</span></div></div>'
        )
    
    elif style_choice == "極簡進度條 (直觀)":
        icon = "🟢" if status == "green" else "🟡" if status == "yellow" else "🔴"
        return (
            f'<div class="min-card min-status-{status}">'
            f'<div class="min-header"><span>{chamber_id}</span><span>{icon}</span></div>'
            f'<div class="min-label"><span>溫度</span> <span>{temp_disp}</span></div>'
            f'<div class="bar-bg"><div class="bar-fill" style="width: {temp_pct}%;"></div></div>'
            f'<div class="min-label"><span>濕度</span> <span>{humi_disp}</span></div>'
            f'<div class="bar-bg"><div class="bar-fill" style="width: {humi_pct}%;"></div></div>'
            f'<div style="display:flex; justify-content:space-between; font-size:0.75em; color:#999; margin-top:8px;">'
            f'<span>{meta_info}</span><span>{time_disp}</span></div></div>'
        )
    
    elif style_choice == "賽博龐克 (霓虹科幻)":
        warn_txt = "SYS.OK" if status == "green" else ("SYS.WARN" if status == "yellow" else "SYS.ERR")
        return (
            f'<div class="cyber-card cyber-{status}">'
            f'<div class="cyber-header"><span>{chamber_id}</span><span class="cyber-warn-badge">{warn_txt}</span></div>'
            f'<div class="cyber-data-container">'
            f'<div class="cyber-data">TMP<span class="cyber-val">{temp_disp}</span></div>'
            f'<div class="cyber-data">HUM<span class="cyber-val">{humi_disp}</span></div>'
            f'</div>'
            f'<div style="display:flex; justify-content:space-between; font-size:0.7em; color:#888; margin-top:8px; border-top:1px dashed #333; padding-top:4px;">'
            f'<span>[{m_type}] {ip_addr}</span><span>SYNC: {time_disp}</span></div></div>'
        )
    
    elif style_choice == "玻璃擬物 (液體波紋)":
        return (
            f'<div class="glass-card glass-{status}">'
            f'<div class="glass-liquid" style="top: {100 - (humi_pct * 0.8)}%;"></div>'
            f'<div class="glass-header">{chamber_id}</div>'
            f'<div class="glass-data-row">'
            f'<div class="glass-data-block"><div class="glass-label">溫度</div><div class="glass-val">{temp_disp}</div></div>'
            f'<div class="glass-data-block"><div class="glass-label">濕度</div><div class="glass-val">{humi_disp}</div></div>'
            f'</div>'
            f'<div style="display:flex; justify-content:space-between; font-size:0.7em; color:#555; margin-top:8px; z-index:2; position:relative;">'
            f'<span>{meta_info}</span><span>{time_disp}</span></div></div>'
        )
    
    elif style_choice == "極簡光環 (脈動警報)":
        color_t = "#fc8181" if status == "red" else ("#ecc94b" if status == "yellow" else "#4299e1")
        color_h = "#fc8181" if status == "red" else ("#ecc94b" if status == "yellow" else "#48bb78")
        return (
            f'<div class="ring-card ring-{status}">'
            f'<div class="ring-header">{chamber_id}</div>'
            f'<div class="ring-container">'
            f'<div style="text-align:center;"><div class="ring-gauge" style="background: conic-gradient({color_t} {temp_pct}%, #edf2f7 0);"><div class="ring-inner">Temp</div></div><div class="ring-data-val">{temp_disp}</div></div>'
            f'<div style="text-align:center;"><div class="ring-gauge" style="background: conic-gradient({color_h} {humi_pct}%, #edf2f7 0);"><div class="ring-inner">Humi</div></div><div class="ring-data-val">{humi_disp}</div></div>'
            f'</div>'
            f'<div style="display:flex; justify-content:space-between; width:100%; font-size:0.75em; color:#a0aec0; margin-top:12px;">'
            f'<span>{meta_info}</span><span>{time_disp}</span></div></div>'
        )

# ==========================================
# 5. 主畫面佈局渲染
# ==========================================
data_dict = get_latest_data()

if not selected_floors:
    st.info("💡 請從上方選單中至少選擇一個樓層來顯示資料。")
else:
    for floor in all_floors:
        if floor in selected_floors:
            rooms = Chambers[floor]
            st.markdown(f"### 📍 {floor} Chamber")
            cols = st.columns(4) 
            for i, chamber in enumerate(rooms):
                with cols[i % 4]:
                    st.markdown(render_card(chamber, data_dict), unsafe_allow_html=True)
            st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
