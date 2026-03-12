import logging
import warnings
import argparse
import os
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from src.data.make_dataset import load_reviews, load_books, save_processed_data
from src.features.build_features import clean_reviews


RAW_REVIEWS_PATH = "data/raw/archive/Books_rating.csv"
RAW_BOOKS_PATH = "data/raw/archive/books_data.csv"
OUTPUT_PATH = "data/processed/amazon_reviews_clean.csv"


def run_full_pipeline() -> None:
    """
    Ejecuta el pipeline ETL completo.
    """
    print("Iniciando pipeline ETL...")

    print("Extrayendo datos...")
    reviews = load_reviews(RAW_REVIEWS_PATH)
    books = load_books(RAW_BOOKS_PATH)

    print(f"Dimensión de reviews: {reviews.shape}")
    print(f"Dimensión de books: {books.shape}")

    print("Transformando datos...")
    reviews_clean = clean_reviews(reviews)

    print(f"Dimensión de reviews limpias: {reviews_clean.shape}")

    print("Guardando datos procesados...")
    os.makedirs("data/processed", exist_ok=True)
    save_processed_data(reviews_clean, OUTPUT_PATH)

    print(f"Archivo generado en: {OUTPUT_PATH}")
    print("Pipeline ejecutado correctamente.")


def main():
    parser = argparse.ArgumentParser(description="Pipeline ETL de Amazon Books Reviews")
    parser.add_argument(
        "--mode",
        type=str,
        default="full",
        choices=["full"],
        help="Modo de ejecución del pipeline"
    )

    args = parser.parse_args()

    if args.mode == "full":
        run_full_pipeline()


if __name__ == "__main__":
    main()
