import pandas as pd


def clean_reviews(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia el dataset de reseñas:
    - elimina duplicados
    - elimina filas sin score
    - crea la columna review_length
    """
    df_clean = df.copy()

    df_clean = df_clean.drop_duplicates()

    df_clean = df_clean.dropna(subset=["review/score"])

    df_clean["review_length"] = df_clean["review/text"].astype(str).apply(len)

    return df_clean
