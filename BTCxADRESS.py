import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# --- 1. MEMBUAT DATA RANDOM (Bagian PANDAS) ---
np.random.seed(42)
days = 180
dates = pd.date_range(end=pd.Timestamp.now(), periods=days, freq='D')

# Simulasi harga BTC
price_changes = np.random.randn(days).cumsum()
base_price = 60000
btc_price = base_price + price_changes * 150

# Simulasi alamat aktif
address_changes = np.random.randn(days).cumsum()
base_addresses = 500000
active_addresses = base_addresses + address_changes * 1000

# Simulasi volume
volume = np.random.randint(1_000_000_000, 5_000_000_000, size=days, dtype='int64')
spike_days = np.random.choice(days, 5, replace=False)
volume[spike_days] = volume[spike_days] * np.random.uniform(3, 6, size=5)

# Gabungkan ke DataFrame Pandas
df = pd.DataFrame(
    data={'BTC_Price': btc_price, 'Active_Addresses': active_addresses, 'Volume_USD': volume},
    index=dates
)
df.index.name = 'Date'

print("--- Data Sample Dibuat ---")
print(df.tail())
print("\n")


# --- 2. MEMBUAT GRAFIK "CANTIK" (Bagian PLOTLY) ---
fig = make_subplots(
    rows=2, cols=1,
    shared_xaxes=True,
    vertical_spacing=0.03,
    row_heights=[0.7, 0.3],
    specs=[[{"secondary_y": True}], [{"secondary_y": False}]]
)

# --- Grafik Baris 1: Harga (Area) dan Alamat (Garis Mulus) ---
fig.add_trace(go.Scatter(
    x=df.index,
    y=df['BTC_Price'],
    mode='lines',
    name='Harga BTC ($)',
    line=dict(color='#00BFFF', width=2.5),
    fill='tozeroy',
    fillcolor='rgba(0, 191, 255, 0.15)',
    line_shape='spline'
), row=1, col=1, secondary_y=False)

fig.add_trace(go.Scatter(
    x=df.index,
    y=df['Active_Addresses'],
    mode='lines',
    name='Alamat Aktif',
    line=dict(color='#FF00FF', width=1.5, dash='dot'),
    line_shape='spline'
), row=1, col=1, secondary_y=True)

# --- Grafik Baris 2: Volume ---
fig.add_trace(go.Bar(
    x=df.index,
    y=df['Volume_USD'],
    name='Volume (USD)',
    marker_color='rgba(220, 220, 220, 0.35)'
), row=2, col=1)


# --- 3. STYLING MINIMALIS ---
fig.update_layout(
    title_text='Analisis Pasar BTC: Harga, Aktivitas On-Chain, dan Volume',
    height=700,
    template='plotly_dark',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    hovermode='x unified',
    hoverlabel=dict(
        bgcolor="#1f2937",
        font_size=12,
        bordercolor="rgba(255, 255, 255, 0.2)"
    ),
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1,
        font=dict(color="#D3D3D3")
    ),
    margin=dict(l=40, r=40, t=80, b=40)
)

# ✅ PERBAIKAN: Ganti 'tickfont' dan 'titlefont' dengan 'tickfont' dan 'title_font'
fig.update_xaxes(
    showgrid=False,
    zeroline=False,
    showline=False,
    tickfont=dict(color='#adb5bd'),
    title_font=dict(color='#adb5bd')  # ✅ Perbaikan di sini
)

fig.update_yaxes(
    showgrid=False,
    zeroline=False,
    showline=False,
    tickfont=dict(color='#adb5bd'),
    title_font=dict(color='#adb5bd')  # ✅ Perbaikan di sini
)

# Memberi nama Sumbu Y
fig.update_yaxes(title_text="<b>Harga BTC ($)</b>", title_font=dict(color="#00BFFF"), row=1, col=1, secondary_y=False)
fig.update_yaxes(title_text="<b>Alamat Aktif</b>", title_font=dict(color="#FF00FF"), row=1, col=1, secondary_y=True, showticklabels=False)
fig.update_yaxes(title_text="<b>Volume</b>", title_font=dict(color="rgba(220, 220, 220, 0.35)"), row=2, col=1)

# Memberi nama Sumbu X
fig.update_xaxes(title_text="<b>Tanggal</b>", row=2, col=1)

fig.show()