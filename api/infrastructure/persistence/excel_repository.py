# infrastructure/persistence/excel_repository.py

import os
import pandas as pd

class ExcelRepository:
    def save(self, coins, output_format, timestamp):
        if not coins:
            print("⚠️ Nenhum dado para salvar.")
            return

        os.makedirs("output/dados", exist_ok=True)
        os.makedirs("output/logs", exist_ok=True)

        df = pd.DataFrame([coin.to_dict() for coin in coins])

        filename = f"output/dados/coins_scraping_{timestamp}.{output_format}"

        if output_format == "csv":
            df.to_csv(filename, index=False, encoding="utf-8-sig")
        else:
            df.to_excel(filename, index=False, engine="openpyxl")

##        print(f"\n✅ Dados salvos em {filename}")
