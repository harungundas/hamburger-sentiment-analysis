import streamlit as st
from streamlit_extras.let_it_rain import rain

#kelimeleri tanımlıyoruz
emotion_lib= {
    "muhteşem": 3, "harika" : 3, "efsane" : 3,
    "lezzetli" : 2, "güzel" : 2,
    "iyi": 1,
    "kötü": -1,
    "tatsız": -2, "bayat" : -2,
    "rezalet" : -3, "iğrenç": -3 , "berbat" : -3
}
ters_ceviriciler = ["değil", "asla", "hiç", "yok"]

#Arayüz elemanlarını oluşturuyoruz
st.title("Hamburger Yorum Analizi")
st.write("Yemeğin nasıldı?")
kullanıcı_metni = st.text_input("Hamburger nasıldı?")

if st.button("Analiz Et"):
    if not kullanıcı_metni:
        st.warning("Lütfen bir şeyler yazın.")
    else:
        kelimeler = kullanıcı_metni.lower().split()
        toplam_skor = 0

    #Analiz Mantığı
    for i in range(len(kelimeler)):
        kelime = kelimeler[i]
        #gerksiz noktalama işaretleri
        kelime = kelime.strip(".,!?")

        if kelime in emotion_lib:
            puan = emotion_lib[kelime]

            #ters çevirici kontrolü
            # Eski mantık: puan *= -1
            # Yeni rafine mantık:
            if i + 1 < len(kelimeler) and kelimeler[i + 1] in ters_ceviriciler:
                if puan < 0:
                    puan = 0.5  # "İğrenç değil" -> Hafif pozitif veya nötr
                else:
                    puan = -0.5  # "Güzel değil" -> Hafif negatif

            toplam_skor += puan

    st.divider() # Araya çizgi ekleyelim

    if toplam_skor > 0:
        rain(
            emoji= "✅", font_size = 54, falling_speed= 2, animation_length= "3s"
        )
        st.success(f"**Harika! Pozitif Duygu:) Skoru {toplam_skor}**")
    elif toplam_skor < 0:
        st.error(f"**Üzgünüz, Negatif Duygu:( Skoru {toplam_skor}**")
    else:
        st.info("**Nötr veya Belirsiz.**")