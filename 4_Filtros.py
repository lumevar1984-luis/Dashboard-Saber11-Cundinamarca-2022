
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Saber 11", page_icon="📶", layout="wide") # Configuración de la página de la aplicación, incluyendo el título, el ícono y el diseño de la página.

# def es una función que permite encapsular un bloque de código y reutilizarlo en diferentes partes del programa. En este caso, la función cargar_datos() se encarga de leer el archivo CSV y devolver el DataFrame resultante.

@st.cache_data # Guarda los resultados en caché, para que no se recarguen cada vez que se ejecuta la aplicación, mejorando el rendimiento.
def cargar_datos(): # Definir la función cargar_datos() que se encargará de leer el archivo CSV y devolver el DataFrame resultante.
    df=pd.read_csv("V2_saber11_cundinamarca_limpio.csv", index_col='estu_consecutivo') # Carga de datos desde un archivo CSV
    return df 

df_saber=cargar_datos() # Llamar a la función cargar_datos() y almacenar el DataFrame resultante en la variable df_saber

st.title("Pruebas Saber 11 - Cundinamarca 2022-2") # Título de la aplicación

# Barra Lateral - st.sidebar siempre va al lado izquierdo
st.sidebar.header("Filtros") # Encabezado de la barra lateral

# Filtro: permite al usuario seleccionar un valor de una lista desplegable y filtrar los datos mostrados en la aplicación según el valor seleccionado.

# Varias opciones: devuelve una lista de valores.
municipios = st.sidebar.multiselect("Municipio", 
                                   options=sorted(df_saber['municipio'].unique()), placeholder="Todos los Municipios") # Crea un filtro desplegable en la barra lateral para seleccionar un municipio de la lista de municipios únicos presentes en el DataFrame. El valor seleccionado se almacena en la variable municipio.
# st.write(municipios) # Muestra los municipios seleccionados en la aplicación.

# Una sola opción: devuelve un solo valor.
naturaleza = st.sidebar.radio("Tipo de Colegio",
                              ["Todas", "OFICIAL", "NO OFICIAL"])# Crea un filtro de opción en la barra lateral para seleccionar la naturaleza del colegio. El valor seleccionado se almacena en la variable naturaleza.

st.write(naturaleza) # Muestra la naturaleza del colegio seleccionada en la aplicación.

# Lista desplegable: Una sola opción: devuelve un solo valor.
zona=st.sidebar.selectbox("Zona", ["Todas", "URBANO", "RURAL"]) # Crea un filtro desplegable en la barra lateral para seleccionar la zona. El valor seleccionado se almacena en la variable zona.
# st.write(zona) # Muestra la zona seleccionada en la aplicación.

# Establece un rango, min-max
edad_min, edad_max = st.sidebar.slider("Rango de Edad", min_value=14, max_value=30, value=(15,20)) # Crea un filtro deslizante en la barra lateral para seleccionar un rango de edad. Los valores mínimo y máximo del rango se establecen según los valores mínimo y máximo presentes en la columna 'edad' del DataFrame. Los valores seleccionados se almacenan en las variables edad_min y edad_max.

# st.write(edad_min) # Muestra el rango de edad seleccionado en la aplicación.
# st.write(edad_max) # Muestra el rango de edad seleccionado en la aplicación.

filtrado = df_saber.copy() # Crea una copia del DataFrame original para aplicar los filtros seleccionados por el usuario.

if municipios: # Si se seleccionan municipios, filtra el DataFrame por los municipios seleccionados.
    filtrado = filtrado[filtrado['municipio'].isin(municipios)] # Filtra el DataFrame por los municipios seleccionados.
    
if zona != "Todas": # Si se selecciona una zona específica, filtra el DataFrame por la zona seleccionada.
    filtrado = filtrado[filtrado.zona==zona] # Filtra el DataFrame por la zona seleccionada.
    
if naturaleza != "Todas": # Si se selecciona una naturaleza específica, filtra el DataFrame por la naturaleza seleccionada.
    filtrado = filtrado[filtrado['naturaleza']==naturaleza] # Filtra el DataFrame por la naturaleza seleccionada.
    
if edad_min != 15 or edad_max != 20: # Si se selecciona un rango de edad diferente al predeterminado, filtra el DataFrame por el rango de edad seleccionado.
    filtrado = filtrado[(filtrado['edad'] >= edad_min) & (filtrado['edad'] <= edad_max)] # Filtra el DataFrame por el rango de edad seleccionado.
      

col1, col2, col3, col4 = st.columns(4)
col1.metric("Estudiantes Evaluados", f"{len(filtrado):,}".replace(",", ".")) # Muestra el número de estudiantes evaluados (filas) en el DataFrame, el f-string formatea el número con comas como separadores de miles y luego se reemplazan (replace) por puntos para cumplir con el formato numérico utilizado en algunos países de habla hispana.
col2.metric("Promedio Puntaje Global", round(filtrado['punt_global'].mean(), 1)) # Muestra el promedio del puntaje global de los estudiantes evaluados, redondeado a un decimal.
col3.metric("Municipios", len(filtrado['municipio'].unique())) # Muestra el número de municipios únicos presentes en el DataFrame
col4.metric("Colegios", len(filtrado['colegio'].unique())) # Muestra el número de colegios únicos presentes en el DataFrame

if filtrado.empty: # Si el DataFrame filtrado está vacío, muestra un mensaje de advertencia en la aplicación.
    st.warning("No hay Estudiantes con los Filtros Seleccionados") # Muestra un mensaje de advertencia en la aplicación.
    
# Grafico 1 de Barras por Jornada

por_jornada=filtrado.groupby('jornada')['punt_global'].agg(['count','mean']).round(1).reset_index().sort_values('mean', ascending=False) # Agrupa los datos por jornada, calcula el promedio del puntaje global para cada jornada. Y luego ordena los resultados de mayor a menor según el promedio del puntaje global. El resultado se almacena en la variable por_jornada.

grafico_1=px.bar(por_jornada, x='jornada', y='mean', hover_data=['count'], title="Promedio Global por Jornada") # Crea un gráfico de barras utilizando Plotly Express, donde el eje x representa las jornadas, el eje y representa el puntaje global y el color de las barras se asigna según la jornada. El título del gráfico se establece como "Número de Estudiantes por Jornada".
grafico_1.update_layout(template="plotly_white", yaxis_range=[0, 400]) # Actualiza el diseño del gráfico para utilizar el tema "plotly_white", que proporciona un fondo blanco y un estilo limpio para el gráfico.
# st.plotly_chart(grafico_1, use_container_width=True) # Muestra el gráfico de barras en la aplicación, ajustando automáticamente el ancho del contenedor para que se adapte al tamaño de la pantalla del usuario.


# st.subheader("Promedio por Jornada") # Subtítulo de la sección de la tabla

# Grafico 2 Histograma por Naturaleza del Colegio   
Colores={"OFICIAL": "#257de0", "NO OFICIAL": "#f47230"} # Define un diccionario que asigna colores específicos a cada tipo de colegio (OFICIAL y NO OFICIAL) para su uso en el gráfico de histograma.
grafico_2=px.histogram(filtrado, x="punt_global", color="naturaleza", barmode="overlay", color_discrete_map=Colores, nbins=40, title="Distribución de Puntaje Global") # Crea un histograma utilizando Plotly Express. El color del histograma se asigna según la naturaleza del colegio (OFICIAL o NO OFICIAL) utilizando el diccionario de colores definido anteriormente. El número de bins se establece en 40 y el título del gráfico se establece como "Distribución de Puntaje Global".
grafico_2.update_layout(template="plotly_white", yaxis_title="Cantidad de Estudiantes", xaxis_title="Puntaje Global") # Actualiza el diseño del gráfico para utilizar el tema "plotly_white", que proporciona un fondo blanco y un estilo limpio para el gráfico.
# st.plotly_chart(grafico_2, use_container_width=True) # Muestra el histograma en la aplicación, ajustando automáticamente el ancho del contenedor para que se adapte al tamaño de la pantalla del usuario.
# st.data_editor(por_jornada) # Muestra el DataFrame por jornada en la aplicación. 

# Dos Graficos en Columnas
col1, col2 = st.columns(2) # Crea dos columnas en la aplicación
col1.plotly_chart(grafico_1, width="stretch") # Muestra el gráfico de barras en la primera columna, ajustando automáticamente el ancho del contenedor para que se adapte al tamaño de la pantalla del usuario. 
# Stretch hace que el gráfico se ajuste al ancho de la columna, mientras que use_container_width=True hace que el gráfico se ajuste al ancho del contenedor principal de la aplicación.
col2.plotly_chart(grafico_2, width="stretch") # Muestra el histograma en la segunda columna, ajustando automáticamente el ancho del contenedor para que se adapte al tamaño de la pantalla del usuario.

st.dataframe(filtrado) # Muestra el DataFrame filtrado en la aplicación. 

# Grafico 3: Boxplot por Jornada - min, Q1, mediana, Q3, max

jornada_orden=filtrado.groupby("jornada")['punt_global'].median().sort_values()
grafico_3=px.box(filtrado, x="jornada", y="punt_global", color="jornada", title="Distribución de Puntaje Global por Jornada") # Crea un gráfico de caja (boxplot) utilizando Plotly Express, donde el eje x representa las jornadas, el eje y representa el puntaje global y el color de las cajas se asigna según la jornada. El título del gráfico se establece como "Distribución de Puntaje Global por Jornada".
grafico_3.update_layout(template="plotly_white", showlegend=False) # Actualiza el diseño del gráfico para utilizar el tema "plotly_white", que proporciona un fondo blanco y un estilo limpio para el gráfico.

with st.expander("Ver Grafico Boxplot por Jornada"):
    st.plotly_chart(grafico_3)

st.markdown("""[Graficos Seaborn]""") # Se agrega el vinculo del codigo a agregar









