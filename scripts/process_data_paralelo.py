#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
TCC Kawamoto - Fase B
Script de processamento de dados paralelo.
Este script acelera a extração de estatísticas zonais de múltiplos rasters usando o pool de processos.
"""

import os
import time
from multiprocessing import Pool, cpu_count
import pandas as pd
import geopandas as gpd
from rasterstats import zonal_stats

def processar_raster_tarefa(args):
    """
    Função wrapper para desempacotar argumentos e processar um único raster.
    """
    raster_path, shapefile_path = args
    raster_name = os.path.basename(raster_path)
    print(f"[-] Iniciando processamento em paralelo para: {raster_name}")
    
    start_time = time.time()
    stats = zonal_stats(
        shapefile_path,
        raster_path,
        stats=['mean', 'sum', 'count'],
        geojson_out=True
    )
    gdf_result = gpd.GeoDataFrame.from_features(stats)
    
    end_time = time.time()
    print(f"[+] Concluído {raster_name} em {end_time - start_time:.2f} segundos.")
    return gdf_result

def main():
    print("=== Iniciando Processamento Paralelo ===")
    
    # Caminhos padrão
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_data_dir = os.path.join(base_dir, "data", "raw")
    processed_data_dir = os.path.join(base_dir, "data", "processed")
    
    num_cores = cpu_count()
    print(f"Cores de CPU disponíveis detectados: {num_cores}")
    
    # Exemplo de lista de tarefas a serem executadas em paralelo
    # (Defina aqui a lista de arquivos reais)
    tarefas = []
    
    if not tarefas:
        print("[!] Nenhuma tarefa na fila. Adicione arquivos raster na pasta 'data/raw' para processamento.")
        return
        
    print(f"Disparando pool com {min(len(tarefas), num_cores)} trabalhadores paralelos...")
    
    start_total = time.time()
    with Pool(processes=num_cores) as pool:
        resultados = pool.map(processar_raster_tarefa, tarefas)
        
    end_total = time.time()
    print(f"\n=== Processamento em lote finalizado! ===")
    print(f"Tempo total de execução paralelo: {end_total - start_total:.2f} segundos.")

if __name__ == "__main__":
    main()
