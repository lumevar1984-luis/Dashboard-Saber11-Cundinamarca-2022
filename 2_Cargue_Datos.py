
import streamlit as st
import pandas as pd

st.title("Pruebas Saber 11 - Cundinamarca 2022-2") # Título de la aplicación

# def es una función que permite encapsular un bloque de código y reutilizarlo en diferentes partes del programa. En este caso, la función cargar_datos() se encarga de leer el archivo CSV y devolver el DataFrame resultante.

@st.cache_data # Guarda los resultados en caché, para que no se recarguen cada vez que se ejecuta la aplicación, mejorando el rendimiento.
def cargar_datos(): # Definir la función cargar_datos() que se encargará de leer el archivo CSV y devolver el DataFrame resultante.
    df=pd.read_csv("V2_saber11_cundinamarca_limpio.csv", index_col='estu_consecutivo') # Carga de datos desde un archivo CSV
    return df 

df_saber=cargar_datos() # Llamar a la función cargar_datos() y almacenar el DataFrame resultante en la variable df_saber

# Metricas (KPIs) Muestra numeros en texto grande en  la aplicación, que muestran información resumida sobre los datos cargados.
st.metric("Estudiantes Evaluados", f"{len(df_saber):,}".replace(",", ".")) # Muestra el número de estudiantes evaluados (filas) en el DataFrame, el f-string formatea el número con comas como separadores de miles y luego se reemplazan (replace) por puntos para cumplir con el formato numérico utilizado en algunos países de habla hispana.
st.metric("Promedio Puntaje Global", round(df_saber['punt_global'].mean(), 1)) # Muestra el promedio del puntaje global de los estudiantes evaluados, redondeado a un decimal.
st.metric("Municipios", len(df_saber['municipio'].unique())) # Muestra el número de municipios únicos presentes en el DataFrame
st.metric("Colegios", len(df_saber['colegio'].unique())) # Muestra el número de colegios únicos presentes en el DataFrame

# Tabla con las primeras 100 filas del DataFrame, mostrando información resumida sobre los estudiantes evaluados.
st.subheader("Tabla de Datos con 100 Registros") # Subtítulo de la sección de la tabla de datos
st.dataframe(df_saber.head(100)) # Muestra las primeras 100 filas del DataFrame en la aplicación

# Tabla Resumen 
st.subheader("Promedio por Jornada") # Subtítulo de la sección de la tabla resumen  
resumen=df_saber.groupby('jornada')['punt_global'].agg(['count','mean']).round(1).sort_values('mean', ascending=False)  # Agrupa los datos por jornada, calcula el promedio del puntaje global para cada jornada. Y luego ordena los resultados de mayor a menor según el promedio del puntaje global. El resultado se almacena en la variable resumen.
st.dataframe(resumen) # Muestra la tabla resumen en la aplicación

# Ejercicio
# Agregar una metrica que me muestre el promedio de matematicas
st.metric("Promedio Puntaje Matemáticas", round(df_saber['matematicas'].mean(), 1)) # Muestra el promedio del puntaje de matemáticas de los estudiantes evaluados, redondeado a un decimal.

# Tabla con numero de estudiantes por zona
st.subheader("Número de Estudiantes por Zona") # Subtítulo de la sección de la tabla de estudiantes por zona
zona=df_saber.groupby('zona')['punt_global'].count().sort_values(ascending=False) 
# Agrupa los datos por zona, cuenta el número de estudiantes en cada zona y ordena los resultados de mayor a menor según el número de estudiantes. El resultado se almacena en la variable resumen_zona.
st.dataframe(zona) # Muestra la tabla con el número de estudiantes por zona en la aplicación.