import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
from cleaning.atp.tripadvisor_cleaning import clean_tripadvisor_atp

st.title("Dashboard Analitika Perilaku & Tren")
st.write("Analisis Review TripAdvisor")


# CLEANING APT
st.header(" Data Cleaning (TripAdvisor - APT)")

st.info("""
Cleaning ini merupakan contoh proses.
Pada implementasi asli, cleaning dilakukan pada banyak file
dengan struktur kolom yang bervariasi.
""")

if st.button("Proses Cleaning TripAdvisor APT"):

    df_raw = pd.read_csv("data/raw/tripadvisor_ATP.csv")

    st.write("Ukuran data awal:", df_raw.shape)
    st.dataframe(df_raw.head())

    df_clean = clean_tripadvisor_atp(df_raw)

    st.write("Jumlah data setelah cleaning:", len(df_clean))

    st.subheader("Hasil Cleaning")
    st.dataframe(df_clean.head())

    # DOWNLOAD
    csv = df_clean.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Hasil Cleaning APT",
        data=csv,
        file_name="tripadvisor_clean_atp.csv",
        mime="text/csv"
    )

st.markdown("---")


# INPUT (DROPDOWN)
data_files = {
    "Dataset APT": "data/process/ATP_data.xlsx",
    "Dataset MDB": "data/process/MDB_data.xlsx"
}

selected_file = st.selectbox("Pilih Dataset", list(data_files.keys()))

if selected_file:

    # ======================
    # CELL 2
    # ======================
    df = pd.read_excel(data_files[selected_file])
    st.write("Ukuran data:", df.shape)
    st.dataframe(df.head())

    # ======================
    # CELL 3
    # ======================
    df["tanggal"] = pd.to_datetime(df["tanggal"], errors="coerce")
    st.write("Tanggal null:", df["tanggal"].isna().sum())

    df["tahun"] = df["tanggal"].dt.year
    df["bulan"] = df["tanggal"].dt.to_period("M")

    # ======================
    # CELL 4 (LEXICON)
    # ======================
    positive_words = [
        "enak", "lezat", "mantap", "bagus", "ramah",
        "cepat", "recommended", "puas", "nikmat",
        "top", "fresh", "terbaik", "suka", "murah", "bersih",
        "sopan","banyak","must try","worth it","sepadan","terkenal",
        "ramah","favorit","senang","recommend","terjangkau",
        "worth","bagus","nyaman","selera","cocok","profesional",
        "idaman","lembut","memuaskan","wajib"
    ]

    negative_words = [
        "mahal", "lama", "buruk", "kecewa", "parah",
        "dingin", "kotor", "biasa", "overprice",
        "antri", "keras", "gaenak","kasar","dikit",
        "lambat","jorok","kecewa","jelek","marah",
        "panas","kotor","bau"
    ]

    negation_words = [
        "tidak", "tak", "bukan", "kurang", "ga", "gak",
    ]

    intensifier_words = [
        "sangat", "banget", "sekali", "amat", "terlalu",
    ]

    # ======================
    # CELL 5
    # ======================
    def lexicon_with_intensifier(text):
        words = str(text).split()
        score = 0
        i = 0

        while i < len(words):
            word = words[i]
            multiplier = 1

            if word in intensifier_words and i + 1 < len(words):
                multiplier = 2
                word = words[i + 1]
                i += 1

            if word in negation_words and i + 1 < len(words):
                next_word = words[i + 1]
                if next_word in positive_words:
                    score -= 1
                    i += 2
                    continue
                elif next_word in negative_words:
                    score += 1
                    i += 2
                    continue

            if word in positive_words:
                score += 1 * multiplier
            elif word in negative_words:
                score -= 1 * multiplier

            i += 1

        return score

    # ======================
    # CELL 6
    # ======================
    if st.button("Proses Analisis"):

        df["sentiment_score"] = df["review_body_clean"].apply(lexicon_with_intensifier)

        def label_sentiment(score):
            if score > 0:
                return "Positif"
            elif score < 0:
                return "Negatif"
            else:
                return "Netral"

        df["sentiment_label"] = df["sentiment_score"].apply(label_sentiment)

        st.subheader("Hasil Data")
        st.dataframe(df.head())

        # ======================
        # CELL 7
        # ======================
        st.subheader("Jumlah Sentimen")
        st.write(df["sentiment_label"].value_counts())

        # ======================
        # CELL 8 - TREND
        # ======================
        st.subheader("Tren Sentimen per Bulan")

        trend_bulanan = df.groupby(["bulan","sentiment_label"]).size().unstack().fillna(0)

        fig1, ax1 = plt.subplots(figsize=(10,5))
        trend_bulanan.plot(ax=ax1)
        ax1.set_title("Tren Sentimen per Bulan")
        ax1.set_xlabel("Bulan")
        ax1.set_ylabel("Jumlah Review")
        st.pyplot(fig1)

        # ======================
        # CELL 9 - AVG SCORE
        # ======================
        st.subheader("Rata-rata Skor Sentimen")

        avg_score_trend = df.groupby("bulan")["sentiment_score"].mean()

        fig2, ax2 = plt.subplots(figsize=(10,5))
        avg_score_trend.plot(ax=ax2)
        ax2.set_title("Rata-rata Skor Sentimen per Bulan")
        st.pyplot(fig2)

        # ======================
        # CELL 10 - TOP USER
        # ======================
        st.subheader("Top User")
        top_user = df["username"].value_counts().head(5)
        st.write(top_user)

        # ======================
        # CELL 11 - RATING
        # ======================
        if "rating" in df.columns:
            st.subheader("Rating vs Sentiment")
            rating_sentiment = pd.crosstab(df["rating"], df["sentiment_label"])
            st.write(rating_sentiment)

        # ======================
        # CELL 13 - WORD FREQUENCY
        # ======================
        st.subheader("Top Kata")

        all_words = " ".join(df["review_body_clean"]).split()
        word_freq = Counter(all_words)

        top_words = pd.DataFrame(word_freq.most_common(20), columns=["Kata", "Frekuensi"])
        st.dataframe(top_words)

        # ======================
        # CELL 14 - POSITIVE WORDS
        # ======================
        st.subheader("Top Kata Positif")

        positive_text = " ".join(df[df["sentiment_label"]=="Positif"]["review_body_clean"])
        positive_words_freq = Counter(positive_text.split())

        st.dataframe(pd.DataFrame(
            positive_words_freq.most_common(10),
            columns=["Kata Positif", "Frekuensi"]
        ))

        # ======================
        # CELL 15 - NEGATIVE WORDS
        # ======================
        st.subheader("Top Kata Negatif")

        negative_text = " ".join(df[df["sentiment_label"]=="Negatif"]["review_body_clean"])
        negative_words_freq = Counter(negative_text.split())

        st.dataframe(pd.DataFrame(
            negative_words_freq.most_common(10),
            columns=["Kata Negatif", "Frekuensi"]
        ))

        # ======================
        # CELL 16-17 - ASPEK
        # ======================
        aspek = {
            "Rasa": ["enak","lezat","nikmat","mantap","hambar"],
            "Harga": ["mahal","murah","worth","overprice"],
            "Pelayanan": ["ramah","cepat","lama","kasar"],
            "Tempat": ["bersih","kotor","nyaman","panas"]
        }

        def hitung_aspek(text):
            hasil = {key:0 for key in aspek}
            words = text.split()

            for word in words:
                for kategori, daftar_kata in aspek.items():
                    if word in daftar_kata:
                        hasil[kategori] += 1
            return pd.Series(hasil)

        df_aspek = df["review_body_clean"].apply(hitung_aspek)

        st.subheader("Distribusi Aspek")
        st.write(df_aspek.sum())

        # ======================
        # CELL 18-19 - ASPECT SENTIMENT
        # ======================
        def aspect_sentiment_analysis(text):
            words = text.split()
            result = {key:0 for key in aspek}

            for kategori, daftar_kata in aspek.items():
                for i, word in enumerate(words):

                    if word in daftar_kata:
                        window = words[max(0,i-3): i+4]

                        for w in window:
                            if w in positive_words:
                                result[kategori] += 1
                            elif w in negative_words:
                                result[kategori] -= 1

            return pd.Series(result)

        df_aspect_sentiment = df["review_body_clean"].apply(aspect_sentiment_analysis)

        st.subheader("Sentimen per Aspek")
        st.write(df_aspect_sentiment.sum())

        # ======================
        # CELL 20
        # ======================
        st.subheader("Bar Sentiment")
        st.bar_chart(df["sentiment_label"].value_counts())

        # ======================
        # CELL 21
        # ======================
        st.subheader("Bar Aspek")
        st.bar_chart(df_aspect_sentiment.sum())