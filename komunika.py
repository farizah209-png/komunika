
import streamlit as st
from gtts import gTTS
from io import BytesIO
import json
import os
from html import escape

# ==========================================
# 1. PENGATURAN
# ==========================================

st.set_page_config(
    page_title="KOMUNIKA",
    page_icon="💬",
    layout="wide"
)

FILE_FAVORIT = "favorit.json"

# ==========================================
# 2. DATA KATEGORI DAN PESAN
# ==========================================

data = {
    "🆘 Darurat": [
        "Tolong saya!",
        "Saya membutuhkan bantuan sekarang!",
        "Saya dalam keadaan darurat!",
        "Tolong panggil keluarga saya!",
        "Tolong hubungi ambulans!",
        "Saya merasa tidak aman!",
        "Saya tersesat!",
        "Tolong hubungi polisi!",
        "Saya sulit bernapas!"
    ],

    "🚌 Transportasi": [
        "Di mana halte terdekat?",
        "Di mana stasiun kereta?",
        "Berapa ongkos ke tempat ini?",
        "Saya ingin turun di sini.",
        "Apakah tempat ini masih jauh?",
        "Tolong beri tahu saya jika sudah sampai.",
        "Apakah kendaraan ini menuju pusat kota?",
        "Bisa bantu saya memesan ojek online?"
    ],

    "🛍️ Belanja & Memesan": [
        "Berapa harga barang ini?",
        "Apakah ada ukuran yang lebih besar?",
        "Apakah ada warna lain?",
        "Saya ingin membeli ini.",
        "Apakah bisa membayar dengan QRIS?",
        "Apakah bisa membayar tunai?",
        "Apakah ada diskon?",
        "Bisa minta struk pembelian?"
    ],

    "🍽️ Makanan & Minuman": [
        "Saya ingin memesan makanan.",
        "Bisa minta menu?",
        "Berapa harga makanan ini?",
        "Saya ingin air putih.",
        "Saya tidak makan pedas.",
        "Saya alergi makanan tertentu.",
        "Bisa dibungkus?",
        "Saya ingin membayar."
    ],

    "🏥 Kesehatan": [
        "Saya merasa sakit.",
        "Kepala saya sakit.",
        "Perut saya sakit.",
        "Saya merasa pusing.",
        "Saya membutuhkan dokter.",
        "Saya membutuhkan obat.",
        "Saya sulit bernapas.",
        "Saya memiliki alergi."
    ],

    "🚻 Kebutuhan Pribadi": [
        "Saya ingin ke toilet.",
        "Saya ingin minum.",
        "Saya ingin makan.",
        "Saya ingin beristirahat.",
        "Saya merasa kedinginan.",
        "Saya merasa kepanasan.",
        "Saya ingin duduk.",
        "Saya ingin pulang."
    ],

    "💭 Perasaan": [
        "Saya sedang senang.",
        "Saya merasa sedih.",
        "Saya sedang takut.",
        "Saya merasa marah.",
        "Saya merasa tidak nyaman.",
        "Saya merasa gugup.",
        "Saya membutuhkan waktu sendiri.",
        "Saya ingin ditemani."
    ],

    "👥 Percakapan": [
        "Halo, apa kabar?",
        "Senang bertemu denganmu.",
        "Terima kasih sudah membantu.",
        "Maaf, saya tidak bisa berbicara.",
        "Saya menggunakan aplikasi untuk berkomunikasi.",
        "Mohon bicara perlahan.",
        "Tolong tunggu sebentar.",
        "Bisa tuliskan pertanyaannya?"
    ],

    "📍 Bertanya & Informasi": [
        "Permisi, di mana lokasi ini?",
        "Bagaimana cara menuju tempat ini?",
        "Apakah tempat ini dekat?",
        "Di mana toilet umum?",
        "Di mana pintu keluar?",
        "Di mana tempat parkir?",
        "Jam berapa tempat ini tutup?",
        "Bisa tunjukkan arah di peta?"
    ]
}

# ==========================================
# 3. TEMPLATE KALIMAT
# ==========================================

template = {
    "🚌 Transportasi": (
        "Nama tujuan",
        "Contoh: Stasiun Gubeng",
        "Saya ingin pergi ke {}."
    ),

    "🛍️ Belanja & Memesan": (
        "Nama barang",
        "Contoh: Sepatu",
        "Berapa harga {}?"
    ),

    "🍽️ Makanan & Minuman": (
        "Nama makanan",
        "Contoh: Nasi goreng",
        "Saya ingin memesan {}."
    ),

    "📍 Bertanya & Informasi": (
        "Nama tempat",
        "Contoh: Rumah sakit",
        "Permisi, di mana {}?"
    )
}

# ==========================================
# 4. DESAIN WEBSITE
# ==========================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at 5% 5%, #743BC8 0%, transparent 30%),
        radial-gradient(circle at 95% 15%, #F04E83 0%, transparent 25%),
        linear-gradient(135deg, #211238, #30204D, #211B3B);
    color: white;
}

.main .block-container {
    max-width: 950px;
    padding: 1rem 1.2rem 2rem;
}

h1, h2, h3, p, label {
    color: white;
}

.hero {
    background: linear-gradient(120deg, #7138CE, #A447D5, #E74F91);
    padding: 25px;
    border-radius: 23px;
    margin-bottom: 18px;
    box-shadow: 0 8px 25px #00000044;
}

.hero h1 {
    color: white;
    font-size: 40px;
}

.hero p {
    color: #FFF0FF;
}

.info-card {
    padding: 15px;
    border-radius: 17px;
    text-align: center;
    min-height: 115px;
    margin-bottom: 10px;
    color: #25143F;
}

.info-card h2 {
    color: #25143F;
    margin: 0;
}

.info-card p {
    color: #25143F;
    font-weight: bold;
}

.pink { background: #F47EB2; }
.yellow { background: #FFB83F; }
.green { background: #13B9A6; }
.blue { background: #558BEA; }

.stButton button {
    width: 100%;
    min-height: 58px;
    border-radius: 15px;
    border: 2px solid #FFFFFF55;
    background: white;
    color: #30204D;
    font-weight: bold;
    font-size: 14px;
}

.stButton button p {
    color: #30204D !important;
    font-weight: bold !important;
}

.stButton button:hover {
    border-color: #FFCB57;
    background: #FFF0C7;
}

.st-key-start button {
    background: linear-gradient(90deg, #F04E83, #7138CE) !important;
    border: 2px solid white !important;
    min-height: 65px !important;
}

.st-key-start button p {
    color: white !important;
    font-size: 20px !important;
}

.st-key-menu_darurat button {
    background: #F04E67 !important;
}

.st-key-menu_darurat button p {
    color: white !important;
}

.st-key-cat_0 button { background: #FFB83F; }
.st-key-cat_1 button { background: #13B9A6; }
.st-key-cat_2 button { background: #F47EB2; }
.st-key-cat_3 button { background: #558BEA; }
.st-key-cat_4 button { background: #9D77E9; }
.st-key-cat_5 button { background: #FF825C; }
.st-key-cat_6 button { background: #8D9DF5; }
.st-key-cat_7 button { background: #E88BC7; }

.st-key-back_menu button {
    background: #FFB83F !important;
    color: #30204D !important;
    border: 2px solid white !important;
}

.st-key-back_menu button p {
    color: #30204D !important;
}

.selected-message {
    background: linear-gradient(120deg, #FFE17A, #FFB3D1);
    padding: 18px;
    border-radius: 18px;
    margin: 12px 0;
}

.selected-message p {
    color: #30204D;
    font-size: 22px;
    font-weight: bold;
}

.emergency {
    background: linear-gradient(120deg, #F04E67, #FF815F);
    padding: 18px;
    border-radius: 18px;
    margin-bottom: 15px;
}

.emergency h2, .emergency p {
    color: white;
}

.note {
    background: #FFFFFF20;
    border: 1px solid #FFFFFF35;
    border-radius: 13px;
    padding: 12px;
    margin: 10px 0;
    color: white;
}

.footer {
    text-align: center;
    color: #E3CFFB;
    padding: 20px 5px;
}

.stTextInput input, .stTextArea textarea {
    background: white;
    color: #30204D;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 5. SISTEM FAVORIT
# ==========================================

def baca_favorit():
    if os.path.exists(FILE_FAVORIT):
        try:
            with open(FILE_FAVORIT, "r", encoding="utf-8") as file:
                hasil = json.load(file)
                return hasil if isinstance(hasil, list) else []
        except (json.JSONDecodeError, OSError):
            return []
    return []


def simpan_favorit():
    with open(FILE_FAVORIT, "w", encoding="utf-8") as file:
        json.dump(
            st.session_state.favorit,
            file,
            ensure_ascii=False,
            indent=4
        )


# ==========================================
# 6. SESSION STATE
# ==========================================

if "halaman" not in st.session_state:
    st.session_state.halaman = "beranda"

if "pesan" not in st.session_state:
    st.session_state.pesan = ""

if "audio" not in st.session_state:
    st.session_state.audio = None

if "error" not in st.session_state:
    st.session_state.error = ""

if "favorit" not in st.session_state:
    st.session_state.favorit = baca_favorit()


# ==========================================
# 7. FUNGSI SUARA
# ==========================================

def pilih_pesan(teks):
    st.session_state.pesan = teks
    st.session_state.audio = None
    st.session_state.error = ""

    try:
        audio = BytesIO()
        suara = gTTS(text=teks, lang="id")
        suara.write_to_fp(audio)
        st.session_state.audio = audio.getvalue()

    except Exception:
        st.session_state.error = (
            "Suara gagal dibuat. Periksa koneksi internet."
        )


# ==========================================
# 8. TAMPILKAN PESAN TERPILIH
# ==========================================

def tampilkan_pesan():

    pesan = st.session_state.pesan

    if not pesan:
        return

    st.markdown(
        f"""
        <div class="selected-message">
            <b>💬 PESAN YANG DIPILIH</b>
            <p>{escape(pesan)}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.session_state.audio:
        st.caption("🔊 Dengarkan pesanmu")
        st.audio(
            st.session_state.audio,
            format="audio/mp3",
            autoplay=True
        )

    elif st.session_state.error:
        st.error(st.session_state.error)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⭐ Simpan Favorit", key="save_fav"):
            if pesan not in st.session_state.favorit:
                st.session_state.favorit.append(pesan)
                simpan_favorit()
                st.success("Pesan berhasil disimpan!")
            else:
                st.info("Pesan sudah ada di favorit.")

    with col2:
        if st.button("🗑️ Hapus Pesan", key="clear_msg"):
            st.session_state.pesan = ""
            st.session_state.audio = None
            st.rerun()


# ==========================================
# 9. FUNGSI TOMBOL KEMBALI
# ==========================================

def tombol_kembali():

    if st.button("⬅️ KEMBALI KE MENU", key="back_menu"):
        st.session_state.halaman = "menu"
        st.session_state.pesan = ""
        st.session_state.audio = None
        st.rerun()


# ==========================================
# 10. HALAMAN BERANDA
# ==========================================

if st.session_state.halaman == "beranda":

    st.markdown("""
    <div class="hero">
        <h1>💬 KOMUNIKA</h1>
        <h2>Hai, teman! 👋</h2>
        <h2 style="color:#FFE17A">
            Ayo sampaikan pesanmu!
        </h2>
        <p>
            Cara mudah berkomunikasi kapan pun
            kamu membutuhkan.
        </p>
        <h1 style="text-align:right">🗣️ 💬 ✨ 🌈</h1>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        "<h3 style='text-align:center'>"
        "✨ Apa yang bisa dilakukan KOMUNIKA?</h3>",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card pink">
            <h2>🔊</h2>
            <p>Suara Otomatis</p>
            Pesanmu bisa dibacakan.
        </div>
        <div class="info-card yellow">
            <h2>✍️</h2>
            <p>Pesan Sendiri</p>
            Tulis kalimatmu sendiri.
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card green">
            <h2>⭐</h2>
            <p>Pesan Favorit</p>
            Simpan kalimat penting.
        </div>
        <div class="info-card blue">
            <h2>🆘</h2>
            <p>Bantuan Darurat</p>
            Temukan pesan pertolongan.
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        "<div class='note' style='text-align:center'>"
        "💜 Setiap orang berhak untuk didengar."
        "</div>",
        unsafe_allow_html=True
    )

    if st.button("🚀 MULAI SEKARANG", key="start"):
        st.session_state.halaman = "menu"
        st.rerun()


# ==========================================
# 11. HALAMAN MENU UTAMA
# ==========================================

elif st.session_state.halaman == "menu":

    st.markdown("""
    <div class="hero">
        <h1>💬 KOMUNIKA</h1>
        <h3>Apa yang ingin kamu sampaikan?</h3>
        <p>Pilih kategori komunikasi di bawah ini ✨</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🏠 KEMBALI KE BERANDA", key="go_home"):
        st.session_state.halaman = "beranda"
        st.rerun()

    st.markdown("""
    <div class="emergency">
        <h2>🆘 BUTUH BANTUAN SEGERA?</h2>
        <p>Pilih pesan darurat untuk meminta pertolongan.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🆘 BUKA MENU DARURAT", key="menu_darurat"):
        st.session_state.halaman = "🆘 Darurat"
        st.session_state.pesan = ""
        st.rerun()

    st.subheader("🌈 Kategori Komunikasi")

    kategori = [
        "🚌 Transportasi",
        "🛍️ Belanja & Memesan",
        "🍽️ Makanan & Minuman",
        "🏥 Kesehatan",
        "🚻 Kebutuhan Pribadi",
        "💭 Perasaan",
        "👥 Percakapan",
        "📍 Bertanya & Informasi"
    ]

    kolom = st.columns(2)

    for i, nama in enumerate(kategori):
        with kolom[i % 2]:
            if st.button(nama, key=f"cat_{i}"):
                st.session_state.halaman = nama
                st.session_state.pesan = ""
                st.session_state.audio = None
                st.rerun()

    col1, col2 = st.columns(2)

    with col1:
        if st.button("✍️ PESAN SENDIRI", key="custom_menu"):
            st.session_state.halaman = "Pesan Sendiri"
            st.session_state.pesan = ""
            st.rerun()

    with col2:
        if st.button("⭐ PESAN FAVORIT", key="favorite_menu"):
            st.session_state.halaman = "Pesan Favorit"
            st.session_state.pesan = ""
            st.rerun()


# ==========================================
# 12. HALAMAN PILIHAN KATEGORI
# ==========================================

elif st.session_state.halaman in data:

    halaman = st.session_state.halaman

    # TOMBOL KEMBALI SELALU DI ATAS
    tombol_kembali()

    st.markdown("---")

    if halaman == "🆘 Darurat":
        st.markdown("""
        <div class="emergency">
            <h2>🆘 PESAN DARURAT</h2>
            <p>Pilih pesan yang sesuai dengan keadaanmu.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(
            f"""
            <div class="hero">
                <h1>{escape(halaman)}</h1>
                <p>Pilih kalimat yang ingin kamu sampaikan.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    # PILIHAN KALIMAT LANGSUNG MUNCUL
    kolom = st.columns(2)

    for i, teks in enumerate(data[halaman]):
        with kolom[i % 2]:
            if st.button(teks, key=f"phrase_{i}"):
                pilih_pesan(teks)
                st.rerun()

    # TEMPLATE KALIMAT ISIAN
    if halaman in template:

        st.markdown("---")
        st.subheader("✍️ Buat Kalimat Sendiri")

        label, contoh, pola = template[halaman]

        isi = st.text_input(
            label,
            placeholder=contoh,
            key=f"input_{halaman}"
        )

        if st.button("Buat Kalimat", key="make_template"):
            if isi.strip():
                pilih_pesan(pola.format(isi.strip()))
                st.rerun()
            else:
                st.warning("Isi terlebih dahulu.")

    tampilkan_pesan()


# ==========================================
# 13. HALAMAN PESAN SENDIRI
# ==========================================

elif st.session_state.halaman == "Pesan Sendiri":

    tombol_kembali()

    st.markdown("""
    <div class="hero">
        <h1>✍️ Pesan Sendiri</h1>
        <p>Tulis pesan yang ingin kamu sampaikan.</p>
    </div>
    """, unsafe_allow_html=True)

    teks_baru = st.text_area(
        "Tuliskan pesanmu:",
        placeholder="Contoh: Saya ingin bertemu ibu.",
        height=120
    )

    if st.button("🔊 Sampaikan Pesan", key="speak_custom"):
        if teks_baru.strip():
            pilih_pesan(teks_baru.strip())
            st.rerun()
        else:
            st.warning("Tulis pesan terlebih dahulu.")

    tampilkan_pesan()


# ==========================================
# 14. HALAMAN PESAN FAVORIT
# ==========================================

elif st.session_state.halaman == "Pesan Favorit":

    tombol_kembali()

    st.markdown("""
    <div class="hero">
        <h1>⭐ Pesan Favorit</h1>
        <p>Kalimat yang sudah kamu simpan.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.favorit:

        for i, teks in enumerate(st.session_state.favorit):

            col1, col2 = st.columns([4, 1])

            with col1:
                if st.button(teks, key=f"favorite_{i}"):
                    pilih_pesan(teks)
                    st.rerun()

            with col2:
                if st.button("❌", key=f"delete_fav_{i}"):
                    st.session_state.favorit.pop(i)
                    simpan_favorit()
                    st.rerun()

        tampilkan_pesan()

    else:
        st.info("Belum ada pesan favorit.")


# ==========================================
# 15. FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    <h3>💜 KOMUNIKA</h3>
    <b>Setiap suara memiliki arti.</b><br>
    Setiap pesan layak didengar.
</div>
""", unsafe_allow_html=True)
