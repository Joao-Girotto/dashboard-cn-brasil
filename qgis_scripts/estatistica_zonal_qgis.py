# -*- coding: utf-8 -*-
"""
TCC Kawamoto - Fase D
Script de Automação PyQGIS para Estatística Zonal.
Este script deve ser executado de dentro do Console Python do QGIS.
"""

import os
from qgis.core import QgsProject, QgsVectorLayer, QgsRasterLayer
from qgis.analysis import QgsZonalStatistics

def executar_estatistica_zonal(caminho_vetor, caminho_raster, prefixo="ana_"):
    """
    Executa estatística zonal em um raster usando um shapefile/vetor como zonas.
    Adiciona colunas com prefixo na tabela de atributos do vetor.
    """
    print(f"Carregando camada vetorial: {caminho_vetor}")
    camada_vetor = QgsVectorLayer(caminho_vetor, "Zonas de Estudo", "ogr")
    if not camada_vetor.isValid():
        print("[Erro] Falha ao carregar a camada vetorial!")
        return False
        
    print(f"Carregando camada raster: {caminho_raster}")
    camada_raster = QgsRasterLayer(caminho_raster, "Raster ANA")
    if not camada_raster.isValid():
        print("[Erro] Falha ao carregar o raster!")
        return False
        
    # Adiciona as camadas ao projeto QGIS corrente para visualização
    QgsProject.instance().addMapLayer(camada_vetor)
    QgsProject.instance().addMapLayer(camada_raster)
    
    print("Iniciando cálculo de Estatística Zonal...")
    # Estatísticas disponíveis: Mean (Média), Sum (Soma), Count (Contagem)
    estatisticas = QgsZonalStatistics.Mean | QgsZonalStatistics.Sum | QgsZonalStatistics.Count
    
    # Instancia e executa o algoritmo de estatística zonal do PyQGIS
    zona_stats = QgsZonalStatistics(
        camada_vetor, 
        caminho_raster, 
        prefixo, 
        1, # Índice da banda raster (geralmente banda 1)
        estatisticas
    )
    
    resultado = zona_stats.calculateStatistics(None)
    
    if resultado == 0:
        print(f"[Sucesso] Estatísticas zonais calculadas com sucesso! Prefixo das colunas: '{prefixo}'")
        return True
    else:
        print(f"[Erro] Falha no cálculo das estatísticas zonais. Código de retorno: {resultado}")
        return False

# Ponto de entrada para execução rápida
if __name__ == "__main__":
    # IMPORTANTE: Altere estes caminhos para os caminhos reais no seu computador
    DIRETORIO_BASE = "/home/girotto/Documentos/TCC Kawamoto/dashboard-cn-brasil"
    
    caminho_vetor = os.path.join(DIRETORIO_BASE, "data", "raw", "limite_bacias.shp")
    caminho_raster = os.path.join(DIRETORIO_BASE, "data", "raw", "raster_precipitacao.tif")
    
    print("Para executar, certifique-se de que os arquivos existam e remova o comentário abaixo:")
    # executar_estatistica_zonal(caminho_vetor, caminho_raster, "tcc_")
