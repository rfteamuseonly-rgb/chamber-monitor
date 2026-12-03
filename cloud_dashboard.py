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
    "未來 HUD 科技感", "活潑彩色 Bento", "酷炫高對比霓虹",
    "深色工業戰情室", "清爽淺色卡片", "經典簡約卡片",
    "科技儀表板 (深色)", "新擬態風格 (柔和)", "極簡進度條 (直觀)",
    "賽博龐克 (霓虹科幻)", "玻璃擬物 (液體波紋)", "極簡光環 (脈動警報)"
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
# 2. CSS 樣式定義 (含深色選單修正與 3 款新設計稿)
# ==========================================
st.markdown("""
<style>
    #MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;}
    .block-container { padding-top: 1.5rem !important; padding-bottom: 1rem !important; }
    h3 { margin-top: 5px !important; margin-bottom: 12px !important; font-weight: 700 !important; }
</style>
""", unsafe_allow_html=True)

# 共用：深色背景下修正 Streamlit 原生 Expander / Radio / Multiselect 文字與底色
DARK_WIDGET_FIX = """
    [data-testid="stExpander"] {
        background-color: rgba(13, 22, 36, 0.9) !important;
        border: 1px solid rgba(56, 189, 248, 0.35) !important;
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
        background-color: #111c2d !important;
        border-color: #334155 !important;
        color: #f8fafc !important;
    }
    [data-baseweb="select"] input { color: #f8fafc !important; }
"""

# ------------------------------------------
# 新設計稿 1：未來 HUD 科技感
# ------------------------------------------
css_hud_scifi = f"""
<style>
    .stApp {{
        background: radial-gradient(circle at 50% 0%, #0a192f 0%, #030712 75%);
        color: #e0f2fe;
        font-family: 'Segoe UI', 'Consolas', monospace;
    }}
    h1, h2, h3, h4 {{ color: #7dd3fc !important; letter-spacing: 0.5px; text-shadow: 0 0 10px rgba(56, 189, 248, 0.35); }}
    hr {{ border-color: rgba(56, 189, 248, 0.25) !important; }}
    {DARK_WIDGET_FIX}

    .hud-card {{
        background: linear-gradient(180deg, rgba(8, 25, 48, 0.92) 0%, rgba(4, 13, 26, 0.96) 100%);
        border: 1.5px solid #0284c7;
        clip-path: polygon(12px 0, 100% 0, 100% calc(100% - 12px), calc(100% - 12px) 100%, 0 100%, 0 12px);
        padding: 14px 15px 11px 15px;
        margin-bottom: 14px;
        box-shadow: inset 0 0 18px rgba(14, 165, 233, 0.16), 0 6px 18px rgba(0, 0, 0, 0.55);
        position: relative;
    }}
    .hud-top {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid rgba(56, 189, 248, 0.25);
        padding-bottom: 6px;
        margin-bottom: 10px;
    }}
    .hud-room {{
        font-size: 1.2em;
        font-weight: 800;
        color: #38bdf8;
        letter-spacing: 0.8px;
    }}
    .hud-tag {{
        font-size: 0.68em;
        font-weight: 700;
        padding: 2px 7px;
        border: 1px solid currentColor;
        border-radius: 3px;
        letter-spacing: 0.6px;
    }}
    .hud-grid {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 10px;
        margin-bottom: 8px;
    }}
    .hud-box {{
        flex: 1;
        background: rgba(2, 132, 199, 0.08);
        border: 1px solid rgba(56, 189, 248, 0.22);
        border-radius: 4px;
        padding: 7px 9px;
    }}
    .hud-lbl {{
        font-size: 0.68em;
        color: #7dd3fc;
        letter-spacing: 0.5px;
    }}
    .hud-num {{
        font-size: 1.35em;
        font-weight: 800;
        color: #34d399;
        text-shadow: 0 0 8px rgba(52, 211, 153, 0.35);
        margin-top: 1px;
    }}
    .hud-bars {{
        display: flex;
        gap: 3px;
        margin-top: 5px;
        height: 7px;
        align-items: flex-end;
    }}
    .hud-seg {{
        flex: 1;
        height: 100%;
        background: rgba(148, 163, 184, 0.2);
        border-radius: 1px;
    }}
    .hud-foot {{
        display: flex;
        justify-content: space-between;
        font-size: 0.7em;
        color: #64748b;
        border-top: 1px dashed rgba(56, 189, 248, 0.2);
        padding-top: 5px;
    }}

    /* 狀態配色 */
    .hud-green .hud-tag {{ color: #34d399; }}
    .hud-green .hud-seg.on {{ background: #34d399; box-shadow: 0 0 5px #34d399; }}

    .hud-yellow {{ border-color: #eab308; box-shadow: inset 0 0 18px rgba(234, 179, 8, 0.22); }}
    .hud-yellow .hud-tag {{ color: #facc15; }}
    .hud-yellow .hud-num {{ color: #facc15; text-shadow: 0 0 8px rgba(250, 204, 21, 0.4); }}
    .hud-yellow .hud-seg.on {{ background: #facc15; box-shadow: 0 0 5px #facc15; }}

    .hud-red {{ border-color: #f43f5e; box-shadow: inset 0 0 22px rgba(244, 63, 94, 0.32); }}
    .hud-red .hud-tag {{ color: #fb7185; }}
    .hud-red .hud-num {{ color: #fb7185; text-shadow: 0 0 10px rgba(251, 113, 133, 0.5); }}
    .hud-red .hud-seg.on {{ background: #fb7185; box-shadow: 0 0 6px #fb7185; }}

    .hud-offline {{ border-color: #475569; opacity: 0.72; }}
    .hud-offline .hud-tag {{ color: #94a3b8; }}
    .hud-offline .hud-num {{ color: #94a3b8; text-shadow: none; }}
</style>
"""

# ------------------------------------------
# 新設計稿 2：活潑彩色 Bento 格
# ------------------------------------------
css_bento_playful = """
<style>
    .stApp {
        background: linear-gradient(135deg, #f0f9ff 0%, #fefce8 50%, #fdf2f8 100%);
        color: #1e293b;
    }
    h1, h2, h3 { color: #0f172a !important; }
    .bento-card {
        background: #ffffff;
        border-radius: 22px;
        border: 2px solid #f1f5f9;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
        overflow: hidden;
        margin-bottom: 16px;
        transition: transform 0.18s ease;
    }
    .bento-banner {
        padding: 9px 16px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-weight: 800;
        font-size: 1.12em;
    }
    .bento-pill {
        background: rgba(255, 255, 255, 0.85);
        color: #0f172a;
        font-size: 0.72em;
        font-weight: 700;
        padding: 2px 10px;
        border-radius: 999px;
    }
    .bento-body {
        padding: 13px 16px 10px 16px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 10px;
    }
    .bento-item { flex: 1; }
    .bento-lbl { font-size: 0.78em; font-weight: 700; color: #64748b; }
    .bento-val { font-size: 1.5em; font-weight: 900; line-height: 1.15; margin-top: 2px; }
    .bento-foot {
        padding: 6px 16px 11px 16px;
        display: flex;
        justify-content: space-between;
        font-size: 0.72em;
        color: #94a3b8;
        font-weight: 600;
    }

    /* 活潑色彩配置 */
    .bento-green .bento-banner { background: linear-gradient(90deg, #a7f3d0 0%, #6ee7b7 100%); color: #064e3b; }
    .bento-green .bento-val-t { color: #f59e0b; }
    .bento-green .bento-val-h { color: #10b981; }

    .bento-yellow { border-color: #fde68a; }
    .bento-yellow .bento-banner { background: linear-gradient(90deg, #fde68a 0%, #fed7aa 100%); color: #78350f; }
    .bento-yellow .bento-val-t { color: #ea580c; }
    .bento-yellow .bento-val-h { color: #d97706; }

    .bento-red { border-color: #fecdd3; }
    .bento-red .bento-banner { background: linear-gradient(90deg, #fecdd3 0%, #fda4af 100%); color: #881337; }
    .bento-red .bento-val-t { color: #e11d48; }
    .bento-red .bento-val-h { color: #be123c; }

    .bento-offline .bento-banner { background: #e2e8f0; color: #475569; }
    .bento-offline .bento-val-t, .bento-offline .bento-val-h { color: #94a3b8; }
</style>
"""

# ------------------------------------------
# 新設計稿 3：酷炫高對比霓虹風
# ------------------------------------------
css_neon_highcontrast = f"""
<style>
    .stApp {{
        background-color: #050508;
        color: #f8fafc;
        font-family: 'Consolas', 'Segoe UI', sans-serif;
    }}
    h1, h2, h3 {{ color: #f8fafc !important; }}
    hr {{ border-color: #1e1b4b !important; }}
    {DARK_WIDGET_FIX}

    .neon-card {{
        background: #090910;
        border: 2px solid #22d3ee;
        border-radius: 12px;
        padding: 13px 15px 10px 15px;
        margin-bottom: 14px;
        box-shadow: 0 0 14px rgba(34, 211, 238, 0.25), inset 0 0 12px rgba(34, 211, 238, 0.08);
    }}
    .neon-head {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10px;
    }}
    .neon-room {{
        font-size: 1.25em;
        font-weight: 900;
        color: #ffffff;
        letter-spacing: 0.6px;
    }}
    .neon-badge {{
        font-size: 0.7em;
        font-weight: 800;
        padding: 2px 8px;
        border-radius: 4px;
        background: rgba(34, 211, 238, 0.15);
        color: #22d3ee;
        border: 1px solid #22d3ee;
    }}
    .neon-row {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 10px;
        margin-bottom: 8px;
    }}
    .neon-box {{
        flex: 1;
        background: #0f0f1a;
        border-radius: 8px;
        padding: 8px 10px;
        border-left: 3px solid #a3e635;
    }}
    .neon-box.hum {{ border-left-color: #e879f9; }}
    .neon-lbl {{ font-size: 0.68em; font-weight: 700; color: #94a3b8; }}
    .neon-val-t {{ font-size: 1.35em; font-weight: 900; color: #a3e635; text-shadow: 0 0 8px rgba(163, 230, 53, 0.45); }}
    .neon-val-h {{ font-size: 1.35em; font-weight: 900; color: #e879f9; text-shadow: 0 0 8px rgba(232, 121, 249, 0.45); }}
    .neon-foot {{
        display: flex;
        justify-content: space-between;
        font-size: 0.7em;
        color: #64748b;
        border-top: 1px solid #1e1e2e;
        padding-top: 6px;
    }}

    /* 狀態高對比變化 */
    .neon-yellow {{
        border-color: #facc15;
        box-shadow: 0 0 16px rgba(250, 204, 21, 0.35), inset 0 0 12px rgba(250, 204, 21, 0.12);
    }}
    .neon-yellow .neon-badge {{ color: #facc15; border-color: #facc15; background: rgba(250, 204, 21, 0.15); }}
    .neon-yellow .neon-val-t {{ color: #facc15; text-shadow: 0 0 10px rgba(250, 204, 21, 0.5); }}

    .neon-red {{
        border-color: #ff2a85;
        box-shadow: 0 0 20px rgba(255, 42, 133, 0.55), inset 0 0 14px rgba(255, 42, 133, 0.18);
    }}
    .neon-red .neon-badge {{ color: #ff2a85; border-color: #ff2a85; background: rgba(255, 42, 133, 0.2); }}
    .neon-red .neon-val-t, .neon-red .neon-val-h {{ color: #ff2a85; text-shadow: 0 0 10px rgba(255, 42, 133, 0.6); }}

    .neon-offline {{ border-color: #475569; box-shadow: none; opacity: 0.7; }}
    .neon-offline .neon-badge {{ color: #94a3b8; border-color: #475569; background: transparent; }}
</style>
"""

# ------------------------------------------
# 既有風格 CSS
# ------------------------------------------
css_dark_warroom = f"""
<style>
    .stApp {{ background-color: #0b101b; color: #f8fafc; }}
    h1, h2, h3, h4, h5, h6 {{ color: #f8fafc !important; }}
    hr {{ border-color: #1e293b !important; }}
    {DARK_WIDGET_FIX}
    .war-card {{
        background: linear-gradient(160deg, #161f30 0%, #0f1623 100%);
        border: 1px solid #1e293b; border-top: 2px solid #2dd4bf; border-radius: 10px;
        padding: 15px 16px 12px 16px; margin-bottom: 14px;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.45); position: relative; overflow: hidden;
    }}
    .war-room-title {{ font-size: 1.25em; font-weight: 800; color: #ffffff; margin-bottom: 10px; letter-spacing: 0.4px; }}
    .war-body {{ display: flex; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 12px; }}
    .war-left {{ display: flex; flex-direction: column; gap: 6px; min-width: 125px; }}
    .war-line {{ font-size: 0.92em; color: #94a3b8; font-weight: 500; white-space: nowrap; }}
    .war-line b {{ color: #f8fafc; font-weight: 700; font-size: 1.05em; margin-left: 3px; }}
    .war-right {{ flex: 1; display: flex; justify-content: flex-end; align-items: center; height: 46px; }}
    .war-footer {{ display: flex; justify-content: space-between; font-size: 0.72em; color: #64748b; border-top: 1px solid rgba(255, 255, 255, 0.06); padding-top: 7px; }}
    .war-green {{ border-top-color: #2dd4bf; box-shadow: inset 0 12px 24px -12px rgba(45, 212, 191, 0.25), 0 6px 16px rgba(0, 0, 0, 0.4); }}
    .war-yellow {{ border-top-color: #f59e0b; background: linear-gradient(160deg, #241e16 0%, #0f1623 100%); }}
    .war-yellow .war-line b {{ color: #fbbf24; }}
    .war-red {{ border-top-color: #f43f5e; background: linear-gradient(160deg, #28151d 0%, #0f1623 100%); }}
    .war-red .war-line b {{ color: #fb7185; }}
    .war-offline {{ border-top-color: #475569; opacity: 0.7; }}
</style>
"""

css_clean_light = """
<style>
    .stApp { background-color: #f5f7f9; color: #1e293b; }
    h1, h2, h3 { color: #0f172a !important; }
    .clean-card { background-color: #ffffff; border: 1px solid #eef2f6; border-radius: 14px; padding: 16px 18px 13px 18px; margin-bottom: 14px; box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04); }
    .clean-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }
    .clean-room { font-size: 1.3em; font-weight: 800; color: #0f172a; letter-spacing: -0.3px; }
    .clean-badge { font-size: 0.75em; font-weight: 600; padding: 3px 10px; border-radius: 999px; }
    .clean-body { display: flex; justify-content: space-between; align-items: flex-end; gap: 8px; margin-bottom: 12px; }
    .clean-metric { display: flex; flex-direction: column; }
    .clean-label { font-size: 0.78em; color: #64748b; margin-bottom: 3px; font-weight: 500; }
    .clean-val { font-size: 1.45em; font-weight: 700; color: #0f172a; line-height: 1.1; letter-spacing: -0.5px; }
    .clean-trend { display: flex; align-items: center; justify-content: flex-end; min-width: 64px; height: 28px; }
    .clean-footer { display: flex; justify-content: space-between; font-size: 0.73em; color: #94a3b8; padding-top: 6px; }
    .clean-green .clean-badge { background-color: #dcfce7; color: #166534; }
    .clean-yellow { background-color: #fefce8; border-color: #fef08a; }
    .clean-yellow .clean-badge { background-color: #fef08a; color: #854d0e; }
    .clean-red { background-color: #fef2f2; border-color: #fecaca; }
    .clean-red .clean-badge { background-color: #fee2e2; color: #991b1b; }
    .clean-offline { background-color: #f8fafc; opacity: 0.75; }
    .clean-offline .clean-badge { background-color: #e2e8f0; color: #475569; }
</style>
"""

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

if style_choice == "未來 HUD 科技感": st.markdown(css_hud_scifi, unsafe_allow_html=True)
elif style_choice == "活潑彩色 Bento": st.markdown(css_bento_playful, unsafe_allow_html=True)
elif style_choice == "酷炫高對比霓虹": st.markdown(css_neon_highcontrast, unsafe_allow_html=True)
elif style_choice == "深色工業戰情室": st.markdown(css_dark_warroom, unsafe_allow_html=True)
elif style_choice == "清爽淺色卡片": st.markdown(css_clean_light, unsafe_allow_html=True)
elif style_choice == "經典簡約卡片": st.markdown(css_classic, unsafe_allow_html=True)
elif style_choice == "科技儀表板 (深色)": st.markdown(css_modern, unsafe_allow_html=True)
elif style_choice == "新擬態風格 (柔和)": st.markdown(css_neumorphism, unsafe_allow_html=True)
elif style_choice == "極簡進度條 (直觀)": st.markdown(css_minimal, unsafe_allow_html=True)
elif style_choice == "賽博龐克 (霓虹科幻)": st.markdown(css_cyberpunk, unsafe_allow_html=True)
elif style_choice == "玻璃擬物 (液體波紋)": st.markdown(css_glassmorphism, unsafe_allow_html=True)
elif style_choice == "極簡光環 (脈動警報)": st.markdown(css_ringpulse, unsafe_allow_html=True)

# ==========================================
# 3. 資料獲取與歷史走勢抽取
# ==========================================
SHEET_ID = "17msOHAvXZ9iND5fMJVUd7n3C_TFXD-uTFH4rvVLwJ7k".strip()
GID = "0"
CSV_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&gid={GID}&tq=SELECT%20*%20ORDER%20BY%20A%20DESC%20LIMIT%20200"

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

        data_dict = {}
        for chamber_id, group in df.groupby('Chamber', sort=False):
            latest_row = group.iloc[0]
            temp_series = pd.to_numeric(group['溫度'], errors='coerce').dropna().head(10).tolist()[::-1]
            data_dict[chamber_id] = {
                "temp": latest_row['溫度'],
                "humi": latest_row['濕度'],
                "time": latest_row['更新時間'],
                "type": latest_row['機型'],
                "ip": latest_row['IP'],
                "history": temp_series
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

def build_sparkline_svg(values, stroke_color, uid, width=105, height=40):
    if not values or len(values) < 2:
        return (
            f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
            f'<line x1="4" y1="{height//2}" x2="{width-4}" y2="{height//2}" '
            f'stroke="{stroke_color}" stroke-width="2.5" stroke-linecap="round" opacity="0.7"/>'
            f'</svg>'
        )

    vmin, vmax = min(values), max(values)
    span = (vmax - vmin) if (vmax - vmin) > 0.05 else 1.0
    pad_x, pad_y = 4, 6
    usable_w = width - pad_x * 2
    usable_h = height - pad_y * 2

    pts = []
    n = len(values)
    for idx, val in enumerate(values):
        x = pad_x + (idx / (n - 1)) * usable_w
        norm = (val - vmin) / span if (vmax - vmin) > 0.05 else 0.5
        y = pad_y + (1.0 - norm) * usable_h
        pts.append((round(x, 1), round(y, 1)))

    poly_str = " ".join(f"{x},{y}" for x, y in pts)
    area_str = f"{pts[0][0]},{height} " + poly_str + f" {pts[-1][0]},{height}"
    grad_id = f"grad_{uid}"

    return (
        f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" style="overflow:visible;">'
        f'<defs><linearGradient id="{grad_id}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{stroke_color}" stop-opacity="0.32"/>'
        f'<stop offset="100%" stop-color="{stroke_color}" stop-opacity="0.0"/>'
        f'</linearGradient></defs>'
        f'<polygon points="{area_str}" fill="url(#{grad_id})"/>'
        f'<polyline fill="none" stroke="{stroke_color}" stroke-width="2.2" '
        f'stroke-linecap="round" stroke-linejoin="round" points="{poly_str}"/>'
        f'</svg>'
    )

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
    history = room_data.get('history', [])

    temp_disp = f"{float(temp):.1f}°C" if temp != "---" and not pd.isna(temp) else "--"
    humi_disp = f"{float(humi):.1f}%" if humi != "---" and not pd.isna(humi) else "--"
    m_type = "---" if pd.isna(m_type_raw) or str(m_type_raw).strip() == "" else str(m_type_raw).strip()
    ip_addr = "---" if pd.isna(ip_raw) or str(ip_raw).strip() == "" else str(ip_raw).strip()

    status = get_status_color(temp, humi)
    time_disp = str(time_raw).split(" ")[-1] if " " in str(time_raw) else time_raw

    temp_pct = min((float(temp) / 40.0) * 100, 100) if temp != "---" and not pd.isna(temp) else 0
    humi_pct = min((float(humi) / 100.0) * 100, 100) if humi != "---" and not pd.isna(humi) else 0

    meta_info = f"{m_type} · {ip_addr}"

    # 1. 未來 HUD 科技感
    if style_choice == "未來 HUD 科技感":
        tag_map = {"green": "ONLINE · SAFE", "yellow": "WARN · DRIFT", "red": "ALERT · HIGH", "offline": "OFFLINE"}
        t_segs = build_hud_segments(temp_pct)
        h_segs = build_hud_segments(humi_pct)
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

    # 2. 活潑彩色 Bento 格
    elif style_choice == "活潑彩色 Bento":
        pill_map = {"green": "舒適正常 ✨", "yellow": "留意微調 ⚡", "red": "溫度偏高 🚨", "offline": "離線中 💤"}
        return (
            f'<div class="bento-card bento-{status}">'
            f'<div class="bento-banner"><span>{chamber_id}</span><span class="bento-pill">{pill_map.get(status, "離線中")}</span></div>'
            f'<div class="bento-body">'
            f'<div class="bento-item"><div class="bento-lbl">☀️ 溫度</div><div class="bento-val bento-val-t">{temp_disp}</div></div>'
            f'<div class="bento-item"><div class="bento-lbl">💧 濕度</div><div class="bento-val bento-val-h">{humi_disp}</div></div>'
            f'</div>'
            f'<div class="bento-foot"><span>{meta_info}</span><span>{time_disp}</span></div>'
            f'</div>'
        )

    # 3. 酷炫高對比霓虹風
    elif style_choice == "酷炫高對比霓虹":
        badge_map = {"green": "STABLE", "yellow": "WARNING", "red": "CRITICAL", "offline": "NO SIGNAL"}
        return (
            f'<div class="neon-card neon-{status}">'
            f'<div class="neon-head"><span class="neon-room">{chamber_id}</span><span class="neon-badge">{badge_map.get(status, "OFFLINE")}</span></div>'
            f'<div class="neon-row">'
            f'<div class="neon-box"><div class="neon-lbl">TEMPERATURE</div><div class="neon-val-t">{temp_disp}</div></div>'
            f'<div class="neon-box hum"><div class="neon-lbl">HUMIDITY</div><div class="neon-val-h">{humi_disp}</div></div>'
            f'</div>'
            f'<div class="neon-foot"><span>{meta_info}</span><span>{time_disp}</span></div>'
            f'</div>'
        )

    elif style_choice == "深色工業戰情室":
        stroke_map = {"green": "#2dd4bf", "yellow": "#f59e0b", "red": "#f43f5e", "offline": "#64748b"}
        svg_chart = build_sparkline_svg(history, stroke_map.get(status, "#2dd4bf"), f"war_{chamber_id}", width=105, height=42)
        return (
            f'<div class="war-card war-{status}">'
            f'<div class="war-room-title">{chamber_id}</div>'
            f'<div class="war-body">'
            f'<div class="war-left"><div class="war-line">Temp: <b>{temp_disp}</b></div><div class="war-line">Humidity: <b>{humi_disp}</b></div></div>'
            f'<div class="war-right">{svg_chart}</div>'
            f'</div>'
            f'<div class="war-footer"><span>{meta_info}</span><span>{time_disp}</span></div>'
            f'</div>'
        )

    elif style_choice == "清爽淺色卡片":
        badge_map = {"green": "Normal", "yellow": "Attention Required", "red": "Alarm", "offline": "Offline"}
        stroke_map = {"green": "#10b981", "yellow": "#d97706", "red": "#dc2626", "offline": "#94a3b8"}
        svg_mini = build_sparkline_svg(history, stroke_map.get(status, "#10b981"), f"clean_{chamber_id}", width=62, height=26)
        return (
            f'<div class="clean-card clean-{status}">'
            f'<div class="clean-header"><span class="clean-room">{chamber_id}</span><span class="clean-badge">{badge_map.get(status, "Offline")}</span></div>'
            f'<div class="clean-body">'
            f'<div class="clean-metric"><div class="clean-label">Temp</div><div class="clean-val">{temp_disp}</div></div>'
            f'<div class="clean-metric"><div class="clean-label">Humidity</div><div class="clean-val">{humi_disp}</div></div>'
            f'<div class="clean-trend">{svg_mini}</div>'
            f'</div>'
            f'<div class="clean-footer"><span>IP: {ip_addr}</span><span>Updated: {time_disp}</span></div>'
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
