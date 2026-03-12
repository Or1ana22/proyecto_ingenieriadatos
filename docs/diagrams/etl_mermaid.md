# Diagrama ETL - Amazon Books Reviews

```mermaid
flowchart TD
    A[Dataset Kaggle: Amazon Books Reviews] --> B[data/raw/archive/Books_rating.csv]
    A --> C[data/raw/archive/books_data.csv]

    B --> D[src/data/make_dataset.py - load_reviews()]
    C --> E[src/data/make_dataset.py - load_books()]

    D --> F[src/pipeline/main.py - run_full_pipeline()]
    E --> F

    F --> G[src/features/build_features.py - clean_reviews()]
    G --> H[Eliminar duplicados]
    H --> I[Eliminar nulos en review/score]
    I --> J[Crear columna review_length]

    J --> K[src/data/make_dataset.py - save_processed_data()]
    K --> L[data/processed/amazon_reviews_clean.csv]

    M[notebooks/01_eda_amazon_books.ipynb] -. EDA inicial .-> D

