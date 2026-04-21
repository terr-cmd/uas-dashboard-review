import pandas as pd
import re

# ======================
# CLEAN TEXT (CELL 6)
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
# MAIN CLEANING FUNCTION
# ======================
def clean_tripadvisor_review(df_raw):

    # ======================
    # CELL 4
    # ======================
    df = df_raw[[
        "BMQDV",     # username
        "biGQs 9",   # tanggal
        "biGQs 3"    # review
    ]].copy()

    df.rename(columns={
        "BMQDV": "username",
        "biGQs 5": "tanggal",   # tetap sesuai colab (walaupun aneh, kita tidak ubah)
        "biGQs 3": "review_body"
    }, inplace=True)

    # ======================
    # CELL 5
    # ======================
    if 'biGQs 9' in df.columns and 'tanggal' not in df.columns:
        df.rename(columns={"biGQs 9": "tanggal"}, inplace=True)

    df["tanggal"] = df["tanggal"].str.replace("Ditulis pada", "", regex=False)
    df["tanggal"] = df["tanggal"].str.strip()

    # ======================
    # CELL 6
    # ======================
    df["review_body_clean"] = df["review_body"].apply(clean_text)

    # ======================
    # CELL 7
    # ======================
    df = df[df["review_body_clean"] != ""]

    # ======================
    # CELL 8
    # ======================
    df_final = df[[
        "username",
        "tanggal",
        "review_body_clean"
    ]]

    return df_final