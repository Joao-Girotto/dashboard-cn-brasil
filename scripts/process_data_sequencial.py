#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
TCC Kawamoto - Fase B
Script de processamento de dados sequencial.
Este script extrai estatísticas zonais de rasters da ANA para regiões de interesse de forma linear/sequencial.
"""

import os
import time
import pandas as pd
import geopandas as gpd
import rasterio
from rasterstats import zonal_stats

def processar_raster(raster_path, shapefile_path):
    """
    Processa um único raster extraindo estatísticas zonais para o shapefile fornecido.
    """
    print(f"[-] Processando raster: {os.path.basename(raster_path)}")
    start_time = time.time()
    
    # Executa a estatística zonal (média e soma)
    # rasterstats calcula de forma rápida e eficiente
    stats = zonal_stats(
        shapefile_path,
        raster_path,
        stats=['mean', 'sum', 'count'],
        geojson_out=True
    )
    
    # Converte o resultado em um GeoDataFrame para facilitar a exportação
    gdf_result = gpd.GeoDataFrame.from_features(stats)
    
    end_time = time.time()
    print(f"[+] Concluído em {end_time - start_time:.2f} segundos.")
    return gdf_result

def main():
    print("=== Iniciando Processamento Sequencial ===")
    
    # Caminhos padrão
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_data_dir = os.path.join(base_dir, "data", "raw")
    processed_data_dir = os.path.join(base_dir, "data", "processed")
    
    # Exemplo de fluxo
    # Insira aqui os arquivos reais de dados brutos
    # shapefile = os.path.join(raw_data_dir, "limite_bacias.shp")
    # raster = os.path.join(raw_data_dir, "raster_precipitacao.tif")
    
    print(f"Diretório de entrada (Dados Brutos): {raw_data_dir}")
    print(f"Diretório de saída (Dados Processados): {processed_data_dir}")
    
    # TODO: Implementar loop para ler todos os rasters de data/raw e salvar em data/processed
    print("[!] Insira os dados reais em 'data/raw' para começar a processar.")

if __name__ == "__main__":
    main()
