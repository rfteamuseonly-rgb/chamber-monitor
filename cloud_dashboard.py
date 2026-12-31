import streamlit as st
import pandas as pd
from streamlit_autorefresh import st_autorefresh

# 設定網頁標題與寬度 (初始隱藏側邊欄)
st.set_page_config(page_title="Chamber 環境雲端看板", layout="wide", initial_sidebar_state="collapsed")

# ==========================================
# 0. 網頁平滑自動重整機制
# ==========================================
st_autorefresh(interval=300000, limit=None, key="data_refresh")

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
    "未來 HUD 科技感", "活潑彩色 Bento", "酷炫高對比霓虹",
    "經典簡約卡片", "科技儀表板 (深色)", "新擬態風格 (柔和)",
    "極簡進度條 (直觀)", "賽博龐克 (霓虹科幻)", "玻璃擬物 (液體波紋)",
    "極簡光環 (脈動警報)"
]

if "style" in st.query_params:
    init_style = st.query_params["style"]
    if init_style not in STYLE_OPTIONS:
        init_style = "未來 HUD 科技感"
else:
    init_style = "未來 HUD 科技感"

if "floors" in st.query_params:
    init_floors = st.query_params.get_all("floors")
    init_floors = [f for f in init_floors if f in all_floors]
    if not init_floors:
        init_floors = all_floors
else:
    init_floors = all_floors

# 讀取農曆年特效開關狀態 (預設開啟 "1")
init_cny = st.query_params.get("cny", "1") == "1"

def sync_to_url():
    st.query_params["style"] = st.session_state.ui_style
    st.query_params["floors"] = st.session_state.floor_filter
    st.query_params["cny"] = "1" if st.session_state.cny_mode else "0"

# 根據目前開關狀態動態顯示主標題
is_cny_preview = st.session_state.get("cny_mode", init_cny)
title_text = "🏮 🏭 Chamber 溫濕度雲端即時監控 🧧" if is_cny_preview else "🏭 Chamber 溫濕度雲端即時監控"
st.markdown(f"<h2 style='margin-bottom:10px;'>{title_text}</h2>", unsafe_allow_html=True)

with st.expander("⚙️ 點擊展開 / 隱藏介面設定 (風格切換與節慶特效)", expanded=False):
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

    cny_mode = st.toggle(
        "🏮 開啟農曆新年動態特效 (燈籠 / 賀歲跑馬燈 / 飄落紅包元寶)",
        value=init_cny,
        key="cny_mode",
        on_change=sync_to_url
    )

if "style" not in st.query_params or "floors" not in st.query_params or "cny" not in st.query_params:
    sync_to_url()

st.markdown("<hr style='margin-top: 5px; margin-bottom: 15px;'>", unsafe_allow_html=True)

# ==========================================
# 2. CSS 樣式定義 (10 種風格 + 農曆年動態特效)
# ==========================================
st.markdown("""
<style>
    #MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;}
    .block-container { padding-top: 1.5rem !important; padding-bottom: 1rem !important; }
    h3 { margin-top: 5px !important; margin-bottom: 12px !important; font-weight: 800 !important; }
</style>
""", unsafe_allow_html=True)

DARK_WIDGET_FIX = """
    [data-testid="stExpander"] {
        background-color: rgba(8, 20, 38, 0.92) !important;
        border: 1px solid rgba(56, 189, 248, 0.45) !important;
        border-radius: 10px !important;
    }
    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary *,
    [data-testid="stExpander"] label,
    [data-testid="stExpander"] p,
    [data-testid="stExpander"] span {
        color: #f1f5f9 !important;
    }
    [data-testid="stExpander"] svg { fill: #f1f5f9 !important; }
    [data-baseweb="select"] > div {
        background-color: #0d1b2e !important;
        border-color: #38bdf8 !important;
        color: #f8fafc !important;
    }
    [data-baseweb="select"] input { color: #f8fafc !important; }
"""

# 1. 未來 HUD 科技感
css_hud_scifi = f"""
<style>
    .stApp {{
        background: radial-gradient(circle at 50% 0%, #091e3a 0%, #030914 78%);
        color: #e0f2fe;
        font-family: 'Consolas', 'Segoe UI', monospace;
    }}
    h1, h2, h3, h4 {{
        color: #38bdf8 !important;
        text-transform: uppercase;
        letter-spacing: 1px;
        text-shadow: 0 0 12px rgba(56, 189, 248, 0.45);
    }}
    hr {{ border-color: rgba(56, 189, 248, 0.3) !important; }}
    {DARK_WIDGET_FIX}
    .hud-card {{
        background: linear-gradient(180deg, rgba(10, 31, 58, 0.94) 0%, rgba(4, 14, 28, 0.98) 100%);
        border: 1.5px solid #0ea5e9;
        clip-path: polygon(14px 0, calc(100% - 14px) 0, 100% 14px, 100% calc(100% - 14px), calc(100% - 14px) 100%, 14px 100%, 0 calc(100% - 14px), 0 14px);
        padding: 13px 15px 11px 15px;
        margin-bottom: 14px;
        box-shadow: inset 0 0 22px rgba(14, 165, 233, 0.22);
    }}
    .hud-top {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid rgba(56, 189, 248, 0.35);
        padding-bottom: 6px;
        margin-bottom: 10px;
    }}
    .hud-room {{
        font-size: 1.2em;
        font-weight: 800;
        color: #7dd3fc;
        letter-spacing: 1px;
    }}
    .hud-tag {{
        font-size: 0.65em;
        font-weight: 800;
        padding: 2px 8px;
        border-radius: 2px;
        background: rgba(14, 165, 233, 0.14);
        border: 1px solid #38bdf8;
        color: #38bdf8;
        letter-spacing: 0.8px;
    }}
    .hud-grid {{
        display: flex;
        justify-content: space-between;
        gap: 9px;
        margin-bottom: 8px;
    }}
    .hud-box {{
        flex: 1;
        background: rgba(3, 12, 24, 0.85);
        border: 1px solid rgba(56, 189, 248, 0.35);
        border-left: 3px solid #38bdf8;
        padding: 7px 9px;
    }}
    .hud-lbl {{
        font-size: 0.65em;
        color: #38bdf8;
        font-weight: 700;
        letter-spacing: 0.8px;
    }}
    .hud-num {{
        font-size: 1.38em;
        font-weight: 900;
        color: #2dd4bf;
        text-shadow: 0 0 10px rgba(45, 212, 191, 0.45);
        margin: 2px 0 6px 0;
    }}
    .hud-bars {{
        display: flex;
        gap: 3px;
        height: 6px;
    }}
    .hud-seg {{
        flex: 1;
        height: 100%;
        background: rgba(56, 189, 248, 0.14);
    }}
    .hud-foot {{
        display: flex;
        justify-content: space-between;
        font-size: 0.7em;
        color: #64748b;
        border-top: 1px solid rgba(56, 189, 248, 0.2);
        padding-top: 5px;
    }}
    .hud-green .hud-tag {{ color: #2dd4bf; border-color: #2dd4bf; background: rgba(45, 212, 191, 0.14); }}
    .hud-green .hud-seg.on {{ background: #2dd4bf; box-shadow: 0 0 6px #2dd4bf; }}
    .hud-yellow {{ border-color: #f59e0b; }}
    .hud-yellow .hud-box {{ border-left-color: #fbbf24; border-color: rgba(245, 158, 11, 0.4); }}
    .hud-yellow .hud-tag {{ color: #fbbf24; border-color: #fbbf24; background: rgba(251, 191, 36, 0.16); }}
    .hud-yellow .hud-num {{ color: #fbbf24; text-shadow: 0 0 10px rgba(251, 191, 36, 0.5); }}
    .hud-yellow .hud-seg.on {{ background: #fbbf24; box-shadow: 0 0 6px #fbbf24; }}
    .hud-red {{ border-color: #f43f5e; }}
    .hud-red .hud-box {{ border-left-color: #fb7185; border-color: rgba(244, 63, 94, 0.45); }}
    .hud-red .hud-tag {{ color: #fb7185; border-color: #fb7185; background: rgba(251, 113, 133, 0.18); }}
    .hud-red .hud-num {{ color: #fb7185; text-shadow: 0 0 12px rgba(251, 113, 133, 0.6); }}
    .hud-red .hud-seg.on {{ background: #fb7185; box-shadow: 0 0 6px #fb7185; }}
    .hud-offline {{ border-color: #475569; opacity: 0.72; }}
    .hud-offline .hud-box {{ border-left-color: #64748b; }}
    .hud-offline .hud-tag {{ color: #94a3b8; border-color: #64748b; background: transparent; }}
    .hud-offline .hud-num {{ color: #94a3b8; text-shadow: none; }}
</style>
"""

# 2. 活潑彩色 Bento
css_bento_playful = """
<style>
    .stApp {
        background: linear-gradient(135deg, #ecfdf5 0%, #fffbeb 52%, #fdf2f8 100%);
        color: #1e293b;
    }
    h1, h2, h3 { color: #0f172a !important; }
    .bento-card {
        background: #ffffff;
        border-radius: 18px;
        border: 2px solid #e2e8f0;
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.06);
        overflow: hidden;
        margin-bottom: 14px;
    }
    .bento-banner {
        padding: 9px 14px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-weight: 800;
        font-size: 1.1em;
    }
    .bento-pill {
        background: rgba(255, 255, 255, 0.92);
        font-size: 0.7em;
        font-weight: 800;
        padding: 3px 10px;
        border-radius: 999px;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
    }
    .bento-body {
        padding: 12px 14px 8px 14px;
        display: flex;
        justify-content: space-between;
        gap: 10px;
    }
    .bento-tile {
        flex: 1;
        background: #f8fafc;
        border-radius: 12px;
        padding: 8px 10px;
    }
    .bento-lbl { font-size: 0.74em; font-weight: 700; color: #64748b; }
    .bento-val-t { font-size: 1.42em; font-weight: 900; color: #f59e0b; line-height: 1.2; margin-top: 2px; }
    .bento-val-h { font-size: 1.42em; font-weight: 900; color: #10b981; line-height: 1.2; margin-top: 2px; }
    .bento-foot {
        padding: 4px 14px 11px 14px;
        display: flex;
        justify-content: space-between;
        font-size: 0.72em;
        color: #94a3b8;
        font-weight: 600;
    }
    .bento-green { border-color: #a7f3d0; }
    .bento-green .bento-banner { background: linear-gradient(90deg, #6ee7b7 0%, #99f6e4 100%); color: #064e3b; }
    .bento-green .bento-pill { color: #059669; }
    .bento-green .bento-tile { background: #f0fdf4; }
    .bento-yellow { border-color: #fde68a; }
    .bento-yellow .bento-banner { background: linear-gradient(90deg, #fcd34d 0%, #fed7aa 100%); color: #78350f; }
    .bento-yellow .bento-pill { color: #d97706; }
    .bento-yellow .bento-tile { background: #fffbeb; }
    .bento-red { border-color: #fda4af; }
    .bento-red .bento-banner { background: linear-gradient(90deg, #fb7185 0%, #fecdd3 100%); color: #881337; }
    .bento-red .bento-pill { color: #e11d48; }
    .bento-red .bento-tile { background: #fff1f2; }
    .bento-offline { border-color: #cbd5e1; }
    .bento-offline .bento-banner { background: #e2e8f0; color: #475569; }
    .bento-offline .bento-pill { color: #64748b; }
    .bento-offline .bento-val-t, .bento-offline .bento-val-h { color: #94a3b8; }
</style>
"""

# 3. 酷炫高對比霓虹
css_neon_highcontrast = f"""
<style>
    .stApp {{
        background-color: #040407;
        color: #f8fafc;
        font-family: 'Consolas', 'Segoe UI', sans-serif;
    }}
    h1, h2, h3 {{ color: #f8fafc !important; }}
    hr {{ border-color: #1e1b4b !important; }}
    {DARK_WIDGET_FIX}
    .neon-card {{
        background: #08080f;
        border: 2px solid #00f0ff;
        border-radius: 10px;
        padding: 12px 14px 10px 14px;
        margin-bottom: 14px;
        box-shadow: 0 0 16px rgba(0, 240, 255, 0.32), inset 0 0 10px rgba(0, 240, 255, 0.08);
    }}
    .neon-head {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 9px;
    }}
    .neon-room {{ font-size: 1.2em; font-weight: 900; color: #ffffff; letter-spacing: 0.6px; }}
    .neon-badge {{
        font-size: 0.66em;
        font-weight: 900;
        padding: 2px 8px;
        border-radius: 4px;
        color: #00f0ff;
        border: 1.5px solid #00f0ff;
        background: rgba(0, 240, 255, 0.14);
        box-shadow: 0 0 8px rgba(0, 240, 255, 0.35);
    }}
    .neon-row {{
        display: flex;
        justify-content: space-between;
        gap: 9px;
        margin-bottom: 7px;
    }}
    .neon-box {{
        flex: 1;
        background: #0d0d18;
        border: 1px solid #1e1e32;
        border-radius: 6px;
        padding: 7px 9px;
    }}
    .neon-lbl {{ font-size: 0.64em; color: #94a3b8; font-weight: 800; margin-bottom: 4px; letter-spacing: 0.5px; }}
    .neon-bar-val-t {{
        border-left: 4px solid #a3e635;
        padding-left: 8px;
        font-size: 1.32em;
        font-weight: 900;
        color: #a3e635;
        text-shadow: 0 0 10px rgba(163, 230, 53, 0.5);
        line-height: 1.15;
    }}
    .neon-bar-val-h {{
        border-left: 4px solid #ff2a85;
        padding-left: 8px;
        font-size: 1.32em;
        font-weight: 900;
        color: #ff2a85;
        text-shadow: 0 0 10px rgba(255, 42, 133, 0.55);
        line-height: 1.15;
    }}
    .neon-foot {{
        display: flex;
        justify-content: space-between;
        font-size: 0.7em;
        color: #64748b;
        border-top: 1px solid #1a1a2e;
        padding-top: 5px;
    }}
    .neon-yellow {{
        border-color: #facc15;
        box-shadow: 0 0 18px rgba(250, 204, 21, 0.42), inset 0 0 12px rgba(250, 204, 21, 0.12);
    }}
    .neon-yellow .neon-badge {{
        color: #facc15;
        border-color: #facc15;
        background: rgba(250, 204, 21, 0.16);
        box-shadow: 0 0 8px rgba(250, 204, 21, 0.4);
    }}
    .neon-yellow .neon-bar-val-t {{
        color: #facc15;
        border-left-color: #facc15;
        text-shadow: 0 0 12px rgba(250, 204, 21, 0.6);
    }}
    .neon-red {{
        border-color: #ff2a85;
        box-shadow: 0 0 22px rgba(255, 42, 133, 0.58), inset 0 0 14px rgba(255, 42, 133, 0.18);
    }}
    .neon-red .neon-badge {{
        color: #ff2a85;
        border-color: #ff2a85;
        background: rgba(255, 42, 133, 0.2);
        box-shadow: 0 0 10px rgba(255, 42, 133, 0.5);
    }}
    .neon-red .neon-bar-val-t {{
        color: #ff2a85;
        border-left-color: #ff2a85;
        text-shadow: 0 0 12px rgba(255, 42, 133, 0.65);
    }}
    .neon-offline {{ border-color: #475569; box-shadow: none; opacity: 0.7; }}
    .neon-offline .neon-badge {{ color: #94a3b8; border-color: #475569; background: transparent; box-shadow: none; }}
    .neon-offline .neon-bar-val-t, .neon-offline .neon-bar-val-h {{ color: #94a3b8; border-left-color: #64748b; text-shadow: none; }}
</style>
"""

# 既有風格 CSS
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
</style>
"""

css_modern = f"""
<style>
    .stApp {{ background-color: #121420; color: white; }}
    h1, h2, h3, h4, h5, h6, span {{ color: #e2e8f0 !important; }}
    {DARK_WIDGET_FIX}
    .tech-card {{ background: linear-gradient(145deg, #2A2D43, #1e2030); border-radius: 10px; padding: 12px; margin-bottom: 12px; box-shadow: 0 6px 12px rgba(0,0,0,0.3); border: 1px solid #3b3f5c; }}
    .tech-header {{ display: flex; justify-content: space-between; border-bottom: 1px solid #4b5070; padding-bottom: 6px; margin-bottom: 10px; }}
    .tech-room {{ font-size: 1.25em; font-weight: bold; }}
    .gauges-container {{ display: flex; justify-content: space-around; margin-bottom: 5px;}}
    .gauge-wrapper {{ display: flex; flex-direction: column; align-items: center; }}
    .gauge-ring {{ width: 70px; height: 70px; border-radius: 50%; display: flex; justify-content: center; align-items: center; background: #1e2030; border: 4px solid #4b5070; }}
    .gauge-val {{ font-size: 1.1em; font-weight: bold; }}
    .status-green .gauge-ring {{ border-color: #00d2ff; box-shadow: 0 0 10px rgba(0,210,255,0.3); }}
    .status-yellow .gauge-ring {{ border-color: #f6ad55; box-shadow: 0 0 10px rgba(246,173,85,0.4); }}
    .status-red .gauge-ring {{ border-color: #fc8181; box-shadow: 0 0 10px rgba(252,129,129,0.5); }}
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
</style>
"""

css_cyberpunk = f"""
<style>
    .stApp {{ background-color: #010103; color: #0ff; font-family: 'Courier New', Courier, monospace; }}
    h1, h2, h3 {{ color: #0ff !important; text-shadow: 0 0 5px #0ff; }}
    {DARK_WIDGET_FIX}
    .cyber-card {{ background: #010103; border: 2px solid #0ff; border-radius: 8px; padding: 15px; margin-bottom: 15px; position: relative; }}
    .cyber-header {{ font-size: 1.4em; font-weight: bold; display: flex; justify-content: space-between; margin-bottom: 10px; padding-bottom: 5px; border-bottom: 1px dashed; }}
    .cyber-data-container {{ display: flex; justify-content: space-around; align-items: center; margin: 15px 0; }}
    .cyber-data {{ font-size: 1.1em; text-align: center; }}
    .cyber-val {{ font-size: 2.2em; font-weight: bold; display: block; margin-top: 5px; }}
    .cyber-warn-badge {{ display: none; color: #fff; padding: 2px 6px; font-size: 0.6em; border-radius: 3px; animation: blink 0.5s infinite;}}
    .cyber-green {{ border-color: #0ff; box-shadow: 0 0 10px rgba(0,255,255,0.3); }}
    .cyber-green .cyber-header {{ color: #0ff; border-bottom-color: #0ff; text-shadow: 0 0 5px #0ff; }}
    .cyber-green .cyber-data {{ color: #0ff; text-shadow: 0 0 5px #0ff; }}
    .cyber-green .cyber-val {{ color: #0f0; text-shadow: 0 0 8px #0f0; }}
    .cyber-yellow {{ border-color: #ff0; box-shadow: 0 0 10px rgba(255,255,0,0.4); }}
    .cyber-yellow .cyber-header {{ color: #ff0; border-bottom-color: #ff0; text-shadow: 0 0 5px #ff0; }}
    .cyber-yellow .cyber-data {{ color: #e6a817; text-shadow: 0 0 5px #e6a817; }}
    .cyber-yellow .cyber-val {{ color: #ff0; text-shadow: 0 0 8px #ff0; }}
    .cyber-yellow .cyber-warn-badge {{ display: inline-block; background: #e6a817; }}
    .cyber-red {{ border-color: #f00; box-shadow: 0 0 15px rgba(255,0,0,0.6); animation: glitch-border 0.5s infinite; }}
    .cyber-red .cyber-header {{ color: #f00; border-bottom-color: #f00; text-shadow: 2px 0 #0ff, -2px 0 #f00; animation: glitch-text 0.3s infinite; }}
    .cyber-red .cyber-data {{ color: #f00; text-shadow: 0 0 5px #f00; }}
    .cyber-red .cyber-val {{ color: #f00; text-shadow: 0 0 8px #f00; }}
    .cyber-red .cyber-warn-badge {{ display: inline-block; background: #f00; }}
    @keyframes glitch-border {{ 0%, 100% {{ opacity: 1; transform: translateX(0); }} 50% {{ opacity: 0.8; transform: translateX(1px); }} }}
    @keyframes glitch-text {{ 0%, 100% {{ transform: skew(0deg); }} 50% {{ transform: skew(-5deg); }} }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}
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
    .ring-green { background: #ffffff; border: 1px solid #edf2f7; }
    .ring-yellow { background: #fffff0; border: 2px solid #ecc94b; }
    .ring-yellow .ring-inner { color: #b7791f; }
    .ring-red { background: #fff5f5; border: 2px solid #fc8181; animation: heartbeat 1.2s infinite; }
    .ring-red .ring-inner { color: #e53e3e; }
    @keyframes heartbeat { 0% { transform: scale(1); box-shadow: 0 0 0 0 rgba(229, 62, 62, 0.4); } 50% { transform: scale(1.03); box-shadow: 0 0 0 10px rgba(229, 62, 62, 0); } 100% { transform: scale(1); box-shadow: 0 0 0 0 rgba(229, 62, 62, 0); } }
</style>
"""

# 農曆新年疊加動態特效 (適用全部 10 種風格，不遮擋操作)
cny_overlay_html = """
<style>
    /* 左右搖擺紅燈籠 */
    .cny-lantern-box {
        position: fixed;
        top: -8px;
        z-index: 9999;
        pointer-events: none;
        transform-origin: top center;
        animation: cny-swing 3.5s ease-in-out infinite;
    }
    .cny-lantern-left { left: 20px; }
    .cny-lantern-right { right: 20px; animation-delay: -1.75s; }
    .cny-lantern {
        font-size: 2.9rem;
        filter: drop-shadow(0 0 12px rgba(255, 68, 0, 0.75));
    }
    @keyframes cny-swing {
        0%, 100% { transform: rotate(-6deg); }
        50% { transform: rotate(6deg); }
    }

    /* 紅金賀歲跑馬燈橫幅 */
    .cny-marquee {
        width: 100%;
        overflow: hidden;
        background: linear-gradient(90deg, #8e0e00 0%, #d41414 50%, #8e0e00 100%) !important;
        padding: 6px 0;
        border-radius: 8px;
        border: 1.5px solid #ffd700;
        margin-bottom: 14px;
        box-shadow: 0 3px 12px rgba(212, 20, 20, 0.35);
    }
    .cny-marquee-text {
        display: inline-block;
        white-space: nowrap;
        padding-left: 100%;
        animation: cny-marquee-scroll 20s linear infinite;
        font-size: 0.95em;
        font-weight: 800;
        letter-spacing: 1px;
        color: #ffd700 !important;
        text-shadow: 0 1px 3px rgba(0, 0, 0, 0.5);
    }
    @keyframes cny-marquee-scroll {
        0% { transform: translateX(0); }
        100% { transform: translateX(-100%); }
    }

    /* 全螢幕飄落紅包 / 金元寶 (滑鼠可穿透) */
    .cny-particles {
        position: fixed;
        top: 0; left: 0;
        width: 100vw; height: 100vh;
        pointer-events: none;
        z-index: 9998;
        overflow: hidden;
    }
    .cny-drop {
        position: absolute;
        top: -10%;
        opacity: 0.5;
        animation: cny-fall linear infinite;
        font-size: 1.25rem;
    }
    @keyframes cny-fall {
        0% { transform: translateY(-10vh) rotate(0deg); opacity: 0.65; }
        100% { transform: translateY(110vh) rotate(360deg); opacity: 0; }
    }
    .cd1 { left: 7%;  animation-duration: 9.5s; animation-delay: 0s; }
    .cd2 { left: 22%; animation-duration: 12.5s; animation-delay: 2s; }
    .cd3 { left: 39%; animation-duration: 10.5s; animation-delay: 4s; }
    .cd4 { left: 57%; animation-duration: 13s;   animation-delay: 1s; }
    .cd5 { left: 74%; animation-duration: 11s;   animation-delay: 3s; }
    .cd6 { left: 90%; animation-duration: 9s;    animation-delay: 5s; }
</style>

<div class="cny-lantern-box cny-lantern-left"><div class="cny-lantern">🏮</div></div>
<div class="cny-lantern-box cny-lantern-right"><div class="cny-lantern">🏮</div></div>

<div class="cny-marquee">
    <div class="cny-marquee-text">🧧 恭賀新禧・新春大吉！願所有 Chamber 溫濕度穩定達標、設備乖乖不警報、測試一路綠燈！ 🏮✨</div>
</div>

<div class="cny-particles">
    <div class="cny-drop cd1">🧧</div>
    <div class="cny-drop cd2">💰</div>
    <div class="cny-drop cd3">✨</div>
    <div class="cny-drop cd4">🏮</div>
    <div class="cny-drop cd5">💰</div>
    <div class="cny-drop cd6">🧧</div>
</div>
"""

if style_choice == "未來 HUD 科技感": st.markdown(css_hud_scifi, unsafe_allow_html=True)
elif style_choice == "活潑彩色 Bento": st.markdown(css_bento_playful, unsafe_allow_html=True)
elif style_choice == "酷炫高對比霓虹": st.markdown(css_neon_highcontrast, unsafe_allow_html=True)
elif style_choice == "經典簡約卡片": st.markdown(css_classic, unsafe_allow_html=True)
elif style_choice == "科技儀表板 (深色)": st.markdown(css_modern, unsafe_allow_html=True)
elif style_choice == "新擬態風格 (柔和)": st.markdown(css_neumorphism, unsafe_allow_html=True)
elif style_choice == "極簡進度條 (直觀)": st.markdown(css_minimal, unsafe_allow_html=True)
elif style_choice == "賽博龐克 (霓虹科幻)": st.markdown(css_cyberpunk, unsafe_allow_html=True)
elif style_choice == "玻璃擬物 (液體波紋)": st.markdown(css_glassmorphism, unsafe_allow_html=True)
elif style_choice == "極簡光環 (脈動警報)": st.markdown(css_ringpulse, unsafe_allow_html=True)

# 若開啟過年特效，疊加在任何一種風格上方
if cny_mode:
    st.markdown(cny_overlay_html, unsafe_allow_html=True)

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

def build_hud_segments(pct, total_segs=8):
    lit = max(0, min(total_segs, round((pct / 100.0) * total_segs)))
    return "".join(f'<div class="hud-seg {"on" if i < lit else ""}"></div>' for i in range(total_segs))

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

    if style_choice == "未來 HUD 科技感":
        tag_map = {"green": "ONLINE · SAFE", "yellow": "WARN · DRIFT", "red": "ALERT · HIGH", "offline": "OFFLINE"}
        t_segs = build_hud_segments(temp_pct, total_segs=8)
        h_segs = build_hud_segments(humi_pct, total_segs=8)
        return (
            f'<div class="hud-card hud-{status}">'
            f'<div class="hud-top"><span class="hud-room">{chamber_id}</span><span class="hud-tag">{tag_map.get(status, "OFFLINE")}</span></div>'
            f'<div class="hud-grid">'
            f'<div class="hud-box"><div class="hud-lbl">TEMP</div><div class="hud-num">{temp_disp}</div><div class="hud-bars">{t_segs}</div></div>'
            f'<div class="hud-box"><div class="hud-lbl">HUMIDITY</div><div class="hud-num">{humi_disp}</div><div class="hud-bars">{h_segs}</div></div>'
            f'</div>'
            f'<div class="hud-foot"><span>{meta_info}</span><span>{time_disp}</span></div>'
            f'</div>'
        )

    elif style_choice == "活潑彩色 Bento":
        pill_map = {"green": "舒適正常 ✨", "yellow": "留意微調 ⚡", "red": "溫度偏高 🚨", "offline": "離線中 💤"}
        return (
            f'<div class="bento-card bento-{status}">'
            f'<div class="bento-banner"><span>{chamber_id}</span><span class="bento-pill">{pill_map.get(status, "離線中")}</span></div>'
            f'<div class="bento-body">'
            f'<div class="bento-tile"><div class="bento-lbl">☀️ 溫度</div><div class="bento-val-t">{temp_disp}</div></div>'
            f'<div class="bento-tile"><div class="bento-lbl">💧 濕度</div><div class="bento-val-h">{humi_disp}</div></div>'
            f'</div>'
            f'<div class="bento-foot"><span>{meta_info}</span><span>{time_disp}</span></div>'
            f'</div>'
        )

    elif style_choice == "酷炫高對比霓虹":
        badge_map = {"green": "STABLE", "yellow": "WARNING", "red": "CRITICAL", "offline": "NO SIGNAL"}
        return (
            f'<div class="neon-card neon-{status}">'
            f'<div class="neon-head"><span class="neon-room">{chamber_id}</span><span class="neon-badge">{badge_map.get(status, "OFFLINE")}</span></div>'
            f'<div class="neon-row">'
            f'<div class="neon-box"><div class="neon-lbl">TEMPERATURE</div><div class="neon-bar-val-t">{temp_disp}</div></div>'
            f'<div class="neon-box"><div class="neon-lbl">HUMIDITY</div><div class="neon-bar-val-h">{humi_disp}</div></div>'
            f'</div>'
            f'<div class="neon-foot"><span>{meta_info}</span><span>{time_disp}</span></div>'
            f'</div>'
        )

    elif style_choice == "經典簡約卡片":
        return (
            f'<div class="sensor-card status-{status}">'
            f'<div class="card-header"><span class="room-name">{chamber_id}</span></div>'
            f'<div class="data-row">Temp: <span class="data-val">{temp_disp}</span></div>'
            f'<div class="data-row">Humidity: <span class="data-val">{humi_disp}</span></div>'
            f'<div style="display:flex; justify-content:space-between; font-size:0.75em; color:#888; margin-top:8px; border-top:1px solid #eee; padding-top:4px;">'
            f'<span>{meta_info}</span><span>{time_disp}</span></div></div>'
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
floor_icon = "🏮" if cny_mode else "📍"

if not selected_floors:
    st.info("💡 請從上方選單中至少選擇一個樓層來顯示資料。")
else:
    for floor in all_floors:
        if floor in selected_floors:
            rooms = Chambers[floor]
            st.markdown(f"### {floor_icon} {floor} Chamber")
            cols = st.columns(4)
            for i, chamber in enumerate(rooms):
                with cols[i % 4]:
                    st.markdown(render_card(chamber, data_dict), unsafe_allow_html=True)
            st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
