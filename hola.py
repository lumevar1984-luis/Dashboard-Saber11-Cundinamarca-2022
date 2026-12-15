
# pip install streamlit
# Para ejecutar desde la terminal, usar el comando: streamlit run hola.py
# print("Hola mundo") # Imprime en la consola del servidor

import streamlit as st
import pandas as pd

st.title("Pruebas Saber 11 - 2022") # Título de la aplicación
st.header("Mi Primer Dashboard") # Encabezado de la aplicación
st.subheader("Modulo de Análisis de Datos") # Subtítulo de la aplicación
st.write("Hola 😊 Esta es una aplicación de pruebas para el Bootcamp de **Análisis de Datos**") # Texto de la aplicación

st.markdown("""
            Con **markdown** se puede dar formato al texto:
            - *cursiva*, **negrita**, `código`, 
            - listas
            - [enlace](https://www.datos.gov.co/)
            """) # Texto plano

df_saber=pd.read_csv("V2_saber11_cundinamarca_limpio.csv", index_col='estu_consecutivo') # Carga de datos desde un archivo CSV
st.dataframe(df_saber[df_saber.municipio == "MADRID"]) # Muestra el DataFrame en la aplicación con el municipio filtrado por "MADRID"

st.info("Los Datos son del Icfes: *Resultados Unicos Saber 11*, datos.gov.co") # Mensaje de información de color azul
st.success("Streamlit Funciona") # Mensaje de éxito de color verde
st.warning("¡Este es un Mensaje de Advertencia!") # Mensaje de advertencia de color amarillo

st.divider() # Línea divisoria de color gris
st.caption("Pie de página: Texto pequeño de color gris") # Pie de página



