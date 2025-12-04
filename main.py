import pandas as pd
from utils.extract import scrape_products
from utils.transform import transform_data
from utils.load import load_to_csv, load_to_google_sheets, load_to_postgresql

def main():
    # === EXTRACT ===
    base_url = "https://fashion-studio.dicoding.dev/"
    extracted_data = scrape_products(base_url)

    if not extracted_data:
        print("[ERROR] Gagal mengekstrak data dari website.")
        return

    df_extracted = pd.DataFrame(extracted_data)
    extract_path = "fashion_studio_products.csv"
    df_extracted.to_csv(extract_path, index=False)
    print(f"[Extract] Data berhasil disimpan ke {extract_path}")

    # === TRANSFORM ===
    transformed_df = transform_data(extract_path)
    transform_path = "fashion_studio_clean.csv"
    transformed_df.to_csv(transform_path, index=False)
    print(f"[Transform] Data berhasil disimpan ke {transform_path}")

    # === LOAD ===
    output_csv = "product.csv"
    spreadsheet_id = "1cGPItDWxba-J31vUcChxFXLPWzvtp3AMEmEYqWfczVs"
    worksheet_name = "product"
    creds_path = "google-sheets-api.json"  

    load_to_csv(transformed_df, output_csv)
    load_to_google_sheets(transformed_df, spreadsheet_id, worksheet_name, creds_path)
    load_to_postgresql(transformed_df)

if __name__ == "__main__":
    main()