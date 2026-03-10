import pandas as pd


def load_reviews(path: str) -> pd.DataFrame:
    """
    Carga el archivo CSV de reseñas de libros.
    """
    return pd.read_csv(path)


def load_books(path: str) -> pd.DataFrame:
    """
    Carga el archivo CSV con información de libros.
    """
    return pd.read_csv(path)


def save_processed_data(df: pd.DataFrame, output_path: str) -> None:
    """
    Guarda el dataframe procesado en la ruta indicada.
    """
    df.to_csv(output_path, index=False)
