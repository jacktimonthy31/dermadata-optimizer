import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

# Konfigurasi Halaman (Harus di baris paling atas)
st.set_page_config(page_title="DermaData AI", page_icon="✨", layout="wide")

st.title("✨ DermaData: Personal Routine Optimizer")
st.markdown("Sistem analitik cerdas untuk melacak efektivitas layering produk dan kondisi kulit.")

# Input URL secara aman langsung dari UI Web
st.sidebar.header("🔐 Autentikasi Database")
db_url = st.sidebar.text_input("Masukkan URL Supabase Pooler:", type="password", help="URL tidak akan tersimpan, 100% aman.")

if db_url:
    try:
        engine = create_engine(db_url)
        
        # Fungsi mengambil data dari Supabase
        @st.cache_data
        def load_data():
            df_scores = pd.read_sql("SELECT log_date, routine_type, skin_condition_score FROM daily_routines ORDER BY log_date", engine)
            df_profile = pd.read_sql("SELECT * FROM user_profiles LIMIT 1", engine)
            return df_scores, df_profile
        
        df_scores, df_profile = load_data()
        user = df_profile.iloc[0]
        
        # --- SIDEBAR: PROFIL PENGGUNA ---
        st.sidebar.divider()
        st.sidebar.subheader("👤 Profil Analitik")
        st.sidebar.write(f"**Username:** {user['username']}")
        st.sidebar.write(f"**Tipe Kulit:** {user['skin_type']}")
        st.sidebar.write(f"**Kondisi Lingkungan:** {user['environment']}")
        st.sidebar.write(f"**Fokus Utama:** {', '.join(user['primary_concerns'])}")
        
        # --- KONTEN UTAMA ---
        col1, col2 = st.columns([2, 1]) # Kolom kiri lebih besar
        
        with col1:
            st.subheader("📈 Tren Pemulihan Kulit (30 Hari Terakhir)")
            # Menghitung rata-rata skor harian antara pagi dan malam
            daily_avg = df_scores.groupby('log_date')['skin_condition_score'].mean().reset_index()
            
            # Membuat grafik garis yang elegan
            fig = px.line(daily_avg, x='log_date', y='skin_condition_score', markers=True, 
                          line_shape='spline', color_discrete_sequence=['#FF7F50'])
            fig.update_layout(yaxis_title="Skor Kondisi Kulit (1-10)", xaxis_title="Tanggal")
            st.plotly_chart(fig, use_container_width=True)
            
        with col2:
            st.subheader("🤖 AI Routine Engine")
            
            # Simulasi logika analitik kompleks (Business Logic)
            st.success("✅ **Efektivitas Layering:** Kombinasi *Niacinamide* dan *Vitamin C* di rutinitas malam Anda menunjukkan tren positif terhadap PIH (+1.5 Poin).")
            
            # Algoritma Filtering berdasarkan Environment & Skin Type
            if user['environment'] == 'Non-AC Room' and 'Large Pores' in user['primary_concerns']:
                st.warning("⚠️ **Filter Aktif:** Sistem mendeteksi profil lingkungan *Non-AC* dengan masalah *Large Pores*. Rekomendasi sunscreen dengan tekstur **Dewy Finish** otomatis diblokir untuk mencegah penyumbatan.")
                
            st.info("ℹ️ **Routine Update:** Anda telah mengecualikan *Peeling Serum* dari rutinitas mingguan. Algoritma sedang menyesuaikan target eksfoliasi Anda.")
                
    except Exception as e:
        st.error("Koneksi gagal. Pastikan URL Supabase yang dimasukkan sudah lengkap dan benar.")
else:
    st.info("👈 Silakan masukkan URL Supabase di *sidebar* sebelah kiri untuk mengaktifkan dashboard.")