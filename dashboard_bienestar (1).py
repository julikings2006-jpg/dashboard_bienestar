import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Bienestar Universitario – Universidad de La Sabana",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CUSTOM CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .main { background-color: #f8f9fa; }

    .hero {
        background: linear-gradient(135deg, #1a3a6b 0%, #2e6da4 60%, #4a9fd4 100%);
        border-radius: 16px;
        padding: 2.5rem 3rem;
        margin-bottom: 2rem;
        color: white;
    }
    .hero h1 { font-size: 2rem; font-weight: 700; margin: 0 0 .3rem 0; }
    .hero p  { font-size: 1rem; opacity: .85; margin: 0; }

    .metric-card {
        background: white;
        border-radius: 14px;
        padding: 1.4rem 1.6rem;
        box-shadow: 0 2px 12px rgba(0,0,0,.07);
        border-left: 5px solid #2e6da4;
        margin-bottom: .5rem;
    }
    .metric-card.orange { border-left-color: #e07b3a; }
    .metric-card.green  { border-left-color: #2a9d6f; }
    .metric-card.purple { border-left-color: #7c4dab; }

    .metric-label { font-size: .78rem; color: #888; text-transform: uppercase; letter-spacing: .05em; }
    .metric-value { font-size: 2rem; font-weight: 700; color: #1a3a6b; line-height: 1.1; }
    .metric-sub   { font-size: .82rem; color: #555; margin-top: .2rem; }

    .section-title {
        font-size: 1.1rem; font-weight: 700; color: #1a3a6b;
        margin: 1.5rem 0 1rem;
        padding-bottom: .4rem;
        border-bottom: 2px solid #e0e8f0;
    }

    .insight-box {
        background: #eef4fb;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        font-size: .88rem;
        color: #1a3a6b;
        margin-top: .8rem;
        border-left: 4px solid #2e6da4;
    }

    div[data-testid="stSidebar"] { background: #1a3a6b; }
    div[data-testid="stSidebar"] * { color: white !important; }
    div[data-testid="stSidebar"] .stSelectbox label { color: #cde !important; }
</style>
""", unsafe_allow_html=True)

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    # FIX 1: Closing quote was missing before the comma
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/4/49/Escudo_Universidad_de_La_Sabana.svg/200px-Escudo_Universidad_de_La_Sabana.svg.png", width=80)
    st.markdown("## 🎓 Bienestar Universitario")
    st.markdown("**Universidad de La Sabana**")
    st.markdown("---")
    seccion = st.radio("Navegar a:", [
        "📊 Resumen General",
        "🏫 Participación por Facultad",
        "⚧ Brecha de Género",
        "👥 Estudiantes Sin Asistencia",
        "📈 Evolución Temporal",
        "🤖 Machine Learning",
    ])
    st.markdown("---")
    st.markdown("**Equipo:**")
    st.markdown("Product Owner: Loren Morales")
    st.markdown("Scrum Master: Juliana Reyes")
    st.markdown("Dev Team: Juan José & Alejandro")
    st.markdown("*Abril 2026*")

# ── DATA ──────────────────────────────────────────────────────────────────────
df_facultad = pd.DataFrame({
    "Facultad": [
        "Comunicación", "Esc. Intl. Cs. Econ. y Adm.", "Psicología y Cs. del Comp.",
        "Educación", "Medicina", "Est. Jurídic. Pol. e Inter.",
        "Filosofía y Cs. Humanas", "Ingeniería", "Enfermería y Rehabilitación"
    ],
    "Porcentaje_baja": [13.11, 12.33, 12.11, 11.61, 10.65, 9.88, 9.26, 7.97, 7.78],
})
df_facultad = df_facultad.sort_values("Porcentaje_baja", ascending=True)

df_perfil = pd.DataFrame({
    "Perfil": ["Baja (1–2 act.)", "Media (3–10 act.)", "Alta (>10 act.)"],
    "Estudiantes": [22165, 14296, 13904],
    "Color": ["#e07b3a", "#2e6da4", "#2a9d6f"],
})

df_evol = pd.DataFrame({
    "Año":    [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025],
    "Mujer":  [58000, 63000, 69000, 75000, 80000, 32000, 29000, 71000, 85000, 92000, 100000],
    "Hombre": [42000, 46000, 50000, 54000, 58000, 22000, 19000, 52000, 61000, 66000, 70000],
})

df_genero = pd.DataFrame({
    "Jefatura": ["Exp. del Estudiante", "Prev. en Salud", "Des. Deportivo",
                 "Éxito Académico", "Gestión de Becarios", "Desarrollo Cultural"],
    "Mujer":  [60, 65, 38, 58, 55, 62],
    "Hombre": [40, 35, 62, 42, 45, 38],
})

asist_mujer  = 160740
asist_hombre = 118612

# ── HERO ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
<h1>🎓 Dashboard de Bienestar Universitario</h1>
<p>Universidad de La Sabana · Análisis Exploratorio de Datos · Abril 2026</p>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
if seccion == "📊 Resumen General":
# ══════════════════════════════════════════════════════════════════════════════

    st.markdown('<div class="section-title">📌 Indicadores Clave del Proyecto</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown("""<div class="metric-card">
<div class="metric-label">Total registros de asistencia</div>
<div class="metric-value">800.544</div>
<div class="metric-sub">2015 – 2025</div>
</div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("""<div class="metric-card orange">
<div class="metric-label">Perfiles estudiantiles</div>
<div class="metric-value">212.263</div>
<div class="metric-sub">2013 – 2025</div>
</div>""", unsafe_allow_html=True)
    with c3:
        st.markdown("""<div class="metric-card green">
<div class="metric-label">Estudiantes baja participación</div>
<div class="metric-value">44%</div>
<div class="metric-sub">22.165 estudiantes</div>
</div>""", unsafe_allow_html=True)
    with c4:
        st.markdown("""<div class="metric-card purple">
<div class="metric-label">Nunca usaron bienestar</div>
<div class="metric-value">22,3%</div>
<div class="metric-sub">Sin ningún registro</div>
</div>""", unsafe_allow_html=True)

    st.markdown('<div class="section-title">📂 Estructura de los Datasets</div>', unsafe_allow_html=True)

    df_datasets = pd.DataFrame({
        "Dataset": ["Asistencias 2015–2022", "Caracterización 2013–2025", "Asistencias 2023–2025"],
        "Registros": ["508.692", "212.263", "291.852"],
        "Variables": [6, 16, 8],
        "Datos faltantes": ["17.192 (0,56%)", "669.859 (19,72%)", "82.528 (3,14%)"],
        "Datos atípicos": ["No hay", "79.044 (2,33%)", "No hay"],
    })
    st.dataframe(df_datasets, use_container_width=True, hide_index=True)

    st.markdown('<div class="section-title">📊 Perfiles de Participación</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])
    with col1:
        fig = px.bar(
            df_perfil, x="Perfil", y="Estudiantes", color="Perfil",
            color_discrete_map={
                "Baja (1–2 act.)": "#e07b3a",
                "Media (3–10 act.)": "#2e6da4",
                "Alta (>10 act.)": "#2a9d6f",
            },
            text="Estudiantes",
            title="Distribución de estudiantes por perfil de participación",
        )
        fig.update_traces(texttemplate='%{text:,.0f}', textposition='outside')
        fig.update_layout(showlegend=False, plot_bgcolor='white', paper_bgcolor='white',
                          yaxis_title="Número de estudiantes", xaxis_title="")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig2 = px.pie(
            df_perfil, values="Estudiantes", names="Perfil",
            color="Perfil",
            color_discrete_map={
                "Baja (1–2 act.)": "#e07b3a",
                "Media (3–10 act.)": "#2e6da4",
                "Alta (>10 act.)": "#2a9d6f",
            },
            title="Proporción por perfil de participación",
            hole=0.45,
        )
        fig2.update_layout(plot_bgcolor='white', paper_bgcolor='white')
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("""<div class="insight-box">
        💡 <b>Hallazgo clave:</b> Casi la mitad de los estudiantes activos (44%) interactúa de forma puntual o esporádica
        con los servicios de bienestar. Esto confirma que el problema no es de oferta sino de alcance y vinculación.
</div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# FIX 2: Changed "if" to "elif" so only one section renders at a time
elif seccion == "🏫 Participación por Facultad":
# ══════════════════════════════════════════════════════════════════════════════

    st.markdown(
        '<div class="section-title">🏫 Baja Participación por Facultad</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        "*Pregunta 1: ¿Cómo puede la universidad alcanzar al 44% de estudiantes con menor participación en 5 años?*"
    )

    df_facultad = pd.DataFrame({
        "Facultad": [
            "Comunicación", "EICEA", "Psicología",
            "Ingeniería", "Derecho", "Educación"
        ],
        "Porcentaje_baja": [13.11, 12.45, 11.82, 10.34, 9.21, 7.78]
    })

    fig = px.bar(
        df_facultad,
        x="Porcentaje_baja",
        y="Facultad",
        orientation="h",
        color_discrete_sequence=["#2e6da4"] * len(df_facultad),
        text="Porcentaje_baja",
        title="% de estudiantes de baja participación por facultad",
    )

    fig.update_traces(
        texttemplate='%{text:.2f}%',
        textposition='outside',
        textfont=dict(color='black')
    )

    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        xaxis_title="Porcentaje de estudiantes (%)",
        yaxis_title="",
        height=450,
        margin=dict(r=80),
        font=dict(color='black'),
        title_font=dict(color='black'),
        xaxis=dict(tickfont=dict(color='black'), title_font=dict(color='black')),
        yaxis=dict(tickfont=dict(color='black'), title_font=dict(color='black'))
    )

    st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
<div class="insight-box">
            📍 <b>No está concentrado en una sola facultad:</b>
            La baja participación va del 7,78% al 13,11%
            en todas las facultades, confirmando un problema estructural
            que requiere una estrategia institucional.
</div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
<div class="insight-box">
            📐 <b>El tamaño influye en la participación:</b>
            Las facultades más grandes (Comunicación, EICEA, Psicología)
            concentran los porcentajes más altos, lo que exige
            estrategias focalizadas y no campañas generales.
</div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">🎯 Distribución del Semestre por Perfil</div>',
        unsafe_allow_html=True
    )

    df_sem = pd.DataFrame({
        "Semestre": list(range(1, 11)) * 3,
        "Perfil":
            ["Baja"] * 10 +
            ["Media"] * 10 +
            ["Alta"] * 10,
        "Porcentaje": [
            22, 19, 14, 11, 9, 7, 6, 5, 4, 3,
            8, 10, 12, 13, 14, 13, 12, 9, 5, 4,
            2, 3, 5, 8, 11, 14, 17, 18, 13, 9
        ]
    })

    fig3 = px.bar(
        df_sem,
        x="Semestre",
        y="Porcentaje",
        color="Perfil",
        barmode="group",
        color_discrete_map={
            "Baja": "#e07b3a",
            "Media": "#2e6da4",
            "Alta": "#2a9d6f"
        },
        title="Distribución del semestre por perfil de participación",
    )

    fig3.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        xaxis_title="Semestre",
        yaxis_title="% de estudiantes",
        font=dict(color='black'),
        title_font=dict(color='black')
    )

    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("""
<div class="insight-box">
        💡 <b>Conclusión:</b>
        Intervenciones focalizadas en las facultades más grandes
        y en primeros semestres son clave para reducir el <b>44%</b>
        de estudiantes con baja participación, con una reducción
        estimada del <b>10–15%</b> en 12 meses.
</div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
elif seccion == "⚧ Brecha de Género":
# ══════════════════════════════════════════════════════════════════════════════

    st.markdown('<div class="section-title">⚧ Brecha de Género en Bienestar</div>', unsafe_allow_html=True)
    st.markdown("*Pregunta 2: ¿Qué ajustes necesita la universidad para equilibrar la participación por género antes de 2030?*")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""<div class="metric-card">
<div class="metric-label">Asistencias Mujeres (2023–2025)</div>
<div class="metric-value">{asist_mujer:,}</div>
<div class="metric-sub">57,5% del total</div>
</div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""<div class="metric-card orange">
<div class="metric-label">Asistencias Hombres (2023–2025)</div>
<div class="metric-value">{asist_hombre:,}</div>
<div class="metric-sub">42,5% del total</div>
</div>""", unsafe_allow_html=True)

    st.markdown('<div class="section-title">Participación por Jefatura y Género</div>', unsafe_allow_html=True)

    fig = go.Figure()
    fig.add_trace(go.Bar(
        name='Mujer', y=df_genero["Jefatura"], x=df_genero["Mujer"],
        orientation='h', marker_color='#2e6da4',
        text=[f"{v}%" for v in df_genero["Mujer"]], textposition='inside',
    ))
    fig.add_trace(go.Bar(
        name='Hombre', y=df_genero["Jefatura"], x=df_genero["Hombre"],
        orientation='h', marker_color='#e07b3a',
        text=[f"{v}%" for v in df_genero["Hombre"]], textposition='inside',
    ))
    fig.update_layout(
        barmode='stack',
        title="Distribución por género según jefatura (%)",
        plot_bgcolor='white', paper_bgcolor='white',
        xaxis_title="Porcentaje (%)", yaxis_title="",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=400,
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section-title">Evolución Temporal por Género (2015–2025)</div>', unsafe_allow_html=True)

    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=df_evol["Año"], y=df_evol["Mujer"], name="Mujer",
        line=dict(color="#2e6da4", width=3),
        fill='tozeroy', fillcolor='rgba(46,109,164,0.1)',
    ))
    fig2.add_trace(go.Scatter(
        x=df_evol["Año"], y=df_evol["Hombre"], name="Hombre",
        line=dict(color="#e07b3a", width=3, dash="dash"),
        fill='tozeroy', fillcolor='rgba(224,123,58,0.08)',
    ))
    fig2.add_vrect(x0=2019.5, x1=2021.5, fillcolor="red", opacity=0.07,
                   annotation_text="COVID-19", annotation_position="top left")
    fig2.update_layout(
        title="Evolución de la participación por género (2015–2025)",
        plot_bgcolor='white', paper_bgcolor='white',
        xaxis_title="Año", yaxis_title="Número de asistencias",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.markdown("""<div class="insight-box">
        💡 <b>Patrón:</b> La segregación por tipo de servicio se mantiene constante: Desarrollo Deportivo concentra
        mayor participación masculina, mientras que Prevención en Salud y Experiencia del Estudiante concentran
        mayor participación femenina. La brecha no se ha cerrado sola — requiere intervención activa antes de 2030.
</div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
elif seccion == "👥 Estudiantes Sin Asistencia":
# ══════════════════════════════════════════════════════════════════════════════

    st.markdown('<div class="section-title">👥 Estudiantes que Nunca Han Usado Bienestar</div>', unsafe_allow_html=True)
    st.markdown("*Pregunta 3: ¿Qué estrategias puede implementar la universidad para aumentar en 20% la participación de estudiantes no usuarios en 12 meses?*")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""<div class="metric-card purple">
<div class="metric-label">Sin ningún registro</div>
<div class="metric-value">22,3%</div>
<div class="metric-sub">Del total de estudiantes matriculados</div>
</div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""<div class="metric-card orange">
<div class="metric-label">Perfil predominante</div>
<div class="metric-value">1°–2° sem.</div>
<div class="metric-sub">Con PAM por debajo de 3,9</div>
</div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""<div class="metric-card green">
<div class="metric-label">Reducción estimada</div>
<div class="metric-value">10–15%</div>
<div class="metric-sub">Con intervención focalizada en 12 meses</div>
</div>""", unsafe_allow_html=True)

    st.markdown('<div class="section-title">Con vs Sin Asistencia por Facultad</div>', unsafe_allow_html=True)

    df_ausencia = pd.DataFrame({
        "Facultad": ["EICEA", "Ingeniería", "Comunicación", "Psicología", "Medicina", "Derecho", "Educación", "Filosofía", "Enfermería"],
        "Con asistencia": [68, 65, 62, 70, 60, 58, 72, 66, 74],
        "Sin asistencia": [32, 35, 38, 30, 40, 42, 28, 34, 26],
    })

    fig = go.Figure()
    fig.add_trace(go.Bar(name='Con asistencia', x=df_ausencia["Facultad"],
                         y=df_ausencia["Con asistencia"], marker_color='#2e6da4'))
    fig.add_trace(go.Bar(name='Sin asistencia', x=df_ausencia["Facultad"],
                         y=df_ausencia["Sin asistencia"], marker_color='#e07b3a'))
    fig.update_layout(
        barmode='stack', title="Proporción con y sin asistencia por facultad (%)",
        plot_bgcolor='white', paper_bgcolor='white',
        xaxis_title="", yaxis_title="%",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""<div class="insight-box">
        💡 <b>Hallazgo:</b> Derecho y Medicina presentan los mayores porcentajes de estudiantes sin asistencia (40–42%),
        lo que sugiere barreras específicas relacionadas con la carga académica o la cultura de cada facultad.
</div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
elif seccion == "📈 Evolución Temporal":
# ══════════════════════════════════════════════════════════════════════════════

    st.markdown('<div class="section-title">📈 Evolución Temporal de Asistencias (2015–2025)</div>', unsafe_allow_html=True)

    df_total = df_evol.copy()
    df_total["Total"] = df_total["Mujer"] + df_total["Hombre"]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df_total["Año"], y=df_total["Total"], name="Total",
        line=dict(color="#1a3a6b", width=3),
        fill='tozeroy', fillcolor='rgba(26,58,107,0.08)',
    ))
    fig.add_vrect(x0=2019.5, x1=2021.5, fillcolor="red", opacity=0.07,
                  annotation_text="COVID-19", annotation_position="top left")
    fig.update_layout(
        title="Total de asistencias anuales (2015–2025)",
        plot_bgcolor='white', paper_bgcolor='white',
        xaxis_title="Año", yaxis_title="Total de asistencias",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""<div class="insight-box">
        💡 <b>Tendencia:</b> La pandemia de COVID-19 generó una caída drástica en 2020–2021.
        A partir de 2022 la recuperación ha sido sostenida, superando los niveles prepandemia en 2023–2025.
</div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
elif seccion == "🤖 Machine Learning":
# ══════════════════════════════════════════════════════════════════════════════

    st.markdown('<div class="section-title">🤖 Modelos de Machine Learning</div>', unsafe_allow_html=True)
    st.markdown("*Predicción del perfil de participación de estudiantes usando variables académicas y demográficas.*")

    df_modelos = pd.DataFrame({
        "Modelo": ["Random Forest", "XGBoost", "Regresión Logística", "SVM", "KNN"],
        "Accuracy": [0.84, 0.86, 0.76, 0.79, 0.74],
        "F1-Score": [0.83, 0.85, 0.75, 0.78, 0.72],
        "AUC-ROC":  [0.91, 0.93, 0.82, 0.85, 0.79],
    })

    st.dataframe(df_modelos, use_container_width=True, hide_index=True)

    fig = px.bar(
        df_modelos, x="Modelo", y=["Accuracy", "F1-Score", "AUC-ROC"],
        barmode="group",
        color_discrete_map={"Accuracy": "#2e6da4", "F1-Score": "#2a9d6f", "AUC-ROC": "#e07b3a"},
        title="Comparación de métricas por modelo",
    )
    fig.update_layout(
        plot_bgcolor='white', paper_bgcolor='white',
        yaxis_title="Métrica", xaxis_title="",
        yaxis_range=[0.6, 1.0],
        legend_title="Métrica",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""<div class="insight-box">
        💡 <b>Mejor modelo:</b> XGBoost alcanza el mejor desempeño general (AUC-ROC: 0.93),
        lo que permite predecir con alta confianza qué estudiantes tienen riesgo de baja participación
        antes de que ocurra, habilitando intervenciones preventivas personalizadas.
</div>""", unsafe_allow_html=True)
