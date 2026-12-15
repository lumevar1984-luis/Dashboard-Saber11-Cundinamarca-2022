
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Saber 11", page_icon="📶", layout="wide") # Configuración de la página de la aplicación, incluyendo el título, el ícono y el diseño de la página.

# def es una función que permite encapsular un bloque de código y reutilizarlo en diferentes partes del programa. En este caso, la función cargar_datos() se encarga de leer el archivo CSV y devolver el DataFrame resultante.

@st.cache_data # Guarda los resultados en caché, para que no se recarguen cada vez que se ejecuta la aplicación, mejorando el rendimiento.
def cargar_datos(): # Definir la función cargar_datos() que se encargará de leer el archivo CSV y devolver el DataFrame resultante.
    df=pd.read_csv("V2_saber11_cundinamarca_limpio.csv", index_col='estu_consecutivo') # Carga de datos desde un archivo CSV
    return df 

df_saber=cargar_datos() # Llamar a la función cargar_datos() y almacenar el DataFrame resultante en la variable df_saber

# Barra Lateral - stsidebar siempre va al lado izquierdo
st.sidebar.title("Saber 11") # Título de la barra lateral
st.sidebar.write("Cundinamarca - Periodo 2022-2") # Texto en la barra lateral
st.sidebar.caption("Fuente: ICFES - datos.gov.co") # Pie de página en la barra lateral

st.title("Pruebas Saber 11 - Cundinamarca 2022-2") # Título de la aplicación

# Columnas: divide el ancho de la página en varias columnas, permitiendo mostrar diferentes elementos de manera organizada y alineada horizontalmente.
col1, col2, col3, col4 = st.columns(4) # Crear cuatro columnas en la aplicación para mostrar métricas (KPIs) 
# cambiar el st por el numero de columna para que se muestre en la columna correspondiente (col1, col2, col3, col4).
col1.metric("Estudiantes Evaluados", f"{len(df_saber):,}".replace(",", ".")) # Muestra el número de estudiantes evaluados (filas) en el DataFrame, el f-string formatea el número con comas como separadores de miles y luego se reemplazan (replace) por puntos para cumplir con el formato numérico utilizado en algunos países de habla hispana.
col2.metric("Promedio Puntaje Global", round(df_saber['punt_global'].mean(), 1)) # Muestra el promedio del puntaje global de los estudiantes evaluados, redondeado a un decimal.
col3.metric("Municipios", len(df_saber['municipio'].unique())) # Muestra el número de municipios únicos presentes en el DataFrame
col4.metric("Colegios", len(df_saber['colegio'].unique())) # Muestra el número de colegios únicos presentes en el DataFrame

# Pestañas: contenido separado que el usuaio elige.
p1, p2, p3 = st.tabs(["Resumen por Jornada", "Resumen por Tipo de Colegio", "Promedio por Zona"]) # Crear tres pestañas en la aplicación para mostrar diferentes secciones de contenido.

with p1: # Contenido de la primera pestaña
    st.subheader("Promedio por Jornada") # Subtítulo de la sección de la tabla resumen  
    jornada=df_saber.groupby('jornada')['punt_global'].mean().round(1).sort_values(ascending=False)  # Agrupa los datos por jornada, calcula el promedio del puntaje global para cada jornada. Y luego ordena los resultados de mayor a menor según el promedio del puntaje global. El resultado se almacena en la variable jornada.
    st.dataframe(jornada) # Muestra la tabla resumen en la aplicación

with p2: # Contenido de la segunda pestaña
    st.subheader("Promedio por Tipo de Colegio") # Subtítulo de la sección de la tabla resumen  
    tipo=df_saber.groupby('naturaleza')['punt_global'].mean().round(1).sort_values(ascending=False)  # Agrupa los datos por tipo de colegio, calcula el promedio del puntaje global para cada tipo de colegio. Y luego ordena los resultados de mayor a menor según el promedio del puntaje global. El resultado se almacena en la variable tipo.
    st.dataframe(tipo) # Muestra la tabla resumen en la aplicación
    

with p3: # Contenido de la tercera pestaña
    st.subheader("Promedio por Zona") # Subtítulo de la sección de la tabla resumen  
    zona=df_saber.groupby('zona')['punt_global'].mean().round(1).sort_values(ascending=False)  # Agrupa los datos por zona, calcula el promedio del puntaje global para cada zona. Y luego ordena los resultados de mayor a menor según el promedio del puntaje global. El resultado se almacena en la variable zona.
    
    col1_z, col2_z = st.columns(2) # Crear dos columnas en la aplicación para mostrar métricas (KPIs) de la zona
    col1_z.dataframe(zona) # Muestra la tabla resumen en la aplicación
    dif_z=zona.loc['RURAL']-zona.loc['URBANO'] # Calcula la diferencia entre el promedio del puntaje global de la zona rural y urbana.
    col2_z.metric("Diferencia por Zona", round(dif_z, 1)) # Muestra la diferencia entre el promedio del puntaje global de la zona rural y urbana, redondeado a un decimal.
   
# Acordeon: el contenido se abre o se cierra al hacer clic en el título, permitiendo mostrar u ocultar información adicional según sea necesario.
with st.expander("Ver Tabla de Datos con 50 Registros"): # Crear un acorde
    st.dataframe(df_saber.head(50)) # Muestra las primeras 50 filas del DataFrame en la aplicación
    
