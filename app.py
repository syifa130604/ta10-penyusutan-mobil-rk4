import json
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="DepreSim | Simulasi Penyusutan Mobil Bekas",
                   page_icon="📉", layout="wide")

# =====================================================================
# TAMPILAN (CSS)
# =====================================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
:root{
  --bg:#0B1020; --panel:#121A2E; --panel2:#0F1627; --line:rgba(148,163,184,.16);
  --txt:#E2E8F0; --mut:#94A3B8; --teal:#2DD4BF; --violet:#8B5CF6; --amber:#FBBF24; --rose:#FB7185; --blue:#60A5FA;
}
html, body, [class*="css"], button, input { font-family:'Plus Jakarta Sans', sans-serif !important; }
#MainMenu, footer { visibility:hidden; }
.stApp, [data-testid="stAppViewContainer"] {
  background:
    radial-gradient(900px 500px at 8% -10%, rgba(139,92,246,.18), transparent 60%),
    radial-gradient(900px 500px at 100% 0%, rgba(45,212,191,.14), transparent 60%),
    #0B1020 !important; }
[data-testid="stHeader"] { background:transparent !important; }
.block-container { padding-top:1.6rem; padding-bottom:3rem; max-width:1250px; }

/* teks */
.stApp [data-testid="stMarkdownContainer"] p, .stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stMarkdownContainer"] h1, .stApp [data-testid="stMarkdownContainer"] h2,
.stApp [data-testid="stMarkdownContainer"] h3, .stApp [data-testid="stMarkdownContainer"] h4,
.stApp [data-testid="stMarkdownContainer"] h5, .stApp [data-testid="stMarkdownContainer"] h6,
.stApp [data-testid="stWidgetLabel"], .stApp [data-testid="stWidgetLabel"] *,
.stApp [data-testid="stToggle"] * { color:var(--txt) !important; }
.stApp [data-testid="stCaptionContainer"], .stApp [data-testid="stCaptionContainer"] * { color:var(--mut) !important; }
.stApp hr { border-color:var(--line) !important; }

/* hero */
.hero { position:relative; overflow:hidden; border-radius:22px; padding:38px 42px; margin-bottom:22px;
  background:linear-gradient(135deg,#1B1450 0%,#14385E 52%,#0F6B66 100%);
  border:1px solid rgba(255,255,255,.12); box-shadow:0 20px 50px rgba(0,0,0,.45); }
.hero::before { content:""; position:absolute; inset:0; opacity:.5;
  background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);
  background-size:34px 34px; mask-image:linear-gradient(120deg,#000 0%,transparent 75%); }
.hero::after { content:""; position:absolute; width:380px; height:380px; right:-90px; top:-120px; border-radius:50%;
  background:radial-gradient(circle,rgba(45,212,191,.55),transparent 65%); filter:blur(8px); }
.hero > * { position:relative; z-index:1; }
.hero .tag { display:inline-block; font-size:11.5px; letter-spacing:.16em; font-weight:700;
  background:rgba(45,212,191,.14); border:1px solid rgba(45,212,191,.45); color:#99F6E4 !important;
  padding:5px 13px; border-radius:999px; margin-bottom:14px; }
.hero h1 { font-size:36px; font-weight:800; margin:0 0 10px 0; line-height:1.15; color:#fff !important;
  background:linear-gradient(90deg,#fff,#99F6E4); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }
.hero p { color:rgba(226,232,240,.88) !important; font-size:15px; margin:0; max-width:760px; line-height:1.65; }
.hero .eq { margin-top:18px; display:inline-block; font-family:'Courier New',monospace; color:#99F6E4 !important;
  background:rgba(2,6,23,.55); border:1px solid rgba(255,255,255,.14); padding:9px 18px; border-radius:12px; font-size:15px; }

/* kartu KPI */
.kpi { position:relative; background:linear-gradient(160deg,#16203A 0%,#101828 100%); border-radius:18px;
  padding:20px 22px; border:1px solid var(--line); height:100%; box-shadow:0 8px 24px rgba(0,0,0,.35); overflow:hidden; }
.kpi::before { content:""; position:absolute; left:0; right:0; top:0; height:3px; background:var(--c,#2DD4BF); box-shadow:0 0 18px var(--c,#2DD4BF); }
.kpi .lbl { font-size:11.5px; font-weight:700; color:var(--mut); text-transform:uppercase; letter-spacing:.09em; }
.kpi .val { font-size:32px; font-weight:800; color:#F8FAFC; margin-top:6px; line-height:1.1; }
.kpi .sub { font-size:12.5px; color:var(--mut); margin-top:7px; }
.kpi.accent{--c:#2DD4BF;} .kpi.blue{--c:#60A5FA;} .kpi.warn{--c:#FBBF24;} .kpi.rose{--c:#FB7185;}

/* kartu info */
.card { background:linear-gradient(160deg,#16203A 0%,#101828 100%); border-radius:18px; padding:22px 26px;
  border:1px solid var(--line); box-shadow:0 8px 24px rgba(0,0,0,.30); }
.card h4 { margin:0 0 10px 0; font-size:16px; font-weight:700; color:#F8FAFC !important; }
.card p, .card li { font-size:14px; color:#CBD5E1 !important; line-height:1.7; }
.card b { color:#F8FAFC; }
.note { background:rgba(45,212,191,.10); border-left:3px solid #2DD4BF; border-radius:10px;
  padding:12px 16px; font-size:13.5px; color:#99F6E4 !important; margin-top:12px; line-height:1.6; }
.warnbox { background:rgba(251,191,36,.10); border-left:3px solid #FBBF24; border-radius:10px;
  padding:12px 16px; font-size:13.5px; color:#FDE68A !important; margin-top:12px; line-height:1.6; }

/* tab */
.stTabs [data-baseweb="tab-list"] { gap:6px; background:var(--panel); padding:6px; border-radius:16px; border:1px solid var(--line); }
.stTabs [data-baseweb="tab"] { border-radius:11px; padding:10px 20px; font-weight:600; height:auto; color:var(--mut) !important; }
.stTabs [data-baseweb="tab"]:hover { color:#fff !important; background:rgba(255,255,255,.05); }
.stTabs [aria-selected="true"], .stTabs [aria-selected="true"] * {
  background:linear-gradient(90deg,#0F766E,#6D28D9) !important; color:#fff !important; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display:none; }

/* sidebar */
section[data-testid="stSidebar"], section[data-testid="stSidebar"] > div {
  background:linear-gradient(180deg,#0F1629 0%,#0B1020 100%) !important; }
section[data-testid="stSidebar"] { border-right:1px solid var(--line); }
.sb-title { font-size:12.5px; font-weight:800; letter-spacing:.16em; color:#2DD4BF !important; margin-bottom:4px; }

/* tombol */
.stButton button, .stDownloadButton button { background:linear-gradient(90deg,#0F766E,#6D28D9) !important;
  border:none !important; border-radius:11px !important; box-shadow:0 6px 18px rgba(45,212,191,.18); }
.stButton button *, .stDownloadButton button * { color:#fff !important; font-weight:600; }
.stButton button:hover, .stDownloadButton button:hover { filter:brightness(1.15); transform:translateY(-1px); }

/* slider */
div[data-baseweb="slider"] div[role="slider"] { background:#2DD4BF !important; box-shadow:0 0 0 4px rgba(45,212,191,.2) !important; }
div[data-testid="stSliderThumbValue"], div[data-testid="stThumbValue"] { color:#2DD4BF !important; font-weight:700; }

/* input, expander, tabel */
.stNumberInput input, .stNumberInput div[data-baseweb="input"], .stNumberInput div[data-baseweb="base-input"] {
  background:var(--panel2) !important; color:var(--txt) !important; }
.stNumberInput button { background:var(--panel) !important; }
.stNumberInput button * { color:var(--txt) !important; }
[data-testid="stExpander"] { background:var(--panel) !important; border:1px solid var(--line) !important; border-radius:14px !important; }
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary * { color:var(--txt) !important; }
div[data-testid="stDataFrame"] { border-radius:14px; overflow:hidden; border:1px solid var(--line); }
</style>
""", unsafe_allow_html=True)

# =====================================================================
# SOLVER (ditulis manual, tanpa scipy.integrate)
# =====================================================================
def model_decay(t, y, k):
    return [-k * y[0]]

def rk4_solver(f, y0, t0, t_end, h, args=()):
    n = int(round((t_end - t0) / h))
    t = np.zeros(n + 1)
    y = np.zeros((n + 1, len(y0)))
    t[0], y[0] = t0, y0
    for i in range(n):
        ti, yi = t[i], y[i]
        k1 = h * np.array(f(ti, yi, *args))
        k2 = h * np.array(f(ti + h / 2, yi + k1 / 2, *args))
        k3 = h * np.array(f(ti + h / 2, yi + k2 / 2, *args))
        k4 = h * np.array(f(ti + h, yi + k3, *args))
        y[i + 1] = yi + (k1 + 2 * k2 + 2 * k3 + k4) / 6
        t[i + 1] = ti + h
    return t, y

def euler_solver(f, y0, t0, t_end, h, args=()):
    n = int(round((t_end - t0) / h))
    t = np.zeros(n + 1)
    y = np.zeros((n + 1, len(y0)))
    t[0], y[0] = t0, y0
    for i in range(n):
        y[i + 1] = y[i] + h * np.array(f(t[i], y[i], *args))
        t[i + 1] = t[i] + h
    return t, y

def simulasi(k, V0, t_pts, h, solver=rk4_solver):
    t, y = solver(model_decay, [V0], 0, t_pts.max(), h, args=(k,))
    return y[np.round(t_pts / h).astype(int), 0]

def rmse(a, b):
    return float(np.sqrt(np.mean((np.asarray(a) - np.asarray(b)) ** 2)))

def kpi(label, value, sub="", kind="accent"):
    return f'<div class="kpi {kind}"><div class="lbl">{label}</div><div class="val">{value}</div><div class="sub">{sub}</div></div>'

# =====================================================================
# DATA
# =====================================================================
@st.cache_data
def muat():
    data = pd.read_csv("data_olahan.csv")
    with open("parameter_model.json") as f:
        par = json.load(f)
    return data, par

data, par = muat()
t_data = data["Usia"].values.astype(float)
V_data = data["V"].values
n_data = data["n"].values
andal = n_data >= 5
T_MAX = float(t_data.max())

# =====================================================================
# SIDEBAR
# =====================================================================
with st.sidebar:
    st.markdown('<div class="sb-title">PANEL KONTROL</div>', unsafe_allow_html=True)
    st.caption("Atur parameter model dan lihat hasilnya langsung.")

    if "k" not in st.session_state:
        st.session_state.k = float(par["k"])
    if "V0" not in st.session_state:
        st.session_state.V0 = float(par["V0"])

    h = st.select_slider("Ukuran langkah h (tahun)", options=[0.05, 0.1, 0.25, 0.5, 1.0], value=0.1)

    c_a, c_b = st.columns(2)
    if c_a.button("Cari k terbaik", width="stretch"):
        ks = np.arange(0.01, 0.50, 0.001)
        errs = [rmse(V_data, simulasi(kk, st.session_state.V0, t_data, h)) for kk in ks]
        st.session_state.k = float(round(ks[int(np.argmin(errs))], 3))
    if c_b.button("Reset", width="stretch"):
        st.session_state.k = float(par["k"])
        st.session_state.V0 = float(par["V0"])

    k = st.slider("k, laju penyusutan (per tahun)", 0.01, 0.50, step=0.001, format="%.3f", key="k")
    V0 = st.slider("V₀, nilai awal (% harga baru)", 50.0, 110.0, step=0.1, key="V0")
    st.divider()
    tampil_euler = st.toggle("Tampilkan metode Euler", value=False)
    sembunyi_lemah = st.toggle("Sembunyikan data n < 5", value=False)
    st.divider()
    st.caption("Syifa Kanita Putri Gunawan · 301240016  \nPraktikum Pemodelan dan Simulasi")

# =====================================================================
# HITUNG
# =====================================================================
t_sim, y_sim = rk4_solver(model_decay, [V0], 0, T_MAX, h, args=(k,))
V_sim = simulasi(k, V0, t_data, h)
res = V_data - V_sim
E = rmse(V_data, V_sim)
E_andal = rmse(V_data[andal], V_sim[andal])
MAE = float(np.mean(np.abs(res)))
R2 = 1 - float(np.sum(res ** 2) / np.sum((V_data - V_data.mean()) ** 2))
per_tahun = (1 - np.exp(-k)) * 100
t_half = np.log(2) / k

# =====================================================================
# HERO + KPI
# =====================================================================
st.markdown("""
<div class="hero">
  <div class="tag">PEMODELAN DAN SIMULASI · RUNGE-KUTTA ORDE 4</div>
  <h1>DepreSim: Simulasi Penyusutan Nilai Mobil Bekas</h1>
  <p>Seberapa cepat mobil kehilangan nilainya? Aplikasi ini memodelkan penyusutan nilai jual
  dengan hukum peluruhan, menyelesaikannya dengan solver RK4 buatan sendiri, dan
  membandingkannya dengan data riil dari dataset CarDekho.</p>
  <div class="eq">dV/dt = − k · V &nbsp;&nbsp;|&nbsp;&nbsp; V(t) = V₀ · e<sup>−kt</sup></div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
c1.markdown(kpi("RMSE", f"{E:.2f}", f"poin persen · n≥5: {E_andal:.2f}", "accent"), unsafe_allow_html=True)
c2.markdown(kpi("R²", f"{R2:.3f}", "kecocokan model terhadap data", "blue"), unsafe_allow_html=True)
c3.markdown(kpi("Susut / tahun", f"{per_tahun:.1f}%", f"dari nilai saat itu (k = {k:.3f})", "warn"), unsafe_allow_html=True)
c4.markdown(kpi("Waktu paruh", f"{t_half:.1f} th", "nilai mobil tinggal separuh", "rose"), unsafe_allow_html=True)
st.write("")

# =====================================================================
# TAB
# =====================================================================
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["Simulasi", "Analisis Error", "Euler vs RK4", "Kalkulator Nilai", "Tentang Model"])

LAYOUT = dict(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
              font=dict(family="Plus Jakarta Sans", size=13, color="#CBD5E1"),
              margin=dict(l=10, r=10, t=55, b=10), height=480,
              legend=dict(orientation="h", y=-0.2, x=0, font=dict(color="#CBD5E1")),
              hoverlabel=dict(font_size=13, bgcolor="#1E293B", font_color="#F8FAFC"),
              xaxis=dict(gridcolor="rgba(148,163,184,.10)", zerolinecolor="rgba(148,163,184,.2)"),
              yaxis=dict(gridcolor="rgba(148,163,184,.10)", zerolinecolor="rgba(148,163,184,.2)"))

# ---------------- TAB 1 ----------------
with tab1:
    fig = go.Figure()
    mask_tampil = andal if sembunyi_lemah else np.ones_like(andal, dtype=bool)
    m1 = andal & mask_tampil
    m2 = (~andal) & mask_tampil
    ukuran = lambda n: 9 + 14 * np.sqrt(n / n_data.max())
    fig.add_trace(go.Scatter(x=t_data[m1], y=V_data[m1], mode="markers", name="Data riil (n ≥ 5)",
        marker=dict(size=ukuran(n_data[m1]), color="#E2E8F0", line=dict(color="#0B1020", width=1.5)),
        customdata=n_data[m1], hovertemplate="Usia %{x:.0f} th<br>Data: %{y:.1f}%<br>n = %{customdata} mobil<extra></extra>"))
    if m2.any():
        fig.add_trace(go.Scatter(x=t_data[m2], y=V_data[m2], mode="markers", name="Data riil (n < 5)",
            marker=dict(size=ukuran(n_data[m2]), color="rgba(0,0,0,0)", line=dict(color="#94A3B8", width=2)),
            customdata=n_data[m2], hovertemplate="Usia %{x:.0f} th<br>Data: %{y:.1f}%<br>n = %{customdata} mobil<extra></extra>"))
    fig.add_trace(go.Scatter(x=t_sim, y=y_sim[:, 0], mode="lines", name=f"Simulasi RK4 (k={k:.3f})",
        line=dict(color="#2DD4BF", width=4), fill="tozeroy", fillcolor="rgba(45,212,191,0.09)",
        hovertemplate="Usia %{x:.2f} th<br>Simulasi: %{y:.1f}%<extra></extra>"))
    if tampil_euler:
        te, ye = euler_solver(model_decay, [V0], 0, T_MAX, h, args=(k,))
        fig.add_trace(go.Scatter(x=te, y=ye[:, 0], mode="lines", name=f"Euler (h={h})",
            line=dict(color="#FB7185", width=2.5, dash="dash")))
    fig.add_hline(y=V0 / 2, line=dict(color="#FBBF24", width=1.5, dash="dot"),
        annotation_text="Titik separuh nilai awal", annotation_position="top right")
    fig.update_layout(title="Simulasi RK4 vs Data Riil", xaxis_title="Usia mobil (tahun)",
        yaxis_title="Nilai jual (% dari harga baru)", **{**LAYOUT, "yaxis": dict(range=[0, 108], gridcolor="rgba(148,163,184,.10)")})
    st.plotly_chart(fig, width="stretch")
    st.caption("Ukuran titik menunjukkan jumlah mobil (n) di tiap kelompok usia. Titik besar lebih dapat dipercaya.")

    with st.expander("Lihat tabel data dan hasil simulasi"):
        tabel = pd.DataFrame({"Usia (th)": t_data.astype(int), "Jumlah mobil (n)": n_data,
            "V data (%)": V_data.round(2), "V simulasi (%)": V_sim.round(2), "Selisih": res.round(2)})
        st.dataframe(tabel, hide_index=True, width="stretch")
        st.download_button("Unduh tabel (CSV)", tabel.to_csv(index=False).encode("utf-8"),
                           "hasil_simulasi.csv", "text/csv")

# ---------------- TAB 2 ----------------
with tab2:
    colA, colB = st.columns([3, 2])
    with colA:
        warna = ["#2DD4BF" if r >= 0 else "#FB7185" for r in res]
        figr = go.Figure(go.Bar(x=t_data, y=res, marker_color=warna,
            marker_opacity=np.where(andal, 1.0, 0.4),
            hovertemplate="Usia %{x:.0f} th<br>Selisih: %{y:.2f} poin<extra></extra>"))
        figr.add_hline(y=0, line=dict(color="#94A3B8", width=1))
        figr.update_layout(title="Grafik sisa (data − simulasi)", xaxis_title="Usia mobil (tahun)",
            yaxis_title="Selisih (poin persen)", showlegend=False, **{**LAYOUT, "height": 400})
        st.plotly_chart(figr, width="stretch")
        st.caption("Tosca: data di atas model. Merah muda: data di bawah model. Batang pucat: kelompok n < 5.")
    with colB:
        st.markdown(f"""
        <div class="card"><h4>Ringkasan error</h4>
        <p><b>RMSE</b> (semua titik): {E:.3f} poin %<br>
        <b>RMSE</b> (hanya n ≥ 5): {E_andal:.3f} poin %<br>
        <b>MAE</b>: {MAE:.3f} poin %<br>
        <b>R²</b>: {R2:.4f}</p>
        <div class="note">Sisa yang membentuk pola (positif dulu, lalu negatif) menandakan bentuk
        penyusutan nyata sedikit berbeda dari kurva eksponensial murni.</div></div>
        """, unsafe_allow_html=True)

# ---------------- TAB 3 ----------------
with tab3:
    k_ex = k
    V_ex_akhir = V0 * np.exp(-k_ex * T_MAX)
    hs = [1.0, 0.5, 0.25, 0.125, 0.0625]
    baris = []
    for hh in hs:
        _, ye_ = euler_solver(model_decay, [V0], 0, T_MAX, hh, args=(k_ex,))
        _, yr_ = rk4_solver(model_decay, [V0], 0, T_MAX, hh, args=(k_ex,))
        baris.append((hh, abs(ye_[-1, 0] - V_ex_akhir), abs(yr_[-1, 0] - V_ex_akhir)))
    uji = pd.DataFrame(baris, columns=["h", "Galat Euler", "Galat RK4"])
    uji["Orde Euler"] = [np.nan] + [np.log2(uji["Galat Euler"][i - 1] / uji["Galat Euler"][i]) for i in range(1, len(uji))]
    uji["Orde RK4"] = [np.nan] + [np.log2(uji["Galat RK4"][i - 1] / uji["Galat RK4"][i]) for i in range(1, len(uji))]

    colA, colB = st.columns(2)
    with colA:
        figc = go.Figure()
        figc.add_trace(go.Scatter(x=uji["h"], y=uji["Galat Euler"], mode="lines+markers", name="Euler (orde 1)",
            line=dict(color="#FB7185", width=3), marker=dict(size=9)))
        figc.add_trace(go.Scatter(x=uji["h"], y=uji["Galat RK4"], mode="lines+markers", name="RK4 (orde 4)",
            line=dict(color="#2DD4BF", width=3), marker=dict(size=9)))
        figc.update_xaxes(type="log", title="Ukuran langkah h", autorange="reversed")
        figc.update_yaxes(type="log", title="Galat pada t akhir (terhadap solusi eksak)")
        figc.update_layout(title="Laju konvergensi (skala log-log)", **{**LAYOUT, "height": 400})
        st.plotly_chart(figc, width="stretch")
    with colB:
        st.markdown("##### Tabel galat dan orde konvergensi")
        st.dataframe(uji.style.format({"h": "{:.4f}", "Galat Euler": "{:.3e}", "Galat RK4": "{:.3e}",
            "Orde Euler": "{:.2f}", "Orde RK4": "{:.2f}"}, na_rep="-"), hide_index=True, width="stretch")
        st.markdown("""<div class="note">Setiap h dibagi dua, galat Euler turun kira-kira 2 kali
        (orde 1), sedangkan galat RK4 turun kira-kira 16 kali (orde 4). Itulah alasan RK4 jauh lebih
        akurat pada langkah yang sama.</div>""", unsafe_allow_html=True)
    rmse_e = rmse(V_data, simulasi(k, V0, t_data, 1.0, euler_solver))
    rmse_r = rmse(V_data, simulasi(k, V0, t_data, 1.0, rk4_solver))
    x1, x2 = st.columns(2)
    x1.markdown(kpi("RMSE Euler (h = 1)", f"{rmse_e:.3f}", "terhadap data riil", "rose"), unsafe_allow_html=True)
    x2.markdown(kpi("RMSE RK4 (h = 1)", f"{rmse_r:.3f}", "terhadap data riil", "accent"), unsafe_allow_html=True)

# ---------------- TAB 4 ----------------
with tab4:
    st.markdown("""<div class="card"><h4>Kalkulator perkiraan nilai jual</h4>
    <p>Masukkan harga mobil baru dan usianya. Hasilnya dihitung dari model RK4 dengan parameter yang sedang diatur di panel kiri.</p></div>""",
    unsafe_allow_html=True)
    st.write("")
    ca, cb = st.columns(2)
    harga_baru = ca.number_input("Harga mobil baru (lakh rupee)", min_value=0.5, value=10.0, step=0.5)
    usia_in = cb.slider("Usia mobil (tahun)", 0.0, 15.0, 5.0, 0.5)
    t_k, y_k = rk4_solver(model_decay, [V0], 0, 15.0, 0.05, args=(k,))
    persen = float(np.interp(usia_in, t_k, y_k[:, 0]))
    nilai = harga_baru * persen / 100
    r1, r2, r3 = st.columns(3)
    r1.markdown(kpi("Nilai jual (% harga baru)", f"{persen:.1f}%", f"pada usia {usia_in:g} tahun", "accent"), unsafe_allow_html=True)
    r2.markdown(kpi("Perkiraan harga jual", f"{nilai:.2f}", "lakh rupee", "blue"), unsafe_allow_html=True)
    r3.markdown(kpi("Nilai yang hilang", f"{harga_baru - nilai:.2f}", "lakh rupee", "rose"), unsafe_allow_html=True)
    st.markdown("""<div class="warnbox">Ini perkiraan umum berdasarkan median data. Harga sebenarnya
    dipengaruhi merek, jarak tempuh, kondisi, dan jenis bahan bakar yang tidak dimasukkan ke model.</div>""",
    unsafe_allow_html=True)

# ---------------- TAB 5 ----------------
with tab5:
    a, b = st.columns(2)
    with a:
        st.markdown("""<div class="card"><h4>Model matematika</h4>
        <p>Laju penyusutan nilai dianggap sebanding dengan nilai mobil saat ini:</p>
        <p style="text-align:center"><b>dV/dt = −k · V</b>, dengan V(0) = V₀</p>
        <p>Solusi eksaknya V(t) = V₀·e<sup>−kt</sup> dipakai untuk memvalidasi hasil numerik.
        <b>k</b> adalah laju penyusutan per tahun dan <b>V₀</b> adalah nilai awal (mobil termuda pada data).</p></div>""",
        unsafe_allow_html=True)
        st.write("")
        st.markdown("""<div class="card"><h4>Metode RK4</h4>
        <p>Tiap langkah menghitung empat kemiringan, lalu merata-ratakannya dengan bobot 1-2-2-1:</p>
        <ul><li>k₁ : kemiringan di awal interval</li>
        <li>k₂ : kemiringan di tengah, memakai k₁</li>
        <li>k₃ : kemiringan di tengah, memakai k₂</li>
        <li>k₄ : kemiringan di ujung interval</li></ul>
        <p style="text-align:center"><b>yₙ₊₁ = yₙ + (h/6)(k₁ + 2k₂ + 2k₃ + k₄)</b></p></div>""",
        unsafe_allow_html=True)
    with b:
        st.markdown("""<div class="card"><h4>Data</h4>
        <p>Dataset <i>Vehicle Dataset from CarDekho</i> (Kaggle, Nehal Birla). Nilai yang dipakai adalah
        persentase harga jual terhadap harga mobil baru, dihitung median per usia mobil.</p></div>""",
        unsafe_allow_html=True)
        st.write("")
        st.markdown("""<div class="card"><h4>Keterbatasan</h4><ul>
        <li>Data bersifat <i>cross-sectional</i>: banyak mobil pada satu waktu, bukan satu mobil yang dipantau
        dari tahun ke tahun. Usia dipakai sebagai pengganti waktu.</li>
        <li>Beberapa kelompok usia hanya berisi 1 sampai 2 mobil sehingga mediannya kurang andal.</li>
        <li>Merek, jarak tempuh, dan faktor lain tidak dimodelkan.</li>
        <li>Kurva eksponensial sedikit berbeda dari pola data (lihat tab Analisis Error).</li></ul></div>""",
        unsafe_allow_html=True)
        st.write("")
        st.markdown("""<div class="card"><h4>Pembuat</h4>
        <p>Syifa Kanita Putri Gunawan (301240016)<br>Praktikum Pemodelan dan Simulasi<br>
        Dosen: Mohammad Bayu Anggara, S.Kom., M.Kom.</p></div>""", unsafe_allow_html=True)