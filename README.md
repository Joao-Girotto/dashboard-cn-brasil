# Dashboard CN Brasil

Este projeto faz parte do TCC Kawamoto e consiste em um pipeline de processamento de dados geoespaciais da ANA (Agência Nacional de Águas e Saneamento Básico) e um painel interativo (dashboard) desenvolvido em Streamlit para visualização dos resultados.

## 📁 Estrutura do Projeto

*   `data/`
    *   `raw/`: Rasters (.tif) e Shapefiles brutos baixados da ANA. **(Esta pasta não é enviada para o GitHub devido ao tamanho dos arquivos)**.
    *   `processed/`: Arquivos consolidados (CSVs e GeoJSONs simplificados/leves) gerados pelos scripts de processamento.
*   `scripts/`: Códigos da Fase de Engenharia de Dados (Processamento sequencial e paralelo).
    *   `process_data_sequencial.py`: Pipeline estruturado para processamento de rasters de forma linear.
    *   `process_data_paralelo.py`: Pipeline otimizado usando multiprocessamento para acelerar a extração de estatísticas zonais.
*   `dashboard/`: Interface Web e visualizações interativas.
    *   `app.py`: Aplicação web principal em Streamlit.
*   `qgis_scripts/`: Ferramentas e automações para uso direto no console Python do QGIS.
    *   `estatistica_zonal_qgis.py`: Script Python para rodar estatísticas zonais dentro do ambiente desktop QGIS.

---

## 🛠️ Configuração do Ambiente

Recomenda-se utilizar o ambiente virtual `tcc_env` criado via Miniforge para evitar conflitos de dependências geográficas (GDAL, Fiona, Shapely, etc.).

### 1. Ativar o Ambiente Conda
```bash
source /home/girotto/miniforge3/bin/activate tcc_env
```

### 2. Instalar Dependências
As dependências básicas podem ser instaladas via `pip` ou `conda/mamba`:
```bash
pip install -r requirements.txt
```

---

## 🚀 Como Executar

### Processamento dos Dados (Fase B)
Para rodar os scripts de extração de dados:
```bash
python scripts/process_data_sequencial.py
# ou para versão otimizada em paralelo:
python scripts/process_data_paralelo.py
```

### Rodar o Dashboard (Fase C)
Para iniciar a aplicação Streamlit:
```bash
streamlit run dashboard/app.py
```
Acesse no seu navegador em `http://localhost:8501`.
