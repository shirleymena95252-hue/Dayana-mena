
import streamlit as st
import pandas as pd
import unicodedata
import plotly.express as px
import random

# =====================================================
# 1. CONFIGURACIÓN GENERAL
# =====================================================

st.set_page_config(
    page_title="Dashboard de Estudiantes",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. PALETA DE COLORES
# =====================================================

ROSA = "#FFCED8"
ROSA_CLARO = "#FFDDDD"
CREMA = "#FFF4DE"
DURAZNO = "#FFE8C4"

FONDO = "#FFFAF7"
TEXTO = "#493B3B"
SECUNDARIO = "#887777"

PALETA = [ROSA, ROSA_CLARO, CREMA, DURAZNO]

# =====================================================
# 3. ESTILOS CSS
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #FFFAF7;
    color: #493B3B;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* TITULOS */

h1, h2, h3 {
    color: #493B3B !important;
    font-weight: 800 !important;
}

p {
    color: #887777;
}

/* BARRA LATERAL */

[data-testid="stSidebar"] {
    background-color: #FFF0F1;
    border-right: 1px solid #F3D9DC;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #493B3B !important;
}

/* ENCABEZADO */

.hero {
    background: linear-gradient(
        110deg,
        #FFCED8 0%,
        #FFDDDD 48%,
        #FFF4DE 100%
    );
    padding: 35px 40px;
    border-radius: 22px;
    margin-bottom: 28px;
    border: 1px solid #F3D9D9;
}

.hero-label {
    color: #805D65;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
    margin: 0 0 10px 0;
}

.hero-title {
    color: #493B3B;
    font-size: 34px;
    font-weight: 800;
    margin: 10px 0;
    line-height: 1.3;
}

.hero-description {
    color: #765D63;
    font-size: 15px;
    margin: 0;
    line-height: 1.6;
}

/* INDICADORES KPI */

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #F3E2DF;
    border-radius: 17px;
    padding: 20px;
    box-shadow: 0 5px 18px rgba(90, 50, 50, 0.045);
}

[data-testid="stMetricLabel"] {
    color: #887777 !important;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #493B3B !important;
    font-weight: 800;
}

/* PESTAÑAS */

.stTabs [data-baseweb="tab-list"] {
    background: #FFF0F1;
    padding: 9px;
    border-radius: 14px;
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    padding: 12px 18px;
    font-weight: 700;
    color: #765D63;
}

.stTabs [aria-selected="true"] {
    background: #FFCED8 !important;
    color: #493B3B !important;
}

/* TARJETAS DESCRIPTIVAS */

.description-card {
    background: #FFFFFF;
    border: 1px solid #F3E2DF;
    border-left: 5px solid #D9899C;
    border-radius: 13px;
    padding: 18px 20px;
    margin: 12px 0 20px 0;
    color: #765D63;
    font-size: 14px;
    line-height: 1.7;
}

.description-card b {
    color: #493B3B;
}

/* BOTONES */

.stButton button,
.stDownloadButton button {
    background: #FFCED8;
    color: #493B3B;
    border: 1px solid #F2C0CC;
    border-radius: 11px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #FFDDDD;
    color: #493B3B;
    border-color: #D9899C;
}

/* SELECTORES */

[data-baseweb="select"] > div {
    border-radius: 10px;
}

/* TABLA */

[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #F3E2DF;
    border-radius: 14px;
}

/* DIVISORES */

hr {
    border-color: #F1DEDA;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 4. CARGA DE DATOS
# =====================================================

@st.cache_data
def cargar_datos():

    ruta = (
        "database/Estudiantes_Matriculados_en_"
        "Programas_Académicos_-_Institución_"
        "Universitaria_Colegio_Mayor_de_Antioquia_20261126.csv"
    )

    try:
        return pd.read_csv(ruta, encoding="utf-8")

    except UnicodeDecodeError:
        return pd.read_csv(ruta, encoding="latin-1")


try:

    df = cargar_datos()

except FileNotFoundError:

    st.error(
        "No se encontró el archivo CSV. "
        "Verifica que esté dentro de la carpeta database."
    )

    st.stop()

except Exception as error:

    st.error(f"Error al cargar los datos: {error}")

    st.stop()


# =====================================================
# 5. IDENTIFICACIÓN DE COLUMNAS
# =====================================================

def normalizar(texto):

    texto = unicodedata.normalize("NFKD", str(texto))

    return "".join(
        caracter
        for caracter in texto
        if not unicodedata.combining(caracter)
    ).strip().upper()


columnas_normalizadas = {
    normalizar(columna): columna
    for columna in df.columns
}


def buscar_columna(opciones):

    for opcion in opciones:

        clave = normalizar(opcion)

        if clave in columnas_normalizadas:
            return columnas_normalizadas[clave]

    return None


columnas = {

    "Tipo de inscripción": buscar_columna([
        "TIPO INSCRIPCION"
    ]),

    "Programa": buscar_columna([
        "PROGRAMA"
    ]),

    "Sexo biológico": buscar_columna([
        "SEXO BIOLOGICO",
        "SEXO BIOLÓGICO",
        "SEXO"
    ])

}


faltantes = [
    nombre
    for nombre, columna in columnas.items()
    if columna is None
]

if faltantes:

    st.error(
        "No se encontraron las siguientes columnas: "
        + ", ".join(faltantes)
    )

    st.write(
        "Columnas disponibles:",
        list(df.columns)
    )

    st.stop()


# =====================================================
# 6. LIMPIEZA DE DATOS
# =====================================================

for columna in columnas.values():

    df[columna] = (
        df[columna]
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
    )


# =====================================================
# 7. ENCABEZADO PRINCIPAL
# =====================================================

st.html("""
<div class="hero">

    <div class="hero-label">
        INSTITUCIÓN UNIVERSITARIA
    </div>

    <div class="hero-title">
        🎓 Dashboard de Estudiantes Matriculados
    </div>

    <p class="hero-description">
        Plataforma de análisis, seguimiento y visualización
        de información académica institucional.
    </p>

</div>
""")


# =====================================================
# 8. PANEL DE FILTROS
# =====================================================

st.sidebar.markdown("## ⚙️ Panel de filtros")

st.sidebar.caption(
    "Selecciona las opciones para actualizar "
    "las visualizaciones del dashboard."
)

filtros = list(columnas.keys())


def aplicar_filtros(datos, excluir=None):

    resultado = datos.copy()

    for nombre in filtros:

        if nombre == excluir:
            continue

        seleccion = st.session_state.get(
            f"filtro_{nombre}", []
        )

        if seleccion:

            columna = columnas[nombre]

            resultado = resultado[
                resultado[columna].isin(seleccion)
            ]

    return resultado


# =====================================================
# 9. BOTÓN PARA LIMPIAR FILTROS
# =====================================================

if st.sidebar.button(
    "↺ Restablecer filtros",
    use_container_width=True
):

    for nombre in filtros:

        st.session_state[f"filtro_{nombre}"] = []

    st.rerun()


# =====================================================
# 10. FILTROS ENTRELAZADOS
# =====================================================

for nombre in filtros:

    columna = columnas[nombre]

    key = f"filtro_{nombre}"

    disponibles = aplicar_filtros(
        df,
        excluir=nombre
    )

    opciones = sorted(
        disponibles[columna]
        .dropna()
        .unique()
        .tolist(),
        key=lambda x: str(x).lower()
    )

    if key not in st.session_state:

        st.session_state[key] = []

    st.session_state[key] = [
        valor
        for valor in st.session_state[key]
        if valor in opciones
    ]

    st.sidebar.multiselect(
        nombre,
        options=opciones,
        key=key,
        placeholder=f"Seleccionar {nombre.lower()}..."
    )


# =====================================================
# 11. APLICAR FILTROS
# =====================================================

df_filtrado = aplicar_filtros(df)


# =====================================================
# 12. INDICADORES PRINCIPALES
# =====================================================

st.markdown("## 📊 Resumen general")

st.caption(
    "Indicadores calculados según los filtros seleccionados."
)

total_estudiantes = len(df_filtrado)

total_programas = df_filtrado[
    columnas["Programa"]
].nunique()

total_inscripciones = df_filtrado[
    columnas["Tipo de inscripción"]
].nunique()

total_sexos = df_filtrado[
    columnas["Sexo biológico"]
].nunique()


col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "👨‍🎓 Total de estudiantes",
        f"{total_estudiantes:,}"
    )

with col2:

    st.metric(
        "🎓 Programas académicos",
        f"{total_programas:,}"
    )

with col3:

    st.metric(
        "📋 Tipos de inscripción",
        f"{total_inscripciones:,}"
    )

with col4:

    st.metric(
        "👥 Categorías de sexo",
        f"{total_sexos:,}"
    )


st.divider()


# =====================================================
# 13. FUNCIÓN PARA CREAR GRÁFICOS
# =====================================================

def crear_grafico(datos, nombre):

    columna = columnas[nombre]

    conteo = (
        datos[columna]
        .dropna()
        .value_counts()
        .rename_axis("Categoría")
        .reset_index(name="Cantidad")
    )

    if conteo.empty:

        st.info(
            f"No existen datos disponibles para {nombre}."
        )

        return

    conteo["Porcentaje"] = (
        conteo["Cantidad"]
        / conteo["Cantidad"].sum()
        * 100
    )

    conteo = conteo.sort_values(
        "Cantidad",
        ascending=True
    )

    altura = min(
        850,
        max(400, len(conteo) * 35)
    )

    fig = px.bar(
        conteo,
        x="Cantidad",
        y="Categoría",
        orientation="h",
        color="Categoría",
        color_discrete_sequence=PALETA,
        custom_data=["Porcentaje"],
        template="plotly_white"
    )

    fig.update_traces(

        texttemplate="%{x:,.0f}",

        textposition="outside",

        cliponaxis=False,

        marker_line_width=0,

        hovertemplate=(
            "<b>%{y}</b><br>"
            "Estudiantes: %{x:,.0f}<br>"
            "Participación: %{customdata[0]:.1f}%"
            "<extra></extra>"
        )
    )

    fig.update_layout(

        height=altura,

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(
            family="DM Sans",
            color=TEXTO,
            size=12
        ),

        showlegend=False,

        margin=dict(
            l=15,
            r=65,
            t=30,
            b=45
        ),

        bargap=0.35,

        xaxis=dict(
            title="Cantidad de estudiantes",
            showgrid=True,
            gridcolor="#F2E9E6",
            zeroline=False
        ),

        yaxis=dict(
            title="",
            showgrid=False,
            automargin=True
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "responsive": True
        }
    )


# =====================================================
# 14. PESTAÑAS DE CATEGORÍAS
# =====================================================

st.markdown("## 📈 Análisis por categorías")

st.caption(
    "Selecciona una categoría para explorar "
    "su distribución dentro de la población estudiantil."
)


tab1, tab2, tab3 = st.tabs([
    "📋 Tipo de inscripción",
    "🎓 Programa académico",
    "👥 Sexo biológico"
])


# =====================================================
# 15. TEXTOS ALEATORIOS POR CATEGORÍA
# =====================================================

descripciones = {

    "Tipo de inscripción": [

        "Cada modalidad de inscripción representa una vía de ingreso a la institución.",

        "Explora las diferentes formas de vinculación de los estudiantes.",

        "Conoce cómo se distribuyen los registros según el tipo de inscripción."

    ],

    "Programa": [

        "La oferta académica refleja la diversidad de áreas de formación institucional.",

        "Descubre cuáles programas concentran una mayor participación estudiantil.",

        "Cada programa representa una oportunidad de formación profesional."

    ],

    "Sexo biológico": [

        "Observa la composición de la población estudiantil registrada.",

        "Esta categoría permite conocer la distribución de los registros institucionales.",

        "Explora la participación de los estudiantes según la información registrada."

    ]

}


def mostrar_descripcion(categoria):

    key = f"descripcion_{categoria}"

    if key not in st.session_state:

        st.session_state[key] = random.choice(
            descripciones[categoria]
        )

    texto = st.session_state[key]

    st.html(f"""
    <div class="description-card">

        <b>Información de la categoría</b><br>

        {texto}

    </div>
    """)


# =====================================================
# 16. PESTAÑA TIPO DE INSCRIPCIÓN
# =====================================================

with tab1:

    st.markdown("### Tipo de inscripción")

    mostrar_descripcion("Tipo de inscripción")

    crear_grafico(
        df_filtrado,
        "Tipo de inscripción"
    )


# =====================================================
# 17. PESTAÑA PROGRAMA
# =====================================================

with tab2:

    st.markdown("### Programas académicos")

    mostrar_descripcion("Programa")

    crear_grafico(
        df_filtrado,
        "Programa"
    )


# =====================================================
# 18. PESTAÑA SEXO BIOLÓGICO
# =====================================================

with tab3:

    st.markdown("### Sexo biológico")

    mostrar_descripcion("Sexo biológico")

    crear_grafico(
        df_filtrado,
        "Sexo biológico"
    )


# =====================================================
# 19. TABLA DE DATOS OCULTA
# =====================================================

st.divider()

with st.expander(
    "📂 Consultar base de datos de estudiantes",
    expanded=False
):

    st.markdown("### Registros de estudiantes")

    st.caption(
        f"Total de registros encontrados: "
        f"{len(df_filtrado):,}"
    )

    st.dataframe(
        df_filtrado,
        use_container_width=True,
        height=450,
        hide_index=True
    )

    # Descargar información filtrada

    csv = df_filtrado.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="⬇️ Descargar datos filtrados",
        data=csv,
        file_name="estudiantes_filtrados.csv",
        mime="text/csv",
        use_container_width=True
    )


# =====================================================
# 20. PIE DE PÁGINA
# =====================================================

st.divider()

st.html("""
<div style="
    text-align: center;
    padding: 20px;
    color: #887777;
    font-size: 12px;
    line-height: 2;
">

    <b>🎓 DASHBOARD DE ESTUDIANTES MATRICULADOS</b><br>

    Institución Universitaria Colegio Mayor de Antioquia<br>

    Plataforma de visualización y análisis académico

</div>
""")
