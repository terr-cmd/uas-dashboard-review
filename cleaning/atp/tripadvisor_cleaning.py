import pandas as pd
import re

# ======================
# CLEAN TEXT
# ======================
def clean_text(text):
    if pd.isna(text):
        return ""
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

# ======================
# EXTRACT RATING
# ======================
def extract_rating(text):
    if pd.isna(text):
        return None
    match = re.search(r"([1-5])", str(text))
    return int(match.group(1)) if match else None

# ======================
# MAIN FUNCTION
# ======================
def clean_tripadvisor_atp(df_raw):

    # CELL 4
    df = df_raw[[
        "BMQDV",
        "biGQs 5",
        "biGQs 3",
        "evwcZ"
    ]].copy()

    df.rename(columns={
        "BMQDV": "username",
        "biGQs 5": "tanggal",
        "biGQs 3": "review_body",
        "evwcZ": "rating_text"
    }, inplace=True)

    # CELL 5 (tanggal cleaning)
    df["tanggal"] = df["tanggal"].astype(str)
    df["tanggal"] = df["tanggal"].str.replace("Ditulis pada", "", regex=False)
    df["tanggal"] = df["tanggal"].str.replace("\xa0", " ", regex=True)
    df["tanggal"] = df["tanggal"].str.strip()

    bulan_mapping = {
        "Januari": "January",
        "Februari": "February",
        "Maret": "March",
        "April": "April",
        "Mei": "May",
        "Juni": "June",
        "Juli": "July",
        "Agustus": "August",
        "September": "September",
        "Oktober": "October",
        "November": "November",
        "Desember": "December"
    }

    for indo, eng in bulan_mapping.items():
        df["tanggal"] = df["tanggal"].str.replace(indo, eng)

    df["tanggal"] = pd.to_datetime(df["tanggal"], errors="coerce")
    df["tahun"] = df["tanggal"].dt.year

    # CELL 6 & 8
    df["review_body_clean"] = df["review_body"].apply(clean_text)

    # CELL 7
    df["rating"] = df["rating_text"].apply(extract_rating)

    # CELL 10
    df = df[
        (df["review_body_clean"] != "") &
        (df["tanggal"].notna())
    ]

    # CELL 11
    df_final = df[[
        "username",
        "tanggal",
        "tahun",
        "review_body_clean",
        "rating"
    ]]

    return df_final