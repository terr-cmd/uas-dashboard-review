import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# IMPORT CLEANING MODULE
from cleaning.mdb.google_cleaning import clean_google_review
from cleaning.mdb.tripadvisor_cleaning import clean_tripadvisor_review


# TITLE
st.title(" Manajemen Data Besar (MDB)")
st.write("Analisis Sentimen Review (Lexicon Based)")

# CLEANING DEMO
st.header(" Data Cleaning (Contoh Google Review)")

st.info("""
Cleaning ini merupakan contoh proses. Pada implementasi asli,
cleaning dilakukan pada banyak file dengan struktur kolom yang bervariasi
""")

if st.button("Proses Cleaning Google Review"):

    df_raw = pd.read_csv("data/raw/googlereview_MDB.csv")

    st.write("Ukuran data awal:", df_raw.shape)
    st.dataframe(df_raw.head())

    df_clean = clean_google_review(df_raw)

    st.write("Jumlah data setelah cleaning:", len(df_clean))

    st.subheader("Hasil Cleaning")
    st.dataframe(df_clean.head())

    # DOWNLOAD CLEANING
    csv_clean = df_clean.to_csv(index=False).encode("utf-8")

    st.download_button(
        label=" Download Hasil Cleaning",
        data=csv_clean,
        file_name="google_review_clean.csv",
        mime="text/csv"
    )

st.markdown("---")


# CLEANING TRIPADVISOR

st.header(" Data Cleaning (TripAdvisor)")

if st.button("Proses Cleaning TripAdvisor"):

    df_raw_trip = pd.read_csv("data/raw/tripadvisor_MDB.csv")

    st.write("Ukuran data awal:", df_raw_trip.shape)
    st.dataframe(df_raw_trip.head())

    df_clean_trip = clean_tripadvisor_review(df_raw_trip)

    st.write("Jumlah data setelah cleaning:", len(df_clean_trip))

    st.subheader("Hasil Cleaning TripAdvisor")
    st.dataframe(df_clean_trip.head())

    # DOWNLOAD
    csv_trip = df_clean_trip.to_csv(index=False).encode("utf-8")

    st.download_button(
        label=" Download Hasil Cleaning TripAdvisor",
        data=csv_trip,
        file_name="tripadvisor_clean.csv",
        mime="text/csv"
    )

st.markdown("---")




# PILIH DATA
data_files = {
    "Dataset MDB": "data/process/MDB_data.xlsx"
}

selected_file = st.selectbox("Pilih Dataset", list(data_files.keys()))

df = pd.read_excel(data_files[selected_file])

st.success(f"Dataset yang digunakan: {selected_file}")

st.subheader("Preview Data")
st.dataframe(df.head())


# LEXICON 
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

negation_words = ["tidak", "tak", "bukan", "kurang", "ga", "gak"]
intensifier_words = ["sangat", "banget", "sekali", "amat", "terlalu"]


# FUNCTION (IDENTIK)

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


# PROSES

if st.button("Proses Sentimen"):

    df["sentiment_score"] = df["review_body_clean"].apply(lexicon_with_intensifier)

    def label_sentiment(score):
        if score > 0:
            return "Positif"
        elif score < 0:
            return "Negatif"
        else:
            return "Netral"

    df["sentiment_label"] = df["sentiment_score"].apply(label_sentiment)

    st.subheader("Hasil Sentimen")
    st.dataframe(df.head())

    st.subheader("Jumlah Sentimen")
    st.write(df["sentiment_label"].value_counts())

    
    # VISUALISASI
    sentiment_counts = df['sentiment_label'].value_counts()
    sentiment_percentages = sentiment_counts / len(df) * 100

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(
        sentiment_percentages,
        labels=sentiment_percentages.index,
        autopct='%1.1f%%',
        startangle=90,
        colors=['#66b3ff','#99ff99','#ffcc99']
    )
    ax.set_title('Percentage Distribution of Sentiments')
    ax.axis('equal')

    st.pyplot(fig)

    
    # DOWNLOAD
    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label=" Download Hasil CSV",
        data=csv,
        file_name="hasil_sentiment.csv",
        mime="text/csv"
    )