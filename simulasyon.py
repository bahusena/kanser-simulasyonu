import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.integrate import odeint

# ---------------------------------------------------------
# BÖLÜM 1: MATEMATİKSEL MODEL
# ---------------------------------------------------------
def tumor_model(y, t, hipoksi_seviyesi):
    HIF1A, BCL2, BIK, VEGFA, Direnc = y

    k_hif = 1.0; d_hif = 0.1
    k_bcl2 = 0.8; d_bcl2 = 0.1
    k_bik = 5.0; inh_bcl2 = 0.05; d_bik = 0.1
    k_vegfa = 0.5; d_vegfa = 0.1

    d_HIF1A_dt = (k_hif * hipoksi_seviyesi) - (d_hif * HIF1A)
    d_BCL2_dt = (k_bcl2 * HIF1A) - (d_bcl2 * BCL2)
    d_BIK_dt = k_bik - (inh_bcl2 * BCL2 * BIK) - (d_bik * BIK)
    d_VEGFA_dt = (k_vegfa * HIF1A) - (d_vegfa * VEGFA)
    
    d_Direnc_dt = (0.2 * BCL2) + (0.2 * VEGFA) - (0.5 * BIK) - (0.05 * Direnc)

    return [d_HIF1A_dt, d_BCL2_dt, d_BIK_dt, d_VEGFA_dt, d_Direnc_dt]

# ---------------------------------------------------------
# BÖLÜM 2: PROFESYONEL KOYU TEMA ARAYÜZ
# ---------------------------------------------------------
st.set_page_config(page_title="İrinotekan Direnci Modeli", layout="wide")

st.markdown("""
<style>
    .stApp { background-color: #121212; }
    h1, h2, h3, h4, p { color: #E0E0E0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    .stSlider > div > div > div > div { background-color: #3498DB; }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: #3498DB;'>Kolon Kanseri Mikroçevresi: Hipoksi ve İlaç Direnci Simülasyonu</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: #7F8C8D;'>Diferansiyel Denklem Tabanlı Gen İfade Analizi</h4>", unsafe_allow_html=True)
st.divider()

with st.sidebar:
    st.markdown("<h3 style='color: #3498DB;'>Sistem Kontrol Paneli</h3>", unsafe_allow_html=True)
    st.markdown("""
    <div style='color: #A6ACAF; font-size: 15px; margin-bottom: 20px; line-height: 1.5;'>
    Bu modül, tümör mikroçevresindeki <b>oksijen basıncı (pO2)</b> değişimlerinin, hücre içi savunma ve <b>apoptoz</b> mekanizmalarını nasıl tetiklediğini canlı olarak simüle eder.<br><br>
    Lütfen aşağıdaki barı sağa doğru çekerek tümör içindeki <b>Oksijensizlik (Hipoksi)</b> şiddetini artırınız ve sistemin tepkisini analiz ediniz.
    </div>
    """, unsafe_allow_html=True)
    
    hipoksi_input = st.slider("Tümör İçi Hipoksi Şiddeti:", min_value=0.0, max_value=10.0, value=2.0, step=0.5)

t = np.linspace(0, 50, 100)
y0 = [0.0, 0.0, 50.0, 0.0, 0.0]
cozum = odeint(tumor_model, y0, t, args=(hipoksi_input,))

# ---------------------------------------------------------
# BÖLÜM 3: EŞİT HİZALI VE SABİT EKSENLİ GRAFİKLER
# ---------------------------------------------------------
plt.style.use('dark_background')
arka_plan = "#1E1E1E"
izgara = "#424949"

col1, col2, col3 = st.columns(3)

with col1:
    fig1, ax1 = plt.subplots(figsize=(5, 4))
    fig1.patch.set_facecolor(arka_plan)
    ax1.set_facecolor(arka_plan)
    
    # SİHİRLİ DOKUNUŞ: Başlık doğrudan grafiğin içine entegre edildi
    ax1.set_title("1. Tetikleyici Gen (HIF1A)", color='#E0E0E0', fontsize=14, pad=15, fontweight='bold')
    
    ax1.plot(t, cozum[:, 0], color='#3498DB', linewidth=3)
    ax1.set_ylim(0, 120) 
    ax1.grid(color=izgara, linestyle='--', alpha=0.7)
    ax1.set_xlabel("Zaman")
    ax1.set_ylabel("İfade Düzeyi")
    fig1.tight_layout(pad=1.5)
    st.pyplot(fig1, use_container_width=True)

with col2:
    fig2, ax2 = plt.subplots(figsize=(5, 4))
    fig2.patch.set_facecolor(arka_plan)
    ax2.set_facecolor(arka_plan)
    
    ax2.set_title("2. Apoptozun Baskılanması", color='#E0E0E0', fontsize=14, pad=15, fontweight='bold')
    
    ax2.plot(t, cozum[:, 1], color='#85C1E9', label='BCL2 (Savunma)', linewidth=3)
    ax2.plot(t, cozum[:, 2], color='#7F8C8D', label='BIK (Apoptoz)', linewidth=3, linestyle='--')
    ax2.set_ylim(0, 120) 
    ax2.grid(color=izgara, linestyle='--', alpha=0.7)
    ax2.set_xlabel("Zaman")
    ax2.legend(loc='upper right', facecolor=arka_plan, edgecolor=izgara)
    fig2.tight_layout(pad=1.5)
    st.pyplot(fig2, use_container_width=True)

with col3:
    fig3, ax3 = plt.subplots(figsize=(5, 4))
    fig3.patch.set_facecolor(arka_plan)
    ax3.set_facecolor(arka_plan)
    
    ax3.set_title("3. İrinotekan İlaç Direnci", color='#E0E0E0', fontsize=14, pad=15, fontweight='bold')
    
    ax3.plot(t, cozum[:, 4], color='#E74C3C', linewidth=3)
    ax3.fill_between(t, cozum[:, 4], color='#E74C3C', alpha=0.2)
    ax3.set_ylim(0, 300) 
    ax3.grid(color=izgara, linestyle='--', alpha=0.7)
    ax3.set_xlabel("Zaman")
    fig3.tight_layout(pad=1.5)
    st.pyplot(fig3, use_container_width=True)

st.divider()

# ---------------------------------------------------------
# BÖLÜM 4: ZAMANA BAĞLI ISI HARİTASI (HEATMAP)
# ---------------------------------------------------------
st.markdown("<div style='height: 40px; display: flex; align-items: flex-end; justify-content: center;'><h4 style='text-align: center; color: #E0E0E0; margin: 0;'>4. Zamana Bağlı Gen Aktivasyon Isı Haritası (Temporal Heatmap)</h4></div>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #A6ACAF;'>Bu harita, oksijen seviyesi düştüğünde hangi genlerin zamanla 'ısındığını' (kırmızı/aktif) ve hangilerinin 'soğuduğunu' (mavi/baskılanmış) gösterir.</p>", unsafe_allow_html=True)

fig4, ax4 = plt.subplots(figsize=(12, 3))
fig4.patch.set_facecolor(arka_plan)

sns.heatmap(cozum.T, cmap="coolwarm", vmin=0, vmax=150,
            yticklabels=["HIF1A", "BCL2", "BIK", "VEGFA", "Toplam Direnç"], 
            xticklabels=False, ax=ax4, 
            cbar_kws={'label': 'Mutlak Aktivasyon Şiddeti'})

ax4.tick_params(colors='#E0E0E0')
cbar = ax4.collections[0].colorbar
cbar.ax.yaxis.set_tick_params(color='#E0E0E0')
cbar.ax.yaxis.label.set_color('#E0E0E0')

ax4.set_xlabel("Simülasyon Süresi İlerleyişi ➡️", color='#E0E0E0')
fig4.tight_layout(pad=1.0)
st.pyplot(fig4, use_container_width=True)
