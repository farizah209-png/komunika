import streamlit as st
from gtts import gTTS
import json
import os
import base64

st.set_page_config(page_title="KOMUNIKA!", page_icon="💬", layout="centered")

# BAGIAN A: TAMPILAN SAJA - BUKAN LOGIKA

st.markdown("""
<style>
header[data-testid="stHeader"] { display: none !important; }
.stApp { background-color: #FFFBF2 !important; }
.block-container { max-width: 430px !important; padding-top: 10px !important; padding-bottom: 10px !important; }
div.stButton > button {
    border-radius: 18px !important;
    min-height: 52px !important;
    font-weight: 800 !important;
    font-size: 15px !important;
    border: 2px solid #4C1D95 !important;
    background: white !important;
    color: #2E1065 !important;
}
div.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #6D28D9, #A855F7, #FB923C) !important;
    border: none !important;
}
div.stButton > button[kind="primary"] p { color: white !important; }
div.stButton > button p { color: #2E1065 !important; }
div[data-baseweb="input"] > div {
    border: 2px dashed #CBD5E1 !important;
    border-radius: 16px !important;
    background: white !important;
}
</style>
""", unsafe_allow_html=True)

# BAGIAN B: LOGIKA BASIC 

# --- 1. FAVORIT, DISIMPAN DI JSON ---
FILE = "favorit.json"
DEFAULT = [
    "Aku lapar, ingin mencari makan.",
    "Aku mau ke toilet, di mana letak toilet?",
    "Halo, maaf saya tunawicara. Mohon dengarkan suara ini."
]
if os.path.exists(FILE):
    try:
        with open(FILE, "r") as f:
            favorit = json.load(f)
    except:
        favorit = DEFAULT
else:
    favorit = DEFAULT
    with open(FILE, "w") as f:
        json.dump(favorit, f)

def simpan(data):
    with open(FILE, "w") as f:
        json.dump(data, f)

# --- 2. SUARA, LANGSUNG KEPUTER SENDIRI ---
def suara(teks):
    st.markdown(f"""
    <div style="background: linear-gradient(135deg,#4C1D95,#7C3AED); padding:14px; border-radius:16px; text-align:center; margin:8px 0;">
        <p style="color:#DDD6FE; margin:0; font-size:13px;">🔊 Sedang Mengucapkan:</p>
        <h3 style="color:white; margin:6px 0 0 0; font-size:18px;">"{teks}"</h3>
    </div>
    """, unsafe_allow_html=True)
    tts = gTTS(text=teks, lang="id")
    tts.save("suara.mp3")
    with open("suara.mp3", "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    st.markdown(f"""
    <audio autoplay="true" style="width:100%; margin-top:6px;" controls>
        <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
    </audio>
    """, unsafe_allow_html=True)

# --- 3. DATA KALIMAT
kategori = {
    "🚨 Keadaan Darurat": {"warna": "#EF4444", "kalimat": ["TOLONG! Saya tunawicara dan sedang dalam keadaan darurat.", "Tolong panggilkan ambulans atau bawa saya ke rumah sakit.", "Tolong hubungi nomor darurat keluarga di ponsel saya."]},
    "🚌 Transportasi": {"warna": "#2563EB", "kalimat": ["Permisi, apakah angkutan ini menuju ke arah ini?", "Tolong turunkan saya di titik lokasi peta ini.", "Berapa ongkos perjalanan sampai ke tujuan?"]},
    "🍔 Makanan & Minuman": {"warna": "#F97316", "kalimat": ["Aku lapar, permisi saya mau pesan makanan ini.", "Saya haus, minta tolong air mineral satu.", "Tolong masakannya jangan pedas."]},
    "🏥 Kesehatan": {"warna": "#14B8A6", "kalimat": ["Dokter, saya tunawicara. Saya ingin menjelaskan keluhan sakit.", "Kepala saya terasa sangat pusing.", "Saya memiliki alergi terhadap obat tertentu."]},
    "💬 Percakapan": {"warna": "#8B5CF6", "kalimat": ["Halo, maaf saya tidak bisa berbicara. Mohon dengarkan suara ini.", "Boleh minta tolong tulis jawaban Anda di catatan HP saya?", "Aku mau ke toilet, permisi di mana letak toilet?"]},
    "🙏 Umum & Bantuan": {"warna": "#A855F7", "kalimat": ["Permisi, boleh minta tolong sebentar?", "Mohon maaf, bisa tolong ulangi ucapan Anda lebih pelan?", "Tolong bantu pesankan saya ojek atau taksi."]},
}

if "hal" not in st.session_state:
    st.session_state.hal = "awal"
if "kat" not in st.session_state:
    st.session_state.kat = ""

# --- HALAMAN 1: AWAL ---
if st.session_state.hal == "awal":
    st.markdown("""
    <div style="background: linear-gradient(135deg, #4C1D95 0%, #7C3AED 45%, #F97316 100%); padding: 22px 18px 18px 18px; border-radius: 24px; text-align:center; margin-bottom: 14px; box-shadow: 0 10px 25px rgba(124,58,237,0.3);">
        <div style="background: rgba(255,255,255,0.2); display:inline-block; padding: 6px 14px; border-radius: 20px; color:white; font-size:11px; font-weight:700;">✨ APLIKASI KOMUNIKASI ALTERNATIF</div>
        <h1 style="color:white; font-size:40px; margin:10px 0 2px 0;">KOMUNIKA!</h1>
        <p style="color:#E9D5FF; margin:0; font-size:14px;">Suaramu, Tanpa Harus Berbicara</p>
        <div style="font-size:58px; margin: 12px 0 4px 0;">🗣️💬✨</div>
        <p style="color:white; margin:0; font-size:15px; font-weight:700;">Keterbatasan bicara<br>bukanlah penghalang</p>
        <p style="color:#DDD6FE; margin:8px 0 0 0; font-size:12px;">Tulis → Tekan → Suara langsung berbunyi.<br>Bantu tunawicara berkomunikasi dengan siapa pun.</p>
    </div>
    <div style="display:flex; gap:8px; margin-bottom:14px; text-align:center;">
        <div style="flex:1; background:white; border-radius:14px; padding:10px 4px;"><div style="font-size:20px; font-weight:800; color:#6D28D9;">6</div><div style="font-size:11px; color:#64748B;">Kategori</div></div>
        <div style="flex:1; background:white; border-radius:14px; padding:10px 4px;"><div style="font-size:20px; font-weight:800; color:#F97316;">18+</div><div style="font-size:11px; color:#64748B;">Kalimat Siap</div></div>
        <div style="flex:1; background:white; border-radius:14px; padding:10px 4px;"><div style="font-size:20px; font-weight:800; color:#059669;">1 Klik</div><div style="font-size:11px; color:#64748B;">Langsung Bunyi</div></div>
    </div>
    <h3 style="color:#1E1B4B; font-size:18px; margin:0 0 8px 0;">Kenapa KOMUNIKA?</h3>
    <div style="background:white; border-left: 5px solid #3B82F6; padding:13px 14px; border-radius:14px; margin-bottom:9px; display:flex; gap:12px; align-items:center;"><div style="background:#DBEAFE; width:44px; height:44px; min-width:44px; border-radius:12px; display:flex; align-items:center; justify-content:center; font-size:22px;">▶</div><div><h4 style="color:#1E3A8A; margin:0;">Kalimat Instan</h4><p style="color:#64748B; margin:2px 0 0 0; font-size:13px;">Darurat, makan, sehat, jalan — tinggal tekan, langsung ngomong</p></div></div>
    <div style="background:white; border-left: 5px solid #10B981; padding:13px 14px; border-radius:14px; margin-bottom:9px; display:flex; gap:12px; align-items:center;"><div style="background:#D1FAE5; width:44px; height:44px; min-width:44px; border-radius:12px; display:flex; align-items:center; justify-content:center; font-size:22px;">✎</div><div><h4 style="color:#065F46; margin:0;">Tulis Bebas</h4><p style="color:#64748B; margin:2px 0 0 0; font-size:13px;">Mau ngomong apa aja? Ketik sendiri, langsung jadi suara</p></div></div>
    <div style="background:white; border-left: 5px solid #EC4899; padding:13px 14px; border-radius:14px; margin-bottom:9px; display:flex; gap:12px; align-items:center;"><div style="background:#FCE7F3; width:44px; height:44px; min-width:44px; border-radius:12px; display:flex; align-items:center; justify-content:center; font-size:22px;">★</div><div><h4 style="color:#9D174D; margin:0;">Pesan Favorit</h4><p style="color:#64748B; margin:2px 0 0 0; font-size:13px;">Simpan kalimat yang paling sering dipakai, biar cepet</p></div></div>
    <div style="background:#FFFBEB; border: 1.5px dashed #F59E0B; padding:13px 14px; border-radius:14px; margin-bottom:14px;"><h4 style="color:#92400E; margin:0 0 6px 0;">🪄 Cara Pakainya Gampang:</h4><p style="color:#78350F; margin:0; font-size:13px;">1. Pencet <b>Ayo Mulai</b><br>2. Pilih kategori / ketik pesanmu<br>3. Tekan kalimatnya → Suara langsung bunyi!</p></div>
    """, unsafe_allow_html=True)
    if st.button("Ayo Mulai Berkomunikasi  →", type="primary", use_container_width=True):
        st.session_state.hal = "menu"
        st.rerun()
    st.markdown('<p style="text-align:center; color:#94A3B8; font-size:11px; margin-top:8px;">Dibuat untuk membantu teman-teman tunawicara 💜</p>', unsafe_allow_html=True)

# --- HALAMAN 2: MENU UTAMA ---
elif st.session_state.hal == "menu":
    st.markdown('<h2 style="color:#2E1065; font-size:24px; margin:0 0 8px 0;">Ketik pesan yang ingin<br>disampaikan</h2>', unsafe_allow_html=True)
    pesan = st.text_input("pesan", placeholder="Contoh: Aku ingin minum air putih... ✏️", label_visibility="collapsed")

    c1, c2 = st.columns(2)
    with c1:
        tombol_suara = st.button("🔊 Ubah ke Suara", type="primary", use_container_width=True)
    with c2:
        tombol_simpan = st.button("⭐ Simpan ke Favorit", use_container_width=True)

    if tombol_suara:
        if pesan.strip():
            suara(pesan.strip())
        else:
            st.warning("Ketik dulu pesannya")
    if tombol_simpan:
        if pesan.strip() and pesan.strip() not in favorit:
            favorit.append(pesan.strip())
            simpan(favorit)
            st.success("Tersimpan!")
            st.rerun()

    st.markdown('<h3 style="text-align:center; color:#2E1065; margin:14px 0 8px 0;">Kategori Pesan</h3>', unsafe_allow_html=True)
    daftar = list(kategori.keys())
    for i in range(0, len(daftar), 2):
        kol = st.columns(2)
        for j in range(2):
            if i + j < len(daftar):
                nama = daftar[i + j]
                warna = kategori[nama]["warna"]
                with kol[j]:
                    st.markdown(f"""<div style="background:{warna}; padding:13px 10px; border-radius:16px; text-align:center; margin-bottom:6px;"><b style="color:white; font-size:13px;">{nama}</b></div>""", unsafe_allow_html=True)
                    if st.button("Pilih ➜", key=f"kat_{i+j}", use_container_width=True):
                        st.session_state.kat = nama
                        st.session_state.hal = "isi"
                        st.rerun()

    st.markdown('<h3 style="text-align:center; color:#2E1065; margin:14px 0 8px 0;">Pesan Favorit ✨</h3>', unsafe_allow_html=True)
    for idx, fav in enumerate(favorit):
        k1, k2 = st.columns([5, 1])
        with k1:
            if st.button(f"🔊  {fav}", key=f"f_{idx}", use_container_width=True):
                suara(fav)
        with k2:
            if st.button("🗑️", key=f"h_{idx}"):
                favorit.remove(fav)
                simpan(favorit)
                st.rerun()

    if st.button("⬅️ Kembali", use_container_width=True):
        st.session_state.hal = "awal"
        st.rerun()

# --- HALAMAN 3: ISI KATEGORI ---
elif st.session_state.hal == "isi":
    kat = st.session_state.kat
    warna_h = kategori[kat]["warna"]
    st.markdown(f"""<div style="background:{warna_h}; padding:16px; border-radius:16px; margin-bottom:12px;"><h2 style="color:white; margin:0;">{kat}</h2><p style="color:white; margin:4px 0 0 0; font-size:13px;">Tekan kalimat untuk membunyikan suara</p></div>""", unsafe_allow_html=True)

    for idx, kal in enumerate(kategori[kat]["kalimat"]):
        k1, k2 = st.columns([5, 1])
        with k1:
            if st.button(f"🔊 {kal}", key=f"k_{idx}", use_container_width=True):
                suara(kal)
        with k2:
            if st.button("⭐", key=f"b_{idx}"):
                if kal not in favorit:
                    favorit.append(kal)
                    simpan(favorit)
                    st.success("Tersimpan!")

    if st.button("⬅️ Kembali ke Menu Utama", type="primary", use_container_width=True):
        st.session_state.hal = "menu"
        st.rerun()
