import pandas as pd
import re

def clean_text(text):
    if pd.isna(text):
        return ""
    text = str(text).lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def clean_google_review(df_raw):

    df = df_raw[[
        "wiI7pd",
        "d4r55"
    ]].copy()

    df.rename(columns={
        "wiI7pd": "review",
        "d4r55": "reviewer_name"
    }, inplace=True)

    df["review_clean"] = df["review"].apply(clean_text)
    df["reviewer_name_clean"] = df["reviewer_name"].apply(clean_text)

    df = df[df["review_clean"] != ""]

    df_final = df[[
        "reviewer_name_clean",
        "review_clean"
    ]]

    return df_final