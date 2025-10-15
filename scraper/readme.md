# 🪙 CoinGecko Web Scraper

Projeto de **Web Scraping** desenvolvido em **Python + Selenium**, com arquitetura modular e geração de logs, capaz de coletar informações de criptomoedas diretamente do site [CoinGecko](https://www.coingecko.com).

---

## 🚀 Funcionalidades

- Coleta as **100 principais criptomoedas** ou um subconjunto filtrado.
- Permite:
  - Extrair **todas as moedas**
  - Escolher **quantas moedas** extrair
  - Filtrar **moedas por sigla** (ex: BTC, ETH)
- Escolha do formato de saída: **CSV ou XLSX**
- Geração automática de:
  - Arquivo de dados (`coins_scraping_ddmmaaaa_hhmmss`)
  - Log de execução (`log_execucao_ddmmaaaa_hhmmss.txt`)
  - Log de siglas não encontradas (`erros_siglas_ddmmaaaa_hhmmss.csv`)
- Totalmente compatível com **Docker** e **execução headless** (sem abrir o navegador).

---

## 🧩 Estrutura do Projeto

```
coin_scraper_project/
├── domain/
│   └── models.py
├── infrastructure/
│   ├── persistence/
│   │   └── excel_repository.py
│   └── scrapers/
│       └── coin_gecko_scraper.py
├── output/
│   ├── dados/
│   └── logs/
├── main.py
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## ⚙️ Instalação local (sem Docker)

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/<seu-usuario>/coin-scraper.git
cd coin-scraper
```

### 2️⃣ Criar um ambiente virtual (recomendado)

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate    # Windows
```

### 3️⃣ Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4️⃣ Executar o scraper

```bash
python main.py
```

Os resultados serão salvos automaticamente em `output/dados/` e os logs em `output/logs/`.

---

## 🐳 Execução via Docker

### 1️⃣ Criar a imagem

```bash
docker build -t coin-scraper .
```

### 2️⃣ Executar o container

```bash
docker run -it --rm -v $(pwd)/output:/app/output coin-scraper
```

---

## 🧱 Arquitetura Adotada

O projeto segue princípios da **Clean Architecture**, separando as responsabilidades em camadas:

| Camada | Responsabilidade |
|--------|------------------|
| **Domain** | Define o modelo de dados (`Coin`), independente de infraestrutura. |
| **Infrastructure** | Implementa os scrapers (Selenium) e persistência (Excel/CSV). |
| **Application (main.py)** | Coordena o fluxo da aplicação, interação com o usuário e logs. |

Esse design permite fácil substituição de componentes (ex: trocar Selenium por API, Excel por banco de dados, etc.) sem alterar a lógica principal.

---

## 📦 Saídas geradas

| Tipo | Descrição | Local |
|------|------------|--------|
| **Planilha/CSV** | Dados extraídos das criptomoedas | `output/dados/coins_scraping_*.xlsx` |
| **Log de execução** | Histórico da coleta, tempo e moedas | `output/logs/log_execucao_*.txt` |
| **Log de erros** | Siglas não encontradas | `output/dados/erros_siglas_*.csv` |

---

## 🧪 Exemplo de execução

```
Opções de extração de dados:
1. Todas as moedas da página (100 moedas)
2. Número limitado de moedas (5,10,20, etc.)
3. Filtrar moedas por sigla (ex: BTC, ETH)
Escolha uma opção (1 | 2 | 3): 3
Informe as siglas separadas por vírgula (ex: BTC,ETH): BTC,ETH,XYZ

Formatos de saída disponíveis:
1. XLSX (Excel)
2. CSV
Escolha o formato de saída (1 | 2): 1

✅ Dados salvos em output/dados/coins_scraping_15102025_170055.xlsx
⚠️ Algumas siglas não foram encontradas: XYZ
📘 Log de execução salvo em output/logs/log_execucao_15102025_170055.txt
```

---

## 🧰 Tecnologias utilizadas

- Python 3.11
- Selenium WebDriver
- Pandas
- OpenPyXL
- Google Chrome Headless
- Docker

---

## 👨‍💻 Autor

**Luciano Zambelli**  
📧 luciano.a.zambelli@gmail.com

💼 Projeto desenvolvido para processo seletivo de web scraping, RPA  e Automação de Dados.
