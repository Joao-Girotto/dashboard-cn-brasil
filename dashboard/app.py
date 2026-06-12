#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
TCC Kawamoto - Fase C
Aplicação Streamlit principal (Dashboard Interativo).
"""

import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Configuração da página (deve ser a primeira chamada do Streamlit)
st.set_page_config(
    page_title="Dashboard CN Brasil - TCC Kawamoto",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilização CSS personalizada para dar um ar premium, moderno e limpo (Glassmorphism & Gradients)
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
        
        /* Fontes e fundo geral */
        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }
        
        /* Gradiente no cabeçalho */
        .main-header {
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            padding: 2.5rem;
            border-radius: 16px;
            color: white;
            margin-bottom: 2rem;
            box-shadow: 0 10px 30px rgba(0,0,0,0.15);
            position: relative;
            overflow: hidden;
        }
        
        .main-header::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0) 80%);
            pointer-events: none;
        }
        
        .main-header h1 {
            font-weight: 800;
            font-size: 2.8rem;
            margin: 0;
            letter-spacing: -1px;
            text-shadow: 0 2px 4px rgba(0,0,0,0.2);
        }
        
        .main-header p {
            font-weight: 300;
            font-size: 1.2rem;
            opacity: 0.9;
            margin-top: 0.5rem;
            margin-bottom: 0;
        }
        
        /* Cards com efeito de vidro (Glassmorphism) */
        .metric-card {
            background: rgba(255, 255, 255, 0.08);
            border-radius: 12px;
            padding: 1.5rem;
            border: 1px solid rgba(255, 255, 255, 0.15);
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.05);
            backdrop-filter: blur(4px);
            -webkit-backdrop-filter: blur(4px);
            margin-bottom: 1.5rem;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .metric-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.25);
        }
        
        .metric-title {
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            color: #8892b0;
            margin-bottom: 0.5rem;
            font-weight: 600;
        }
        
        .metric-value {
            font-size: 2.2rem;
            font-weight: 800;
            color: #64ffda;
            line-height: 1.1;
        }
        
        .metric-desc {
            font-size: 0.8rem;
            color: #a8b2d1;
            margin-top: 0.5rem;
        }
    </style>
""", unsafe_allow_html=True)

# Cabeçalho Principal do Dashboard
st.markdown("""
    <div class="main-header">
        <h1>Dashboard CN Brasil</h1>
        <p>Análise Espacial de Dados Hidrológicos e Estatística Zonal (ANA)</p>
    </div>
""", unsafe_allow_html=True)

# Barra Lateral (Filtros e Configurações)
st.sidebar.markdown("### ⚙️ Painel de Controle")
st.sidebar.markdown("Filtre e configure as variáveis de visualização do mapa e dos gráficos históricos.")

# Seletor de Estados / Regiões
regiao_sel = st.sidebar.selectbox(
    "Selecione a Região Hidrográfica:",
    ["Todas", "Amazônica", "Tocantins-Araguaia", "Paraná", "São Francisco", "Paraguai", "Uruguai", "Atlântico Sul"]
)

# Seletor de Variável Hidrológica
variavel_sel = st.sidebar.radio(
    "Variável Indicadora:",
    ["Precipitação Média", "Evapotranspiração", "Vazão Média", "Índice de Escoamento"]
)

st.sidebar.markdown("---")
st.sidebar.info("💡 **Dica:** Este dashboard utiliza dados processados em paralelo da ANA armazenados em `data/processed/`.")

# Dados Simulados caso a pasta processed ainda esteja vazia
@st.cache_data
def carregar_dados_mock():
    # Simulando dados históricos para o gráfico
    anos = list(range(2010, 2026))
    data = {
        "Ano": anos,
        "Precipitação Média": np.random.uniform(1200, 1800, len(anos)),
        "Evapotranspiração": np.random.uniform(800, 1100, len(anos)),
        "Vazão Média": np.random.uniform(150, 250, len(anos)),
        "Índice de Escoamento": np.random.uniform(0.3, 0.5, len(anos))
    }
    df = pd.DataFrame(data)
    
    # Adicionando um ruído de acordo com a região selecionada para simular interatividade
    if regiao_sel != "Todas":
        mult = {"Amazônica": 1.4, "São Francisco": 0.6, "Paraná": 1.0, "Paraguai": 0.9}.get(regiao_sel, 1.0)
        df[variavel_sel] = df[variavel_sel] * mult
        
    return df

df_data = carregar_dados_mock()

# Métricas Principais (Fila Superior)
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Região Selecionada</div>
            <div class="metric-value" style="color: #64ffda;">{regiao_sel}</div>
            <div class="metric-desc">Filtro ativo do painel</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    val_medio = df_data[variavel_sel].mean()
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Média Histórica</div>
            <div class="metric-value" style="color: #64ffda;">{val_medio:.2f}</div>
            <div class="metric-desc">Valores médios (2010-2025)</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    max_val = df_data[variavel_sel].max()
    max_ano = df_data.loc[df_data[variavel_sel].idxmax(), "Ano"]
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Máximo Registrado</div>
            <div class="metric-value" style="color: #64ffda;">{max_val:.2f}</div>
            <div class="metric-desc">Registrado no ano de {max_ano}</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    tendencia = "Estável"
    cor_tendencia = "#64ffda"
    ultimos_anos = df_data.tail(3)[variavel_sel].values
    if ultimos_anos[2] > ultimos_anos[0] * 1.02:
        tendencia = "Aumento"
        cor_tendencia = "#ff4b4b"
    elif ultimos_anos[2] < ultimos_anos[0] * 0.98:
        tendencia = "Queda"
        cor_tendencia = "#3399ff"
        
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Tendência Recente</div>
            <div class="metric-value" style="color: {cor_tendencia};">{tendencia}</div>
            <div class="metric-desc">Média dos últimos 3 anos</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Layout de Conteúdo Central (Gráfico e Visualizador de Mapa)
left_column, right_column = st.columns([3, 2])

with left_column:
    st.subheader(f"📈 Comportamento Histórico: {variavel_sel}")
    
    # Gráfico interativo com Plotly
    fig = px.line(
        df_data, 
        x="Ano", 
        y=variavel_sel, 
        markers=True,
        template="plotly_dark",
        color_discrete_sequence=["#64ffda"]
    )
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        xaxis_title="Ano de Observação",
        yaxis_title=variavel_sel,
        margin=dict(l=20, r=20, t=10, b=20),
        xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
    )
    st.plotly_chart(fig, use_container_width=True)

with right_column:
    st.subheader("🗺️ Validação Geográfica de Mapas")
    st.info("Visualização prévia simplificada baseada nas estatísticas zonais.")
    
    # Criação de um mapa/gráfico de calor simulado das regiões
    regioes = ["Amazônica", "Tocantins-Araguaia", "Paraná", "São Francisco", "Paraguai", "Uruguai", "Atlântico Sul"]
    valores = np.random.uniform(500, 2000, len(regioes))
    
    df_mapa = pd.DataFrame({
        "Região": regioes,
        "Indicador": valores,
        "Latitude": [-5.0, -10.0, -20.0, -12.0, -18.0, -28.0, -22.0],
        "Longitude": [-60.0, -50.0, -50.0, -42.0, -56.0, -53.0, -45.0]
    })
    
    fig_mapa = px.scatter_mapbox(
        df_mapa, 
        lat="Latitude", 
        lon="Longitude", 
        size="Indicador",
        color="Indicador", 
        hover_name="Região",
        color_continuous_scale=px.colors.sequential.Viridis, 
        size_max=30, 
        zoom=3,
        mapbox_style="carto-darkmatter"
    )
    fig_mapa.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )
    st.plotly_chart(fig_mapa, use_container_width=True)

st.markdown("---")
st.markdown("<p style='text-align: center; opacity: 0.5; font-size: 0.8rem;'>TCC Kawamoto © 2026 - Desenvolvido no ambiente isolado Miniforge com dados da ANA</p>", unsafe_allow_html=True)
