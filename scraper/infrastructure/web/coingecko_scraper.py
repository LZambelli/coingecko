from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from domain.models import Coin

def _find_header_index(headers_texts, keywords):
    """Retorna o primeiro índice cujo header contém qualquer keyword da lista (case-insensitive)."""
    kws = [k.lower() for k in keywords]
    for i, h in enumerate(headers_texts):
        hl = (h or "").lower()
        for k in kws:
            if k in hl:
                return i
    return None

class CoinGeckoScraper:
    URL = "https://www.coingecko.com/"

    def __init__(self, driver, wait_timeout=15):
        self.driver = driver
        self.wait_timeout = wait_timeout

    def collect(self, limit=100, symbols=None):
        """
        limit: número máximo de moedas a coletar (default=100)
        symbols: lista de siglas (ex: ["BTC", "ETH"]) para filtrar
        """
        self.driver.get(self.URL)

        # espera até que a tabela exista
        wait = WebDriverWait(self.driver, self.wait_timeout)
        wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "table thead th")))
        wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "table tbody tr")))

        # lê os headers para descobrir índices reais das colunas
        ths = self.driver.find_elements(By.CSS_SELECTOR, "table thead th")
        headers = [th.text.strip() for th in ths]

        # heurísticas para localizar colunas
        idx_rank = _find_header_index(headers, ["#", "rank"])
        idx_name = _find_header_index(headers, ["coin", "name", "currency"])
        idx_price = _find_header_index(headers, ["price"])
        idx_h1 = _find_header_index(headers, ["1h"])
        idx_h24 = _find_header_index(headers, ["24h"])
        idx_d7 = _find_header_index(headers, ["7d"])
        # volume pode aparecer como "24h Volume" ou "24h Vol"
        idx_volume = _find_header_index(headers, ["volume", "24h volume", "24h vol"])
        idx_market = _find_header_index(headers, ["market", "market cap", "marketcap"])

        # fallback rígido: se não encontrar índices mínimos, tenta posições conhecidas
        # (essas são só guardas; o ideal é que headers sejam corretamente detectados)
        if idx_rank is None:
            idx_rank = 0
        if idx_name is None:
            idx_name = 1
        if idx_price is None:
            idx_price = 3
        if idx_h1 is None:
            idx_h1 = 4
        if idx_h24 is None:
            idx_h24 = 5
        if idx_d7 is None:
            idx_d7 = 6
        if idx_volume is None:
            # market and volume sometimes swapped; tentamos index 7
            idx_volume = 7
        if idx_market is None:
            idx_market = 8

        rows = self.driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
        coins = []
        collected = 0
        total_rows = len(rows)

        for i, row in enumerate(rows):
            # segurança: parar se já atingiu limit
            if collected >= limit:
                break

            try:
                cols = row.find_elements(By.TAG_NAME, "td")
                # garante que exista o índice mais alto que vamos usar
                max_needed_index = max(idx_rank, idx_name, idx_price, idx_h1, idx_h24, idx_d7, idx_volume, idx_market)
                if len(cols) <= max_needed_index:
                    # pula linha se não contém colunas suficientes
                    continue

                # extrai usando índices baseados no header
                rank = cols[idx_rank].text.strip()
                name_raw = cols[idx_name].text.strip()
                price = cols[idx_price].text.strip()
                h1 = cols[idx_h1].text.strip()
                h24 = cols[idx_h24].text.strip()
                d7 = cols[idx_d7].text.strip()
                volume_24h = cols[idx_volume].text.strip()
                marketcap = cols[idx_market].text.strip()

                # separa nome e sigla
                if "\n" in name_raw:
                    parts = [p.strip() for p in name_raw.split("\n") if p.strip()]
                    name = parts[0]
                    symbol = parts[-1] if len(parts) > 1 else ""
                else:
                    parts = name_raw.split()
                    if len(parts) == 1:
                        name = parts[0]
                        symbol = ""
                    else:
                        name = " ".join(parts[:-1])
                        symbol = parts[-1]

                # filtrar por símbolos se necessário
                if symbols and symbol.upper() not in [s.upper() for s in symbols]:
                    continue

                coin = Coin(
                    rank=rank,
                    name=name,
                    symbol=symbol,
                    price=price,
                    h1=h1,
                    h24=h24,
                    d7=d7,
                    volume_24h=volume_24h,
                    marketcap=marketcap
                )

                coins.append(coin)
                collected += 1

                # impressão de progresso simples
                if (collected % 10 == 0) or collected <= 5:
                    print(f"[{collected}/{limit}] coletado: {name} ({symbol})")

            except Exception as e:
                # não interrompe a execução por causa de uma linha problemática
                print(f"⚠️ Erro processando linha {i+1}: {e}")
                continue

        return coins
