import streamlit as st
import pandas as pd

# Pengaturan halaman utama Streamlit
st.set_page_config(
    page_title="Smart Reagent Maker",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS untuk mempercantik tampilan presentasi/aplikasi
st.markdown("""
<style>
    .main-title {
        font-size: 40px;
        font-weight: bold;
        color: #0E1117;
        margin-bottom: 5px;
    }
    .subtitle {
        font-size: 18px;
        color: #555555;
        margin-bottom: 25px;
    }
    .safety-box {
        background-color: #FFF3CD;
        border-left: 5px solid #FFC107;
        padding: 15px;
        border-radius: 5px;
        margin-bottom: 20px;
        color: #856404;
    }
    .result-card {
        background-color: #E8F5E9;
        border-left: 5px solid #2E7D32;
        padding: 20px;
        border-radius: 5px;
        margin-top: 15px;
        font-size: 18px;
        color: #1B5E20;
    }
    .instruction-step {
        margin-bottom: 8px;
        font-size: 16px;
    }
</style>
""", unsafe_allow_html=True)

# Database internal zat pekat komersial
DATABASE_REAGEN = {
    "Asam Sulfat (H2SO4)": {
        "rumus": "H₂SO₄",
        "bm": 98.08,
        "kadar": 98.0,
        "bj": 1.84,
        "safety": "⚠️ **PERINGATAN KESELAMATAN (H₂SO₄):** Asam sulfat pekat bersifat sangat korosif dan menghasilkan reaksi eksotermik yang sangat tinggi (panas ekstrem) jika terkena air. **SELALU** masukkan air (aquades) terlebih dahulu ke labu takar, baru kemudian tambahkan asam sulfat pekat secara perlahan melalui dinding gelas!"
    },
    "Asam Klorida (HCl)": {
        "rumus": "HCl",
        "bm": 36.46,
        "kadar": 37.0,
        "bj": 1.19,
        "safety": "⚠️ **PERINGATAN KESELAMATAN (HCl):** Asam klorida pekat melepaskan gas hidrogen klorida yang sangat menyengat, خانق (menyesakkan napas), dan korosif terhadap saluran pernapasan. **WAJIB** bekerja di dalam Lemari Asam (Fume Hood) dan gunakan masker respirator!"
    },
    "Asam Nitrat (HNO3)": {
        "rumus": "HNO₃",
        "bm": 63.01,
        "kadar": 65.0,
        "bj": 1.42,
        "safety": "⚠️ **PERINGATAN KESELAMATAN (HNO₃):** Asam nitrat adalah oksidator kuat yang sangat korosif dan dapat menyebabkan luka bakar kimia berwarna kuning pada kulit. Hindari kontak dengan bahan organik karena dapat memicu reaksi kebakaran."
    },
    "Amonium Hidroksida (NH4OH)": {
        "rumus": "NH₄OH",
        "bm": 35.05,
        "kadar": 25.0,
        "bj": 0.90,
        "safety": "⚠️ **PERINGATAN KESELAMATAN (NH₄OH):** Melepaskan gas amonia (NH₃) dengan bau menyengat yang sangat tajam dan mengiritasi mata serta selaput lendir secara instan. Pastikan ventilasi lemari asam menyala dengan baik saat membuka botol."
    },
    "Asam Asetat Glasial (CH3COOH)": {
        "rumus": "CH₃COOH",
        "bm": 60.05,
        "kadar": 99.8,
        "bj": 1.05,
        "safety": "⚠️ **PERINGATAN KESELAMATAN (CH₃COOH):** Merupakan asam organik lemah, tetapi pada konsentrasi glasial (murni), zat ini mudah terbakar dan memiliki uap cuka yang sangat menusuk hidung. Jauhkan dari sumber api terbuka."
    }
}

# --- SIDEBAR: NAVIGASI ---
with st.sidebar:
    st.image("https://images.unsplash.com/photo-1532187863486-abf9d39d66e8?auto=format&fit=crop&q=80&w=300", caption="Aplikasi Pembantu Lab Kimia")
    st.title("Navigation Menu")
    menu = st.radio(
        "Pilih Fitur Aplikasi:",
        ["Beranda & Panduan", "Menu 1: Reagen Cair Pekat", "Menu 2: Pengenceran Bertingkat"]
    )
    
    st.markdown("---")
    st.markdown("**Matkul LPK (Logika & Pemrograman Komputer)**")
    st.info("Aplikasi ini dibuat khusus untuk mempermudah kalkulasi pre-lab pembuatan reagen di laboratorium kimia.")

# --- HALAMAN 1: BERANDA & PANDUAN ---
if menu == "Beranda & Panduan":
    st.markdown('<div class="main-title">🧪 Smart Reagent Maker</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Solusi Digital Pembuatan & Pengenceran Larutan Spesifik di Laboratorium Kimia</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.write("""
        Selamat datang di **Smart Reagent Maker**! Aplikasi web ini dirancang khusus untuk meminimalkan kesalahan perhitungan manual (*human error*) yang sering dihadapi mahasiswa atau pranata laboratorium saat mempersiapkan praktikum kimia.
        
        ### 🌟 Mengapa Menggunakan Aplikasi Ini?
        1. **Presisi Tinggi**: Algoritma langsung mengambil spesifikasi botol komersial asli (Berat Jenis, Kadar %, Bobot Molekul) dari database internal untuk menghitung Molaritas murni ($M_1$).
        2. **Multi-Fitur**: Mendukung pembuatan larutan dari cairan pekat sekaligus pembuatan deret standar bertingkat secara otomatis.
        3. **Aspek Keamanan Terintegrasi**: Memberikan peringatan keselamatan (*Material Safety Data Sheet* / MSDS ringkas) spesifik untuk setiap bahan guna mencegah kecelakaan kerja di laboratorium.
        """)
        
        st.subheader("💡 Cara Memulai:")
        st.write("""
        * **Langkah 1**: Pilih fitur yang diinginkan melalui panel menu di sebelah kiri.
        * **Langkah 2**: Masukkan parameter volume dan konsentrasi yang kalian targetkan.
        * **Langkah 3**: Dapatkan hasil perhitungan akurat instan beserta langkah kerja pembuatan nyata di lab!
        """)
        
    with col2:
        st.success("📝 **Informasi Pengembang**\n\n* **Bahasa**: Python 3.x\n* **Framework**: Streamlit\n* **Mata Kuliah**: Logika & Pemrograman Komputer")
        st.info("💡 **Tips Logika Program**\n\nAplikasi ini menggunakan struktur data dictionary/object untuk menyimpan nilai fisik kimia, kemudian mengonversinya secara aritmatika menggunakan hukum pengenceran kimia.")

# --- HALAMAN 2: REAGEN CAIR PEKAT ---
elif menu == "Menu 1: Reagen Cair Pekat":
    st.markdown('<div class="main-title">💧 Pembuatan Reagen dari Cairan Pekat</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Kalkulasi akurat pemipetan reagen komersial berdasarkan rumus kadar dan berat jenis</div>', unsafe_allow_html=True)
    
    col_input, col_info = st.columns([1, 1])
    
    with col_input:
        st.subheader("🛠️ Parameter Input")
        
        # Pilihan zat kimia
        pilihan_zat = st.selectbox(
            "Pilih Bahan Kimia Pekat:",
            list(DATABASE_REAGEN.keys()) + ["Kustom (Input Manual)"]
        )
        
        # Logika input zat kustom atau otomatis
        if pilihan_zat == "Kustom (Input Manual)":
            nama_zat = st.text_input("Nama Bahan / Rumus Kimia:", placeholder="Contoh: H3PO4")
            bm = st.number_input("Bobot Molekul / BM (g/mol):", min_value=1.0, value=98.0, step=0.1)
            kadar = st.number_input("Persen Kadar dalam Botol (%):", min_value=0.1, max_value=100.0, value=85.0, step=0.1)
            bj = st.number_input("Berat Jenis / Density (g/mL):", min_value=0.1, value=1.70, step=0.01)
            safety_msg = "⚠️ **Peringatan Kustom**: Pastikan Anda membaca dokumen MSDS resmi bahan ini sebelum melakukan pemipetan!"
        else:
            data_zat = DATABASE_REAGEN[pilihan_zat]
            nama_zat = pilihan_zat
            bm = data_zat["bm"]
            kadar = data_zat["kadar"]
            bj = data_zat["bj"]
            safety_msg = data_zat["safety"]
            
        # Target konsentrasi dan volume
        molaritas_target = st.number_input("Molaritas Target yang Diinginkan (M):", min_value=0.001, value=0.1, step=0.01, format="%.4f")
        volume_target = st.number_input("Volume Akhir yang Diinginkan (mL):", min_value=1, value=100, step=5)
        
        # Tombol Eksekusi
        tombol_hitung = st.button("Hitung Formula Reagen", type="primary")
        
    with col_info:
        st.subheader("📊 Informasi Kimia Bahan")
        
        # Tampilkan detail karakteristik bahan dalam bentuk key-value
        st.write(f"**Nama / Rumus Kimia:** {nama_zat}")
        st.write(f"**Bobot Molekul (BM):** {bm} g/mol")
        st.write(f"**Kadar Persen (%):** {kadar} %")
        st.write(f"**Berat Jenis (ρ):** {bj} g/mL")
        
        # Menghitung Molaritas Larutan Pekat (M1)
        # M1 = (BJ * % * 10) / BM
        m1_kalkulasi = (bj * kadar * 10) / bm
        st.metric(label="Molaritas Larutan Induk (M1 Hasil Konversi)", value=f"{m1_kalkulasi:.4f} M")
        
        # Tampilkan kotak peringatan keselamatan
        st.markdown(f'<div class="safety-box">{safety_msg}</div>', unsafe_allow_html=True)

    # --- EKSEKUSI PERHITUNGAN ---
    if tombol_hitung:
        if m1_kalkulasi < molaritas_target:
            st.error(f"❌ **Error Logika**: Molaritas target ({molaritas_target} M) tidak boleh lebih besar daripada Molaritas pekat awal ({m1_kalkulasi:.4f} M)!")
        else:
            # Rumus Pengenceran: V1 = (M2 * V2) / M1
            v1_kalkulasi = (molaritas_target * volume_target) / m1_kalkulasi
            
            st.markdown("---")
            st.subheader("🎯 Hasil Kalkulasi & Panduan Kerja:")
            
            # Kartu Hasil Utama
            st.markdown(f"""
            <div class="result-card">
                <strong>Volume yang Harus Dipipet (V1):</strong> {v1_kalkulasi:.4f} mL
            </div>
            """, unsafe_allow_html=True)
            
            # Panduan langkah pembuatan yang aplikatif untuk mahasiswa
            st.info(f"""
            🧪 **Prosedur Pembuatan di Laboratorium:**
            1. **Persiapan**: Gunakan jas laboratorium, kacamata pengaman (goggles), dan sarung tangan sebelum memulai.
            2. **Pengisian Awal**: Masukkan sekitar **{volume_target * 0.4:.0f} mL - {volume_target * 0.5:.0f} mL** aquades/air bebas ion ke dalam labu takar ukuran **{volume_target} mL** (sangat krusial untuk mencegah percikan eksotermik asam).
            3. **Pemipetan**: Pipet secara presisi sebanyak **{v1_kalkulasi:.4f} mL** cairan pekat {nama_zat} menggunakan mikropipet atau pipet ukur di dalam lemari asam.
            4. **Pencampuran**: Masukkan perlahan ke dalam labu takar melewati dinding dalam gelas. Goyangkan labu memutar dengan lembut agar larutan homogen.
            5. **Tanda Batas**: Tambahkan aquades kembali hingga mendekati garis tanda batas, lalu gunakan pipet tetes hingga permukaan meniskus bawah cairan tepat menyentuh garis tanda batas **{volume_target} mL**.
            6. **Homogenisasi**: Tutup labu takar dan bolak-balikkan sebanyak 10-12 kali hingga larutan tercampur sempurna. Beri label penanda pada wadah penyimpanan reagen baru.
            """)

# --- HALAMAN 3: PENGENCERAN BERTINGKAT ---
elif menu == "Menu 2: Pengenceran Bertingkat":
    st.markdown('<div class="main-title">📈 Pembuatan Deret Standar Bertingkat</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Menghitung volume pipet deret konsentrasi bertahap dari satu larutan induk (misal untuk kurva kalibrasi)</div>', unsafe_allow_html=True)
    
    col_input2, col_result2 = st.columns([1, 1.2])
    
    with col_input2:
        st.subheader("🛠️ Parameter Input Deret")
        
        satuan = st.selectbox("Pilih Satuan Konsentrasi:", ["ppm (Part per Million)", "M (Molaritas)", "ppb (Part per Billion)"])
        
        c1 = st.number_input(f"Konsentrasi Larutan Induk Utama (C1 - {satuan}):", min_value=0.0001, value=100.0, step=1.0)
        v2 = st.number_input("Volume Labu Takar Pengenceran yang Digunakan (V2 - mL):", min_value=1, value=50, step=5)
        
        input_deret = st.text_input(
            "Masukkan Deret Target Konsentrasi (C2) - Pisahkan dengan koma:",
            value="2, 4, 6, 8, 10"
        )
        
        tombol_deret = st.button("Hitung Deret Pengenceran", type="primary")
        
    with col_result2:
        st.subheader("📋 Hasil Perhitungan Deret")
        
        if tombol_deret:
            try:
                # Memproses string input koma menjadi list angka float
                list_c2 = [float(x.strip()) for x in input_deret.split(",") if x.strip() != ""]
                
                # Validasi jika ada nilai target yang melampaui induk
                invalid_targets = [x for x in list_c2 if x > c1]
                
                if invalid_targets:
                    st.error(f"❌ **Kesalahan Logika**: Target konsentrasi {invalid_targets} tidak boleh lebih tinggi dari konsentrasi induk ({c1} {satuan})!")
                else:
                    # Mengisi dataframe hasil kalkulasi
                    data_hasil = []
                    for c2_val in list_c2:
                        # Rumus: V1 = (C2 * V2) / C1
                        v1_val = (c2_val * v2) / c1
                        v_aquades = v2 - v1_val
                        
                        # Menentukan kelayakan pipet
                        status_pipet = "Bisa dipipet langsung"
                        if v1_val < 0.1:
                            status_pipet = "⚠️ Terlalu kecil, pertimbangkan pengenceran bertingkat perantara!"
                        
                        data_hasil.append({
                            f"Target Konsentrasi ({satuan})": f"{c2_val} {satuan}",
                            "Volume Induk Dipipet (mL)": round(v1_val, 4),
                            "Volume Aquades Ditambah (mL)": round(v_aquades, 4),
                            "Catatan Akurasi": status_pipet
                        })
                        
                    df_hasil = pd.DataFrame(data_hasil)
                    
                    # Tampilkan tabel data hasil
                    st.write("Tabel panduan volume pemipetan untuk masing-masing labu takar:")
                    st.dataframe(df_hasil, use_container_width=True)
                    
                    st.success("💡 **Petunjuk Kerja Mahasiswa:**")
                    st.write(f"""
                    * Siapkan sebanyak **{len(list_c2)}** buah labu takar berukuran **{v2} mL**. Beri label 1 hingga {len(list_c2)} sesuai target konsentrasi.
                    * Gunakan pipet mikro atau pipet volume yang sesuai dengan presisi tinggi untuk memipet volume induk sesuai tabel kolom 2.
                    * Tepatkan masing-masing labu dengan aquades sampai tanda batas **{v2} mL**.
                    """)
                    
            except ValueError:
                st.error("❌ **Error Format**: Pastikan input deret konsentrasi hanya berisi angka yang dipisahkan oleh tanda koma saja (misal: 1, 2.5, 5, 7.5)!")
        else:
            st.info("Silakan masukkan deret konsentrasi target di sebelah kiri, lalu klik tombol **Hitung Deret Pengenceran** untuk memunculkan tabel instruksi.")
            
