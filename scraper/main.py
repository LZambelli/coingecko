from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from infrastructure.web.coingecko_scraper import CoinGeckoScraper
from infrastructure.persistence.excel_repository import ExcelRepository
from datetime import datetime
import pandas as pd
import os
import time
import traceback


def main():
    print("Opções de extração de dados: ")
    print("1. Todas as moedas da página (100 moedas)")
    print("2. Número limitado de moedas (5,10,20, etc.)")
    print("3. Filtrar moedas por sigla (ex: BTC, ETH)")

    choice = input("Escolha uma opção (1 | 2 | 3): ").strip()

    limit = 100
    symbols = None
    user_symbols = []
    mode_desc = ""

    if choice == "1":
        mode_desc = "Todas as moedas da página (100 moedas)"
    elif choice == "2":
        limit = int(input("Informe o número de moedas (ex: 5, 10, 20): ").strip())
        mode_desc = f"Número limitado ({limit})"
    elif choice == "3":
        raw_symbols = input("Informe as siglas separadas por vírgula (ex: BTC,ETH): ").strip()
        symbols = [s.strip().upper() for s in raw_symbols.split(",") if s.strip()]
        user_symbols = symbols.copy()
        limit = len(symbols)
        mode_desc = f"Filtragem por siglas ({', '.join(symbols)})"
    else:
        print("❌ Opção inválida.")
        return

    print("\nFormatos de saída disponíveis: ")
    print("1. XLSX (Excel)")
    print("2. CSV")
    format_choice = input("Escolha o formato de saída (1 | 2): ").strip()
    output_format = "xlsx" if format_choice == "1" else "csv"

    print("Extraindo dados, por favor aguarde...")
    # Gera timestamp
    timestamp = datetime.now().strftime("%d%m%Y_%H%M%S")

    # Estrutura de pastas
    base_output = "output"
    data_dir = os.path.join(base_output, "dados")
    logs_dir = os.path.join(base_output, "logs")
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(logs_dir, exist_ok=True)

    output_filename = f"coins_scraping_{timestamp}.{output_format}"
    error_filename = f"log_erros_siglas_{timestamp}.csv"
    log_filename = f"log_execucao_{timestamp}.txt"

    output_path = os.path.join(data_dir, output_filename)
    error_path = os.path.join(logs_dir, error_filename)
    log_path = os.path.join(logs_dir, log_filename)

    start_time = time.time()
    error_message = None
    coins = []
    not_found = []

    # Configura ChromeDriver
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    driver = webdriver.Chrome(service=Service(), options=chrome_options)

    try:
        scraper = CoinGeckoScraper(driver)
        coins = scraper.collect(limit=limit, symbols=symbols)

        # Salvar dados
        repository = ExcelRepository(output_dir=data_dir)
        repository.save(coins, filename=output_filename)

        print(f"\n✅ Dados salvos em {output_path}")
        print(f"Coletas realizadas: {len(coins)} moedas")

        # Verificar siglas não encontradas
        if choice == "3" and user_symbols:
            found_symbols = [c.symbol.upper() for c in coins]
            not_found = [s for s in user_symbols if s.upper() not in found_symbols]
            if not_found:
                pd.DataFrame({"Siglas não encontradas": not_found}).to_csv(
                    error_path, index=False, encoding="utf-8-sig"
                )
                print(f"\n⚠️ Algumas siglas não foram encontradas: {', '.join(not_found)}")
                print(f"📝 Log de erros salvo em: {error_path}")

    except Exception as e:
        error_message = traceback.format_exc()
        print("\n❌ Erro durante a execução:")
        print(error_message)

    finally:
        driver.quit()

        # Sempre gera o log de execução, mesmo com erro
        end_time = time.time()
        elapsed = end_time - start_time

        log_content = [
            f"==== LOG DE EXECUÇÃO ====",
            f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}",
            f"Modo de coleta: {mode_desc}",
            f"Número de moedas coletadas: {len(coins)}",
            f"Formato de saída: {output_format.upper()}",
            f"Arquivo de saída: {output_filename if coins else 'NÃO GERADO'}",
            "",
        ]

        if coins:
            log_content.append("=== Moedas coletadas ===")
            log_content.extend([f"- {c.rank}. {c.name} ({c.symbol})" for c in coins])
            log_content.append("")

        if not_found:
            log_content.append("=== Siglas não encontradas ===")
            log_content.extend([f"- {s}" for s in not_found])
            log_content.append("")

        if error_message:
            log_content.append("=== ERRO DURANTE EXECUÇÃO ===")
            log_content.append(error_message)

        log_content.extend([
            "",
            f"Tempo total de execução: {elapsed:.2f} segundos",
            "==========================="
        ])

        with open(log_path, "w", encoding="utf-8") as f:
            f.write("\n".join(log_content))

        print(f"\n📘 Log de execução salvo em: {log_path}")


if __name__ == "__main__":
    main()
