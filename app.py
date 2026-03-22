import streamlit as st

# Sayfa başlığı
st.title("Merhaba Streamlit! 🚀")

# Normal bir metin
st.write("Bu benim kendi bilgisayarımda çalışan ilk web uygulamam.")

# Basit bir etkileşimli araç (Kullanıcıdan veri alma)
isim = st.text_input("Adınız nedir?")

# Eğer kullanıcı bir isim girdiyse ekrana yazdır
if isim:
    st.success(f"Hoş geldin, {isim}! Kurulumu başarıyla tamamladın.")
    st.divider() # Araya şık bir çizgi çeker

# --- VERİ TABLOSU ---
st.subheader("📊 Haftalık Satış Verileri")

# Basit bir veri seti oluşturalım
veri = {
    "Günler": ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"],
    "Satış Adedi": [120, 150, 90, 200, 180]
}

# Veriyi tabloda gösterelim
st.dataframe(veri)

# --- ÇİZGİ GRAFİK ---
st.subheader("📈 Satış Trendi")

# Sadece satış rakamlarını grafiğe dökelim
satis_rakamlari = [120, 150, 90, 200, 180]
st.line_chart(satis_rakamlari)
# --- RESİM EKLEME ---
st.subheader("🖼️ Sayfamıza Renk Katalım")

# Resmi ekrana basıyoruz
st.image("Cafemarkt_Dunya_Web_Logo.jpg", caption="İşte uygulamamdaki ilk fotoğraf!", use_container_width=True)
# --- YAN MENÜ (SIDEBAR) EKLENTİSİ ---
st.sidebar.title("⚙️ Kontrol Paneli")
st.sidebar.write("Menü seçenekleri burada yer alır.")

# Sidebar içine bir açılır menü (selectbox) ekleyelim
secim = st.sidebar.selectbox(
    "Hangi sekmeyi görmek istersiniz?",
    ["Ana Sayfa", "Hakkımızda", "İletişim"]
)

# Kullanıcının seçimine göre ana ekranda farklı renkli mesajlar gösterelim
if secim == "Ana Sayfa":
    st.info("📌 Şu an Ana Sayfa'dasınız. Burası uygulamanın merkezi!")
elif secim == "Hakkımızda":
    st.warning("💡 Bu uygulama Streamlit öğrenmek için geliştirilmiştir.")
elif secim == "İletişim":
    st.success("✉️ Bana ulaşmak için: ornek@email.com")