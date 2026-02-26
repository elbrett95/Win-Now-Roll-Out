import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import numpy as np
from datetime import datetime, date
import os

st.set_page_config(page_title="Win Now Dashboard", layout="wide", initial_sidebar_state="collapsed")

# ============================================================
# STYLING
# ============================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
    .stApp { background: #F5F5F5; font-family: 'Inter', sans-serif; }
    .block-container { padding-top: 0 !important; padding-bottom: 0 !important; }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .main-header {
        background: linear-gradient(135deg, #0D1B2A 0%, #1E3A5F 50%, #2C5282 100%);
        padding: 12px 28px 10px; border-radius: 0 0 12px 12px; margin: -1rem -1rem 0.5rem -1rem;
    }
    .header-top { display: flex; justify-content: space-between; align-items: flex-start; }
    .header-left { flex: 1; }
    .header-right { display: flex; align-items: center; gap: 16px; flex-shrink: 0; }
    .header-title { font-size: 28px; font-weight: 900; color: white; margin: 2px 0; }
    .header-title .date-part { color: white; }
    .header-title .day-count { font-size: 16px; font-weight: 500; color: rgba(255,255,255,0.6); }
    .header-sub { font-size: 11px; color: rgba(255,255,255,0.5); }
    .winning-label { font-size: 10px; font-weight: 700; color: #D97706; letter-spacing: 2px; }
    .live-badge { background: #22C55E; color: white; font-size: 9px; font-weight: 700;
                  padding: 2px 8px; border-radius: 3px; letter-spacing: 1px; margin-left: 8px; }
    .tier-badge { background: white; color: #333; font-size: 10px; font-weight: 600;
                  padding: 3px 10px; border-radius: 4px; white-space: nowrap; }
    .rag-summary { color: white; font-size: 12px; white-space: nowrap; }
    .rag-summary strong { font-weight: 800; }
    .rag-legend {
        background: #EAEAEA; border-radius: 6px; padding: 6px 20px; margin-bottom: 8px;
        display: flex; align-items: center; gap: 24px; font-size: 11px; font-weight: 600; color: #555;
    }
    .rag-legend-label { font-weight: 700; color: #333; text-transform: uppercase; letter-spacing: 1px; font-size: 10px; }
    .progress-section {
        display: flex; gap: 16px; margin-bottom: 8px;
    }
    .progress-card {
        flex: 1; background: white; border: 1px solid #E0E0E0; border-radius: 8px; padding: 10px 16px;
    }
    .progress-title { font-size: 13px; font-weight: 700; color: #1A1A1A; }
    .progress-sub { font-size: 11px; color: #888; }
    .pace-label { float: right; font-size: 11px; font-weight: 600; }
    .pace-behind { color: #EF4444; }
    .progress-bar-bg { background: #E8E8E8; border-radius: 4px; height: 10px; margin: 6px 0 4px; position: relative; }
    .progress-bar-fill { border-radius: 4px; height: 10px; position: absolute; top: 0; left: 0; }
    .progress-ticks { display: flex; justify-content: space-between; font-size: 9px; color: #999; }
    .progress-legend { font-size: 9px; color: #888; margin-top: 2px; }
    .progress-legend span { margin-right: 12px; }
    .metric-card {
        background: white; border-radius: 8px; padding: 12px 16px;
        border: 1px solid #E0E0E0;
    }
    .card-title { font-size: 14px; font-weight: 700; color: #1A1A1A; }
    .card-subtitle { font-size: 10px; color: #999; }
    .big-number { font-size: 42px; font-weight: 900; line-height: 1; text-align: center; }
    .big-number.green { color: #16A34A; }
    .big-number.red { color: #EF4444; }
    .big-number.amber { color: #F59E0B; }
    .variance-num { font-size: 32px; font-weight: 800; text-align: center; }
    .variance-num.red { color: #EF4444; }
    .variance-num.green { color: #16A34A; }
    .label-sm { font-size: 10px; color: #999; font-weight: 700; text-align: center;
                text-transform: uppercase; letter-spacing: 1px; }
    .detail-sm { font-size: 10px; color: #666; text-align: center; }
    .card-footer {
        font-size: 10px; color: #999; border-top: 1px solid #F0F0F0;
        padding-top: 6px; margin-top: 8px;
        display: flex; justify-content: space-between;
    }
    .rag-dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }
    .rag-green { background: #22C55E; }
    .rag-amber { background: #F59E0B; }
    .rag-red { background: #EF4444; }
    .section-divider {
        font-size: 11px; font-weight: 700; color: #666; text-transform: uppercase;
        letter-spacing: 2px; margin: 10px 0 6px;
        border-bottom: 1px solid #DDD; padding-bottom: 4px;
    }
    .fav-label { font-size: 11px; font-weight: 700; text-align: center; }
    .fav-label.unfavorable { color: #EF4444; }
    .fav-label.favorable { color: #16A34A; }
    div[data-testid="stHorizontalBlock"] { gap: 10px; }
    .stMarkdown { line-height: 1.3; }
    div[data-testid="stFileUploader"] { margin-bottom: 0 !important; margin-top: -4px !important; }
    div[data-testid="stFileUploader"] section { padding: 0 !important; }
    div[data-testid="stFileUploader"] label { display: none !important; }
    div[data-testid="stPlotlyChart"] { margin-top: -6px !important; margin-bottom: -6px !important; }
    .row-widget { margin-bottom: 0 !important; }
    .supply-chain-btn {
        background: #2C5282; color: white; border: none; border-radius: 4px;
        padding: 4px 16px; font-size: 11px; font-weight: 600; width: 100%;
        text-align: center; margin-top: 4px;
    }
    .bar-scale { display: flex; justify-content: space-between; font-size: 8px; color: #999; margin-top: 2px; }
</style>
""", unsafe_allow_html=True)

# ============================================================
# DATA LOADING
# ============================================================

def load_data(file):
    """Read the Daily Data tab from the Excel template."""
    df = pd.read_excel(file, sheet_name='Daily Data', header=None)
    header_row = None
    for i, row in df.iterrows():
        if str(row.iloc[0]).strip() == 'Metric':
            header_row = i
            break
    if header_row is None:
        st.error("Could not find 'Metric' header row in Daily Data tab.")
        return None, []
    dates = []
    for col_idx in range(1, len(df.columns)):
        val = df.iloc[header_row, col_idx]
        if pd.notna(val) and str(val).strip():
            dates.append(str(val).strip())
    data = {}
    for i in range(header_row + 1, len(df)):
        metric = df.iloc[i, 0]
        if pd.isna(metric) or str(metric).strip() == '':
            continue
        metric = str(metric).strip()
        if any(metric.startswith(c) for c in ['\U0001f6e1','\U0001f4e6','\U0001f4b0','\U0001f527','\U0001f477','\U0001f3ed','\u26a1','\U0001f4ca']):
            continue
        values = []
        for col_idx in range(1, min(1 + len(dates), len(df.columns))):
            val = df.iloc[i, col_idx]
            if pd.isna(val) or str(val).strip() in ['', '-', 'N/A']:
                values.append(None)
            else:
                try:
                    values.append(float(val))
                except (ValueError, TypeError):
                    values.append(str(val))
        data[metric] = values
    return data, dates


def get_sample_data():
    """Return sample data for demo purposes."""
    dates = [f'Feb {d:02d}' for d in range(1, 29)]
    np.random.seed(42)
    n = len(dates)
    data = {
        'Near Miss Count': [np.random.choice([0,0,0,1,1,2]) for _ in range(n)],
        'Recordable Incidents': [0]*25 + [0, 1, 0],
        'Actual Orders (cumulative MTD)': [int(50 + i*48 + np.random.randint(-10,10)) for i in range(n)],
        'Budget Orders (monthly target)': [1350]*n,
        'Actual Revenue MTD ($)': [int(100000 + i*155000 + np.random.randint(-20000,20000)) for i in range(n)],
        'Budget Revenue (monthly target) ($)': [4400000]*n,
        'Current Inventory Value ($)': [int(4200000 + np.random.randint(-50000,80000)) for _ in range(n)],
        'Planned Inventory Build ($)': [100000]*n,
        'Actual Material Cost ($)': [int(1480000 + np.random.randint(-30000,30000)) for _ in range(n)],
        'Standard Material Cost ($)': [1500000]*n,
        'Price Variance ($)': [int(np.random.randint(-25000, 5000)) for _ in range(n)],
        'Usage Variance ($)': [int(np.random.randint(-20000, 10000)) for _ in range(n)],
        'Actual Labor Cost ($)': [int(700000 + np.random.randint(-20000,30000)) for _ in range(n)],
        'Standard Labor Cost ($)': [650000]*n,
        'Overtime Hours': [int(140 + np.random.randint(-40,60)) for _ in range(n)],
        'Rate Variance ($)': [int(np.random.randint(-35000, -5000)) for _ in range(n)],
        'Efficiency Variance ($)': [int(np.random.randint(-35000, -5000)) for _ in range(n)],
        'Actual Fixed OH Spend ($)': [int(425000 + np.random.randint(-5000,8000)) for _ in range(n)],
        'Fixed OH Absorbed ($)': [int(390000 + np.random.randint(-10000,15000)) for _ in range(n)],
        'Actual Variable OH Spend ($)': [int(290000 + np.random.randint(-8000,12000)) for _ in range(n)],
        'Variable OH Absorbed ($)': [int(275000 + np.random.randint(-10000,10000)) for _ in range(n)],
    }
    return data, dates


def safe_get(data, key, idx, default=0):
    vals = data.get(key, [])
    if idx < len(vals) and vals[idx] is not None:
        try:
            return float(vals[idx])
        except (ValueError, TypeError):
            return default
    return default

# ============================================================
# RAG LOGIC
# ============================================================

def rag_safety(near_miss, recordable):
    if recordable > 0 or near_miss >= 3: return 'red'
    if near_miss >= 1: return 'amber'
    return 'green'

def rag_pct(pct):
    if pct >= 95: return 'green'
    if pct >= 80: return 'amber'
    return 'red'

def rag_inventory(var_val, plan_val):
    if plan_val == 0: return 'green'
    pct = abs(var_val) / plan_val * 100
    if pct <= 5: return 'green'
    if pct <= 20: return 'amber'
    return 'red'

def rag_variance(total_var, std_cost):
    if std_cost == 0: return 'green'
    pct = abs(total_var) / std_cost * 100
    if pct <= 2: return 'green'
    if pct <= 5: return 'amber'
    return 'red'

def rag_absorption(pct):
    if pct >= 95: return 'green'
    if pct >= 80: return 'amber'
    return 'red'

def rag_dot_html(status):
    return f'<span class="rag-dot rag-{status}" style="float:right;margin-top:2px;"></span>'

def fmt_dollar(val):
    if val >= 0: return f'+${val:,.0f}'
    return f'-${abs(val):,.0f}'

def fmt_dollar_k(val):
    if abs(val) >= 1000000:
        if val >= 0: return f'+${val/1000000:.1f}M'
        return f'-${abs(val)/1000000:.1f}M'
    if val >= 0: return f'+${val/1000:.0f}K'
    return f'-${abs(val)/1000:.0f}K'

# ============================================================
# CHART HELPERS
# ============================================================

def diverging_bar_chart(value, max_range):
    color = '#EF4444' if value < 0 else '#F59E0B'
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=[''], x=[value], orientation='h',
        marker_color=color, width=0.5,
    ))
    fig.update_layout(
        height=36, margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(range=[-max_range, max_range], showgrid=False, showticklabels=False, zeroline=True,
                   zerolinecolor='#999', zerolinewidth=1),
        yaxis=dict(showticklabels=False),
        showlegend=False,
    )
    return fig

def sales_bar_chart(actual, budget):
    """Horizontal stacked bar showing actual vs budget."""
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=[''], x=[actual], orientation='h', name='Actual',
        marker_color='#F59E0B', width=0.5,
    ))
    fig.add_trace(go.Bar(
        y=[''], x=[budget - actual] if budget > actual else [0], orientation='h', name='Remaining',
        marker_color='#E0E0E0', width=0.5,
    ))
    fig.update_layout(
        barmode='stack', height=30, margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False, showticklabels=False, range=[0, budget * 1.1]),
        yaxis=dict(showticklabels=False),
        showlegend=False,
    )
    return fig

def inventory_bar_chart(value, max_range):
    """Diverging bar for inventory with colored segments."""
    color = '#16A34A' if value >= 0 else '#EF4444'
    fig = go.Figure()
    # Background reference area
    fig.add_shape(type="rect", x0=-max_range, x1=0, y0=-0.3, y1=0.3,
                  fillcolor="rgba(239,68,68,0.1)", line_width=0)
    fig.add_shape(type="rect", x0=0, x1=max_range, y0=-0.3, y1=0.3,
                  fillcolor="rgba(22,163,74,0.1)", line_width=0)
    fig.add_trace(go.Bar(
        y=[''], x=[value], orientation='h',
        marker_color=color, width=0.4,
    ))
    fig.update_layout(
        height=30, margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(range=[-max_range, max_range], showgrid=False, showticklabels=False,
                   zeroline=True, zerolinecolor='#999', zerolinewidth=1),
        yaxis=dict(showticklabels=False),
        showlegend=False,
    )
    return fig

def gauge_chart(value, min_val, max_val):
    fig = go.Figure(go.Indicator(
        mode="gauge",
        value=value,
        gauge=dict(
            axis=dict(range=[min_val, max_val], tickwidth=0, tickcolor="white", showticklabels=False),
            bar=dict(color="#333", thickness=0.15),
            bgcolor="white",
            steps=[
                dict(range=[min_val, min_val + (max_val-min_val)*0.33], color="#EF4444"),
                dict(range=[min_val + (max_val-min_val)*0.33, min_val + (max_val-min_val)*0.66], color="#F59E0B"),
                dict(range=[min_val + (max_val-min_val)*0.66, max_val], color="#22C55E"),
            ],
            threshold=dict(line=dict(color="#333", width=3), thickness=0.8, value=value),
        ),
    ))
    fig.update_layout(
        height=90, margin=dict(l=15, r=15, t=6, b=0),
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(size=9),
    )
    return fig

# ============================================================
# MAIN APP
# ============================================================

# Current date info
today = date.today()
day_of_month = today.day
days_in_month = 28 if today.month == 2 else 30
month_name = today.strftime('%B %Y')
fy_month = today.month  # simplified

# --- HEADER ---
h_left, h_right = st.columns([8, 2])
with h_right:
    uploaded_file = st.file_uploader("Upload Excel", type=['xlsx'], label_visibility="collapsed")

# Load data
if uploaded_file:
    data, dates = load_data(uploaded_file)
    if data is None:
        st.stop()
else:
    data, dates = get_sample_data()

if not dates:
    st.warning("No date columns found in the data.")
    st.stop()

# Date selector (hidden in a small column)
selected_idx = len(dates) - 1
i = selected_idx

# ---- Pull values for selected date ----
near_miss = safe_get(data, 'Near Miss Count', i)
recordable = safe_get(data, 'Recordable Incidents', i)
act_orders = safe_get(data, 'Actual Orders (cumulative MTD)', i)
bud_orders = safe_get(data, 'Budget Orders (monthly target)', i)
act_rev = safe_get(data, 'Actual Revenue MTD ($)', i)
bud_rev = safe_get(data, 'Budget Revenue (monthly target) ($)', i)
inv_val = safe_get(data, 'Current Inventory Value ($)', i)
inv_plan = safe_get(data, 'Planned Inventory Build ($)', i)
mat_act = safe_get(data, 'Actual Material Cost ($)', i)
mat_std = safe_get(data, 'Standard Material Cost ($)', i)
mat_price = safe_get(data, 'Price Variance ($)', i)
mat_usage = safe_get(data, 'Usage Variance ($)', i)
lab_act = safe_get(data, 'Actual Labor Cost ($)', i)
lab_std = safe_get(data, 'Standard Labor Cost ($)', i)
ot_hours = safe_get(data, 'Overtime Hours', i)
lab_rate = safe_get(data, 'Rate Variance ($)', i)
lab_eff = safe_get(data, 'Efficiency Variance ($)', i)
foh_act = safe_get(data, 'Actual Fixed OH Spend ($)', i)
foh_abs = safe_get(data, 'Fixed OH Absorbed ($)', i)
voh_act = safe_get(data, 'Actual Variable OH Spend ($)', i)
voh_abs = safe_get(data, 'Variable OH Absorbed ($)', i)

# ---- Calculations ----
orders_var = act_orders - bud_orders
orders_pct = (act_orders / bud_orders * 100) if bud_orders else 0
sales_var = act_rev - bud_rev
sales_pct = (act_rev / bud_rev * 100) if bud_rev else 0
inv_build = inv_val - safe_get(data, 'Current Inventory Value ($)', 0) if i > 0 else 0
inv_var = inv_build - inv_plan
mat_total = mat_price + mat_usage
lab_total = lab_rate + lab_eff
foh_var = foh_abs - foh_act
foh_abs_pct = (foh_abs / foh_act * 100) if foh_act else 0
voh_var = voh_abs - voh_act
voh_abs_pct = (voh_abs / voh_act * 100) if voh_act else 0
total_var = mat_total + lab_total + foh_var + voh_var

# ---- RAG statuses ----
r_safety = rag_safety(near_miss, recordable)
r_orders = rag_pct(orders_pct)
r_sales = rag_pct(sales_pct)
r_inv = rag_inventory(inv_var, inv_plan)
r_mat = rag_variance(mat_total, mat_std)
r_lab = rag_variance(lab_total, lab_std)
r_foh = rag_absorption(foh_abs_pct)
r_voh = rag_absorption(voh_abs_pct)
r_total = rag_variance(total_var, mat_std + lab_std)

all_rags = [r_safety, r_orders, r_sales, r_inv, r_mat, r_lab, r_foh, r_voh, r_total]
red_c = all_rags.count('red')
amber_c = all_rags.count('amber')
green_c = all_rags.count('green')

# Calendar vs performance pace
cal_pct = (day_of_month / days_in_month) * 100
perf_day = max(1, round(day_of_month * (orders_pct / 100))) if orders_pct > 0 else day_of_month
perf_pct = min((perf_day / days_in_month) * 100, 100)
gap_days = day_of_month - perf_day

# Header HTML
st.markdown(f"""
<div class="main-header">
    <div class="header-top">
        <div class="header-left">
            <span class="winning-label">WINNING THE DAY</span>
            <span class="live-badge">LIVE</span>
            <div class="header-title">
                Site Operations Dashboard &mdash; {today.strftime('%b %d, %Y')}
                <span class="day-count">(Day {day_of_month}/{days_in_month})</span>
            </div>
            <div class="header-sub">Winning the hour &middot; Winning the shift &middot; Winning the day</div>
        </div>
        <div class="header-right">
            <span class="tier-badge">TIER 2</span>
            <span style="color:rgba(255,255,255,0.6);font-size:11px;">Daily 8:30 Stand-Up</span>
            <div class="rag-summary">
                <span class="rag-dot rag-red"></span> <strong>{red_c}</strong> Red &nbsp;
                <span class="rag-dot rag-amber"></span> <strong>{amber_c}</strong> Amber &nbsp;
                <span class="rag-dot rag-green"></span> <strong>{green_c}</strong> Green
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# RAG Legend
st.markdown(f"""
<div class="rag-legend">
    <span class="rag-legend-label">RAG STATUS:</span>
    <span><span class="rag-dot rag-green"></span> Green &ge; 95% of target</span>
    <span><span class="rag-dot rag-amber"></span> Amber 80 &ndash; 94% of target</span>
    <span><span class="rag-dot rag-red"></span> Red &lt; 80% of target</span>
</div>
""", unsafe_allow_html=True)

# Progress bars
fy_month_num = today.month
fy_perf = max(0.5, fy_month_num * (orders_pct / 100) / 12 * 100) if orders_pct > 0 else (fy_month_num / 12 * 100)
fy_gap = round(fy_month_num - fy_month_num * (orders_pct / 100), 1) if orders_pct < 100 else 0

st.markdown(f"""
<div class="progress-section">
    <div class="progress-card">
        <span class="progress-title">{today.strftime('%B %Y')}</span>
        <span class="progress-sub" style="margin-left:8px;">Day {day_of_month} / {days_in_month}</span>
        <span class="pace-label pace-behind">{gap_days} days behind pace</span>
        <div class="progress-bar-bg">
            <div class="progress-bar-fill" style="width:{cal_pct:.0f}%;background:#3B82F6;"></div>
            <div class="progress-bar-fill" style="width:{perf_pct:.0f}%;background:#8B5CF6;opacity:0.7;"></div>
        </div>
        <div class="progress-ticks">
            <span>Feb 1</span><span>Wk 1</span><span>Wk 2</span><span>Wk 3</span><span>Feb {days_in_month}</span>
        </div>
        <div class="progress-legend">
            <span>&mdash; Calendar: Day {day_of_month}</span>
            <span style="color:#8B5CF6;">&mdash; Performance: Day {perf_day}</span>
            <span style="color:#F59E0B;">== Gap: {gap_days} days</span>
        </div>
    </div>
    <div class="progress-card">
        <span class="progress-title">FY {today.year}</span>
        <span class="progress-sub" style="margin-left:8px;">Month {fy_month_num} / 12</span>
        <span class="pace-label pace-behind">{fy_gap:.1f} months behind pace</span>
        <div class="progress-bar-bg">
            <div class="progress-bar-fill" style="width:{fy_month_num/12*100:.0f}%;background:#8B5CF6;"></div>
        </div>
        <div class="progress-ticks">
            <span>Jan</span><span>Feb</span><span>Mar</span><span>Apr</span><span>May</span><span>Jun</span>
            <span>Jul</span><span>Aug</span><span>Sep</span><span>Oct</span><span>Nov</span><span>Dec</span>
        </div>
        <div class="progress-legend">
            <span>&mdash; Calendar: Month {fy_month_num}</span>
            <span style="color:#8B5CF6;">&mdash; Performance: Month {fy_month_num * orders_pct / 100:.1f}</span>
            <span style="color:#F59E0B;">== Gap: {fy_gap:.1f} mo</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================================
# STANDARD METRICS
# ============================================================
st.markdown('<div class="section-divider">Standard Metrics</div>', unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

with c1:
    nm_color = 'amber' if near_miss >= 1 else 'green'
    rec_color = 'red' if recordable > 0 else 'green'
    st.markdown(f"""
    <div class="metric-card">
        <div class="card-title">Safety {rag_dot_html(r_safety)}</div>
        <div style="display:flex;justify-content:center;align-items:center;gap:20px;padding:16px 0 10px;">
            <div style="text-align:center;">
                <div class="big-number {nm_color}">{int(near_miss)}</div>
                <div class="label-sm">Near Miss</div>
            </div>
            <div style="width:1px;height:40px;background:#E0E0E0;"></div>
            <div style="text-align:center;">
                <div class="big-number {rec_color}">{int(recordable)}</div>
                <div class="label-sm">Recordable</div>
            </div>
        </div>
        <div class="card-footer"><span>EHS Lead</span><span>Daily</span></div>
    </div>""", unsafe_allow_html=True)

with c2:
    var_color = 'green' if orders_var >= 0 else 'red'
    st.markdown(f"""
    <div class="metric-card" style="border-radius:8px 8px 0 0;border-bottom:0;padding-bottom:0;">
        <div class="card-title">Orders vs. Budget {rag_dot_html(r_orders)}</div>
        <div class="card-subtitle">Orders in System</div>
    </div>""", unsafe_allow_html=True)
    st.plotly_chart(gauge_chart(act_orders, bud_orders*0.6, bud_orders*1.1), use_container_width=True, config={'displayModeBar': False})
    st.markdown(f"""
    <div style="background:white;padding:0 14px 10px;border:1px solid #E0E0E0;border-top:0;border-radius:0 0 8px 8px;margin-top:-10px;">
        <div style="display:flex;justify-content:center;gap:6px;font-size:9px;color:#888;margin-bottom:2px;">
            <span>{bud_orders*0.6:,.0f}</span>
            <span style="flex:1;"></span>
            <span>VARIANCE TO BUDGET</span>
            <span style="flex:1;"></span>
            <span>{bud_orders*1.1:,.0f}</span>
        </div>
        <div class="variance-num {var_color}">{orders_var:+,.0f}</div>
        <div class="detail-sm">{dates[i]}: {act_orders:,.0f} orders</div>
        <div class="detail-sm">Budget: {bud_orders:,.0f}</div>
        <div class="card-footer"><span>Rob</span><span>Weekly</span></div>
    </div>""", unsafe_allow_html=True)

with c3:
    sv_color = 'green' if sales_var >= 0 else 'red'
    act_rev_m = act_rev / 1000000
    bud_rev_m = bud_rev / 1000000
    st.markdown(f"""
    <div class="metric-card" style="border-radius:8px 8px 0 0;border-bottom:0;padding-bottom:4px;">
        <div class="card-title">Sales {rag_dot_html(r_sales)}</div>
        <div class="card-subtitle">Shipped vs. Invoiced</div>
    </div>""", unsafe_allow_html=True)
    st.plotly_chart(sales_bar_chart(act_rev, bud_rev), use_container_width=True, config={'displayModeBar': False})
    st.markdown(f"""
    <div style="background:white;padding:0 14px 10px;border:1px solid #E0E0E0;border-top:0;border-radius:0 0 8px 8px;margin-top:-10px;">
        <div class="bar-scale"><span>${act_rev_m:.1f}M</span><span>${bud_rev_m:.1f}M</span></div>
        <div class="label-sm" style="margin-top:6px;">VARIANCE TO BUDGET</div>
        <div class="variance-num {sv_color}">{fmt_dollar_k(sales_var)}</div>
        <div class="detail-sm">{dates[i]}: ${act_rev:,.0f}</div>
        <div class="detail-sm">Budget: ${bud_rev:,.0f}</div>
        <div class="card-footer"><span>Rob</span><span>Weekly</span></div>
    </div>""", unsafe_allow_html=True)

with c4:
    iv_color = 'red' if inv_var > 0 else 'green'
    inv_range = max(abs(inv_var) * 1.5, 2000000)
    inv_range_k = inv_range / 1000
    st.markdown(f"""
    <div class="metric-card" style="border-radius:8px 8px 0 0;border-bottom:0;padding-bottom:4px;">
        <div class="card-title">Inventory {rag_dot_html(r_inv)}</div>
        <div class="card-subtitle">Value Increase vs. Demand</div>
    </div>""", unsafe_allow_html=True)
    st.plotly_chart(inventory_bar_chart(inv_var, inv_range), use_container_width=True, config={'displayModeBar': False})
    st.markdown(f"""
    <div style="background:white;padding:0 14px 10px;border:1px solid #E0E0E0;border-top:0;border-radius:0 0 8px 8px;margin-top:-10px;">
        <div class="bar-scale"><span>-${inv_range_k:,.0f}K</span><span>$0</span><span>+${inv_range_k:,.0f}K</span></div>
        <div class="label-sm" style="margin-top:6px;">OVER ANTICIPATED</div>
        <div class="variance-num {iv_color}">{fmt_dollar_k(inv_var)}</div>
        <div class="detail-sm">{dates[i]}: {fmt_dollar_k(inv_build)} increase</div>
        <div class="detail-sm">Anticipated: {fmt_dollar_k(inv_plan)}</div>
        <div style="margin-top:4px;"><div class="supply-chain-btn">Supply Chain</div></div>
        <div class="card-footer"><span></span><span>Weekly</span></div>
    </div>""", unsafe_allow_html=True)

# ============================================================
# VARIANCE DEEP DIVE
# ============================================================
st.markdown('<div class="section-divider">Variance Deep Dive &nbsp;&nbsp;<span style="font-weight:400;font-size:10px;letter-spacing:0;text-transform:none;">At Standard &middot; Based on Sales &middot; Target is $0 by definition</span></div>', unsafe_allow_html=True)
st.markdown('<span style="color:#EF4444;font-size:10px;font-weight:600;">&larr; Unfavorable</span>&nbsp;&nbsp;|&nbsp;&nbsp;<span style="color:#16A34A;font-size:10px;font-weight:600;">Favorable &rarr;</span>', unsafe_allow_html=True)

variances = [
    ('Material', mat_total, mat_std, r_mat, 'Finance / Procurement', 600000),
    ('Direct Labor', lab_total, lab_std, r_lab, 'Ops Lead / Finance', 300000),
    ('Fixed Overhead', foh_var, foh_act, r_foh, 'Plant Mgr / Finance', 300000),
    ('Variable Overhead', voh_var, voh_act, r_voh, 'Ops Lead / Finance', 200000),
    ('Total Variance', total_var, mat_std + lab_std, r_total, 'Plant Mgr', 1000000),
]

var_cols = st.columns(5)
for idx, (title, val, ref, rag, owner, scale) in enumerate(variances):
    with var_cols[idx]:
        fav_class = 'favorable' if val >= 0 else 'unfavorable'
        fav_text = 'Favorable' if val >= 0 else 'Unfavorable'
        v_color = 'green' if val >= 0 else 'red'
        max_range = scale
        scale_k = scale / 1000

        st.markdown(f"""
        <div class="metric-card" style="border-radius:8px 8px 0 0;border-bottom:0;padding-bottom:2px;">
            <div class="card-title" style="font-size:12px;">{title} {rag_dot_html(rag)}</div>
        </div>""", unsafe_allow_html=True)

        st.plotly_chart(diverging_bar_chart(val, max_range), use_container_width=True, config={'displayModeBar': False})

        st.markdown(f"""
        <div style="background:white;padding:0 12px 10px;border:1px solid #E0E0E0;border-top:0;border-radius:0 0 8px 8px;margin-top:-14px;">
            <div class="bar-scale"><span>-${scale_k:,.0f}K</span><span>$0</span><span>+${scale_k:,.0f}K</span></div>
            <div class="variance-num {v_color}" style="font-size:26px;margin-top:4px;">{fmt_dollar_k(val)}</div>
            <div class="fav-label {fav_class}">{fav_text}</div>
            <div class="card-footer"><span>{owner}</span><span>Monthly</span></div>
        </div>""", unsafe_allow_html=True)

# ============================================================
# FOOTER
# ============================================================
st.markdown('<div style="text-align:center;font-size:9px;color:#999;margin-top:6px;">DRAFT MOCKUP &mdash; Placeholder data &middot; A&amp;M Confidential</div>', unsafe_allow_html=True)
