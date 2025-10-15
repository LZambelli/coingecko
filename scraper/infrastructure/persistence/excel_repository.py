import pandas as pd
import os

class ExcelRepository:
    def __init__(self, output_dir="output"):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def save(self, coins, filename="coins.xlsx"):
        filepath = os.path.join(self.output_dir, filename)
        data = [coin.__dict__ for coin in coins]
        df = pd.DataFrame(data)

        # Detecta formato pela extensão do arquivo
        if filename.lower().endswith(".csv"):
            df.to_csv(filepath, index=False, encoding="utf-8-sig")
        else:
            df.to_excel(filepath, index=False)

##        print(f"✅ Arquivo salvo com sucesso em: {filepath}")
