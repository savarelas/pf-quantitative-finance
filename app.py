# CÓDIGO - CREACIÓN PÁGINA WEB

import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import altair as alt
from datetime import date, timedelta

# TÍTULO DE LA APLICACIÓN
st.title('Evolución de activos en portafolio')

# PANEL LATERAL
st.sidebar.header('Portafolio')
entrada_tickers= st.sidebar.text_input('Tickers', value='IVV, ILF, SOXX')

# SEPARAR TICKERS INGRESADOS
tickers= []
for ticker in entrada_tickers:
    ticker= ticker.strip().upper()
    if ticker !='' and ticker not in tickers:
        tickers.append(ticker)


# INGRESAR PESOS DE ACTIVOS (TICKERS)
entrada_pesos= st.sidebar.text_input('Pesos', value='50,30,20')

# SEPARAR PESOS INGRESADOS
pesos= []
try:
    for peso in entrada_pesos.split(','):
        pesos.append(float(peso.strip()))
except ValueError:
    pesos= []
    st.sidebar.warning('Ingresa valores numéricos separados por coma. Ejemplo:50,30,20')

# SELECCIONAR RANGO DE FECHAS
fecha_inicio= st.sidebar.date_input('Fecha Inicio', value=date(2024,1,1))
fecha_fin= st.sidebar.date_input('Fecha Fin', value=date.today())

descargar= st.sidebar.button('Descargar datos')
if not descargar:
    st.info('Configura la cartera antes de descargar')
    st.stop()

# DESCARGAR INFORMACIÓN DESDE YAHOO FINANCE
datos= yf.download(tickers,start=fecha_inicio,end=fecha_fin, auto_adjust=False)
if datos.empty:
    st.warning('No hay fechas con precios disponibles')
    st.stop()
