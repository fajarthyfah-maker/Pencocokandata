import streamlit as st
import re

def extract_4d(text):
    # Mencari semua pola 4 angka dalam teks
    return re.findall(r'\d{4}', text)

st.set_page_config(page_title="Filter 4D ke 3D", layout="wide")

st.title("🎯 Data Matching 4D & 3D")
st.write("Masukkan data di bawah ini, sistem akan otomatis menyaring dan mengonversi.")

# Layout Input
col1, col2 = st.columns(2)
with col1:
    input_1 = st.text_area("Kolom 1: Data Referensi (4D)", placeholder="Contoh: 1234, 2345", height=200)
with col2:
    input_2 = st.text_area("Kolom 2: Data Baru (4D)", placeholder="Contoh: 1234*5678*9999", height=200)

if st.button("PROSES SEKARANG"):
    if input_1 and input_2:
        # Ekstraksi data
        ref_4d = set(extract_4d(input_1))
        target_4d = extract_4d(input_2)
        
        # Logika: Hapus data di Kolom 2 jika ada di Kolom 1
        sisa_4d = [nomer for nomer in target_4d if nomer not in ref_4d]
        
        # Logika: Ambil digit ke-2 sampai terakhir untuk 3D
        hasil_3d = [nomer[1:] for nomer in sisa_4d]
        
        # Format string dengan pemisah bintang (*)
        output_4d = "*".join(sisa_4d) + ("*" if sisa_4d else "")
        output_3d = "*".join(hasil_3d) + ("*" if hasil_3d else "")
        
        st.divider()
        
        # Layout Output
        col3, col4 = st.columns(2)
        with col3:
            st.subheader("Kolom 3: Sisa 4D")
            st.code(output_4d)
            st.caption(f"Jumlah: {len(sisa_4d)} angka")
            
        with col4:
            st.subheader("Kolom 4: Hasil 3D")
            st.code(output_3d)
            st.caption(f"Jumlah: {len(hasil_3d)} angka")
    else:
        st.warning("Mohon isi kedua kolom input terlebih dahulu.")
