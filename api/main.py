# main.py

from infrastructure.api.coin_gecko_api import CoinGeckoAPI
from infrastructure.persistence.excel_repository import ExcelRepository
from datetime import datetime
import pandas as pd
import os

def main():
    print("=== COINGECKO API SCRAPER ===\n")

    print("Opções de extração de dados:")
    print("1. Todas as moedas (100)")
    print("2. Número limitado de moedas (5,10,20, etc.)")
    print("3. Filtrar moedas por sigla (ex: BTC, ETH)")
    choice = input("Escolha uma opção (1 | 2 | 3): ").strip()

    limit = 100
    symbols = None
    tipo_extracao = "Todas as moedas da página (100)"

    if choice == "2":
        limit = int(input("Quantas moedas deseja extrair? (máx. 100): "))
        tipo_extracao = f"Limite definido: {limit} moedas"
    elif choice == "3":
        symbols = [s.strip().upper() for s in input("Informe as siglas separadas por vírgula: ").split(",")]
        tipo_extracao = f"Filtragem por siglas: {', '.join(symbols)}"

    print("\nFormatos de saída:")
    print("1. XLSX (Excel)")
    print("2. CSV")
    fmt_choice = input("Escolha o formato (1 | 2): ").strip()
    output_format = "xlsx" if fmt_choice == "1" else "csv"
    print("Extraindo dados, por favor aguarde...")
    os.makedirs("output/dados", exist_ok=True)
    os.makedirs("output/logs", exist_ok=True)

    timestamp = datetime.now().strftime("%d%m%Y_%H%M%S")
    log_path = f"output/logs/log_execucao_{timestamp}.txt"

    api = CoinGeckoAPI()
    repo = ExcelRepository()

    try:
        coins, not_found = api.collect(limit, symbols)
        repo.save(coins, output_format, timestamp)

        log_content = [
            "=== LOG DE EXECUÇÃO COINGECKO API ===",
            f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}",
            f"Tipo de extração: {tipo_extracao}",
            f"Formato de saída: {output_format.upper()}",
            f"Total de moedas extraídas: {len(coins)}",
            f"Arquivo gerado em: output/dados/coins_scraping_{timestamp}.{output_format}",
        ]

        if not_found:
            log_content.append(f"Siglas não encontradas: {', '.join(not_found)}")

        log_content.append("Status: SUCESSO ✅")

        with open(log_path, "w", encoding="utf-8") as f:
            f.write("\n".join(log_content))

        print(f"\n📝 Log de execução salvo em: {log_path}")

        if not_found:
            pd.DataFrame({"Siglas não encontradas": not_found}).to_csv(
                f"output/logs/erros_siglas_{timestamp}.csv", index=False, encoding="utf-8"
            )
            print(f"⚠️ Siglas não encontradas: {', '.join(not_found)}")

        print(f"\nColetas realizadas: {len(coins)} moedas")
        print(f"🕒 Execução concluída com sucesso em {timestamp}")

    except Exception as e:
        with open(log_path, "w", encoding="utf-8") as f:
            f.write(f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
            f.write(f"Status: ERRO ❌\n")
            f.write(f"Mensagem: {str(e)}\n")
        print(f"\n❌ Erro durante a execução! Verifique o log em {log_path}")


if __name__ == "__main__":
    main()
