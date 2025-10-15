# 🪙 CoinGecko API Scraper

Projeto de **Extração de Dados de Criptomoedas** desenvolvido em **Python**, consumindo diretamente a **API da CoinGecko**, com arquitetura modular, geração de logs e arquivos CSV/XLSX.

---

## 🚀 Funcionalidades

- Coleta até **100 principais criptomoedas** ou um subconjunto filtrado.
- Permite:
  - Extrair **todas as moedas**
  - Escolher **quantidade de moedas** a extrair
  - Filtrar **moedas por sigla** (ex: BTC, ETH)
- Escolha do formato de saída: **CSV ou XLSX**
- Geração automática de:
  - Arquivo de dados (`coins_scraping_ddmmaaaa_hhmmss`)
  - Log de execução (`log_execucao_ddmmaaaa_hhmmss.txt`)
  - Log de siglas não encontradas (`erros_siglas_ddmmaaaa_hhmmss.csv`)
- Estrutura modular preparada para expansão (pasta `utils` e `application` incluídas)
- Execução via **Docker** disponível.

---

## 🧩 Estrutura do Projeto

```
coingecko/api/
├── domain/
│   └── models.py
├── infrastructure/
│   ├── api/
│   │   └── coin_gecko_api.py
│   └── persistence/
│       └── excel_repository.py
├── output/
│   ├── dados/
│   └── logs/
├── utils/            # Pasta vazia para futuras funções auxiliares
├── application/      # Pasta vazia para casos de uso e regras de orquestração
├── main.py
├── requirements.txt
└── README.md
```

> **Observação:** As pastas `utils/` e `application/` estão presentes para demonstrar **preparação arquitetural**. Mesmo não sendo utilizadas neste escopo, elas suportam fácil expansão e boas práticas de separação de responsabilidades.

---

## ⚙️ Instalação Local

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/<seu-usuario>/coingecko-api.git
cd coingecko/api
```

### 2️⃣ Criar ambiente virtual (recomendado)

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate    # Windows
```

### 3️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

### 4️⃣ Executar o scraper via API

```bash
python main.py
```

Os resultados serão salvos em `output/dados/` e os logs em `output/logs/`.

---

## 🐳 Execução via Docker

### 1️⃣ Criar a imagem

```bash
docker build -t coingecko-api .
```

### 2️⃣ Executar o container

```bash
docker run -it --rm -v $(pwd)/output:/app/output coingecko-api
```

---

## 🧱 Arquitetura Adotada

O projeto segue princípios da **Clean Architecture**, separando responsabilidades em camadas:

| Camada | Responsabilidade |
|--------|----------------|
| **Domain** | Define o modelo de dados (`Coin`). |
| **Infrastructure** | Implementa a API CoinGecko e a persistência em Excel/CSV. |
| **Application** | Pasta reservada para casos de uso e orquestração (não utilizada neste escopo). |
| **Utils** | Pasta reservada para funções auxiliares (não utilizada neste escopo). |

Essa separação garante que componentes externos possam ser alterados sem impactar a lógica principal.

---

## 🧰 Tecnologias Utilizadas

- **Python 3.11**
- **requests**
- **pandas**
- **openpyxl**
- **Docker**

---

## 🧪 Exemplo de Execução

```
Opções de extração de dados:
1. Todas as moedas (100)
2. Número limitado de moedas (5,10,20, etc.)
3. Filtrar moedas por sigla (ex: BTC, ETH)
Escolha uma opção (1 | 2 | 3): 3
Informe as siglas separadas por vírgula (ex: BTC,ETH): BTC,ETH,XYZ

Formatos de saída:
1. XLSX (Excel)
2. CSV
Escolha o formato (1 | 2): 1

✅ Dados salvos em output/dados/coins_scraping_15102025_230455.xlsx
⚠️ Siglas não encontradas: XYZ
📝 Log de execução salvo em output/logs/log_execucao_15102025_230455.txt
Coletas realizadas: 2 moedas
```

---

## 👨‍💻 Autor

**Luciano Zambelli**  
📧 [luciano.a.zambelli@gmail.com]  
💼 Projeto desenvolvido para processo seletivo de webscraping, RPA e Automação de Dados.

