import streamlit as st
import json

st.set_page_config(layout="wide", page_title="Malla Curricular - Ing. de Alimentos UNA", initial_sidebar_state="expanded")

# --- 🎨 CSS INSPIRADO EN UNIMALLA Y PANEL CIRCULAR ---
st.markdown("""
<style>
    .stApp { background-color: #1e1e20; }
    
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px dashed #4b4b4d !important;
        border-radius: 8px !important;
        background-color: #252526 !important;
        padding: 5px;
    }
    
    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        border: 1px solid #71717a !important;
        background-color: #2d2d30 !important;
    }
    
    h1, h2, h3 { color: #e4e4e7 !important; font-weight: 600 !important; }
    p, span, label { color: #a1a1aa !important; }
    
    [data-testid="stMetricValue"] { color: #8b5cf6 !important; }
    
    button[kind="secondary"] {
        border-color: #ef4444 !important;
        color: #ef4444 !important;
    }
    button[kind="secondary"]:hover {
        background-color: #ef4444 !important;
        color: white !important;
    }
    
    /* Diseño de la Leyenda Visual */
    .leyenda-container {
        display: flex;
        flex-wrap: wrap;
        gap: 20px;
        justify-content: center;
        background-color: #252526;
        padding: 12px 20px;
        border-radius: 8px;
        border: 1px solid #4b4b4d;
        margin-bottom: 25px;
        font-size: 0.95rem;
    }
    .leyenda-item {
        display: flex;
        align-items: center;
        gap: 6px;
    }
</style>
""", unsafe_allow_html=True)

# --- BASE DE DATOS COMPLETA DE LA MALLA ---
materias = {
    "ING": {"nombre": "Examen de Admisión", "correlativas": [], "nivel": 0},
    "QGEN": {"nombre": "Química General", "correlativas": ["ING"], "nivel": 1},
    "GEOA": {"nombre": "Geometría Analítica", "correlativas": ["ING"], "nivel": 1},
    "CAL1": {"nombre": "Cálculo I", "correlativas": ["ING"], "nivel": 1},
    "COMP": {"nombre": "Computación y algoritmia", "correlativas": ["ING"], "nivel": 1},
    "GUA": {"nombre": "Guaraní", "correlativas": ["ING"], "nivel": 1},
    "SEM1": {"nombre": "Seminario I", "correlativas": ["ING"], "nivel": 1},
    "CAL2": {"nombre": "Cálculo II", "correlativas": ["GEOA", "CAL1"], "nivel": 2},
    "ALGL": {"nombre": "Álgebra Lineal", "correlativas": ["GEOA"], "nivel": 2},
    "QCAIN": {"nombre": "Química Inorgánica", "correlativas": ["QGEN"], "nivel": 2},
    "FIS1": {"nombre": "Física I", "correlativas": ["GEOA", "CAL1"], "nivel": 2},
    "SEM2": {"nombre": "Seminario II", "correlativas": ["SEM1"], "nivel": 2},
    "EXPG": {"nombre": "Expresión Gráfica", "correlativas": ["COMP"], "nivel": 2},
    "ECUD": {"nombre": "Ecuaciones Diferenciales", "correlativas": ["CAL2", "FIS1", "ALGL"], "nivel": 3},
    "FIS2": {"nombre": "Física II", "correlativas": ["FIS1"], "nivel": 3},
    "QCAO": {"nombre": "Química Orgánica", "correlativas": ["QCAIN"], "nivel": 3},
    "QCAA1": {"nombre": "Química Analítica I", "correlativas": ["QCAIN"], "nivel": 3},
    "ESTA": {"nombre": "Estadística", "correlativas": ["COMP"], "nivel": 3},
    "TER1": {"nombre": "Termodinámica I", "correlativas": ["FIS2", "ECUD"], "nivel": 4},
    "FIS3": {"nombre": "Física III", "correlativas": ["FIS2", "CAL2"], "nivel": 4},
    "CALN": {"nombre": "Cálculo Numérico", "correlativas": ["COMP", "ECUD"], "nivel": 4},
    "QCAA2": {"nombre": "Química Analítica II", "correlativas": ["QCAA1", "QCAO"], "nivel": 4},
    "QBA": {"nombre": "Química y Bioquímica de Alim.", "correlativas": ["QCAO", "QCAA1"], "nivel": 4},
    "BME": {"nombre": "Balances de masa y energía", "correlativas": ["TER1"], "nivel": 5},
    "FQA": {"nombre": "Fisicoquímica de Alimentos", "correlativas": ["TER1", "QCAA2"], "nivel": 5},
    "MIC": {"nombre": "Metodol. de Investigación", "correlativas": ["QCAA1", "ESTA"], "nivel": 5},
    "ELEC": {"nombre": "Electrotecnia", "correlativas": ["FIS3"], "nivel": 5},
    "CTM": {"nombre": "Ciencia y Tec. de Materiales", "correlativas": ["TER1"], "nivel": 5},
    "OPT1": {"nombre": "Optativa I", "correlativas": [], "nivel": 5},
    "FT1": {"nombre": "Fenómenos de Transporte I", "correlativas": ["BME", "FQA"], "nivel": 6},
    "ANA": {"nombre": "Análisis de Alimentos", "correlativas": ["FQA", "ESTA", "QBA"], "nivel": 6},
    "TER2": {"nombre": "Termodinámica II", "correlativas": ["BME", "FQA"], "nivel": 6},
    "MICRO": {"nombre": "Microbiología de Alimentos", "correlativas": ["QBA"], "nivel": 6},
    "OPT3": {"nombre": "Optativa III", "correlativas": [], "nivel": 6},
    "FT2": {"nombre": "Fenómenos de Transporte II", "correlativas": ["FT1"], "nivel": 7},
    "OUA1": {"nombre": "Op. Unitarias en Ing. Alim. I", "correlativas": ["TER2", "FT1"], "nivel": 7},
    "SEG": {"nombre": "Seguridad en el Trabajo", "correlativas": ["ING"], "nivel": 7},
    "HGIA": {"nombre": "Higiene y Gestión de Inocuidad", "correlativas": ["MICRO"], "nivel": 7},
    "LAB1": {"nombre": "Lab. de Ing. de Alimentos I", "correlativas": ["FT1", "CALN", "TER2", "MIC", "CTM", "EXPG"], "nivel": 7},
    "OPT2": {"nombre": "Optativa II", "correlativas": [], "nivel": 7},
    "CEA": {"nombre": "Conservación y Envasado", "correlativas": ["MICRO"], "nivel": 8},
    "OUA2": {"nombre": "Op. Unitarias en Ing. Alim. II", "correlativas": ["FT2", "OUA1"], "nivel": 8},
    "GCIA": {"nombre": "Gestión de Calidad", "correlativas": ["HGIA", "ESTA"], "nivel": 8},
    "ICP": {"nombre": "Instr. y Control Procesos", "correlativas": ["OUA1", "ELEC"], "nivel": 8},
    "ASEN": {"nombre": "Análisis Sensorial", "correlativas": ["QBA", "ESTA"], "nivel": 8},
    "LAB2": {"nombre": "Lab. de Ing. de Alimentos II", "correlativas": ["FT2", "OUA1", "LAB1"], "nivel": 8},
    "OPT4": {"nombre": "Optativa IV", "correlativas": [], "nivel": 8},
    "OUA3": {"nombre": "Op. Unitarias en Ing. Alim. III", "correlativas": ["OUA2", "LAB2"], "nivel": 9},
    "LIA": {"nombre": "Legislación Industria Alim.", "correlativas": ["GCIA"], "nivel": 9},
    "PIA1": {"nombre": "Procesos Ind. Alimentaria I", "correlativas": ["OUA2"], "nivel": 9},
    "INGB": {"nombre": "Ingeniería Bioquímica", "correlativas": ["OUA2", "MICRO"], "nivel": 9},
    "ADM": {"nombre": "Administración", "correlativas": ["GCIA", "ESTA"], "nivel": 9},
    "LAB3": {"nombre": "Lab. de Ing. de Alimentos III", "correlativas": ["OUA2", "LAB2", "ICP"], "nivel": 9},
    "PIA2": {"nombre": "Procesos Ind. Alimentaria II", "correlativas": ["OUA3", "INGB", "ICP"], "nivel": 10},
    "SIM": {"nombre": "Simulación y Optimización", "correlativas": ["PIA1", "ICP"], "nivel": 10},
    "INGA": {"nombre": "Ingeniería Ambiental", "correlativas": ["PIA1", "INGB", "ICP"], "nivel": 10},
    "INGECO": {"nombre": "Ingeniería Económica", "correlativas": ["ADM"], "nivel": 11},
    "SEM3": {"nombre": "Seminario III (TFG)", "correlativas": ["OUA3", "LIA", "PIA1", "INGB", "ADM", "LAB3"], "nivel": 11},
    "TFG": {"nombre": "Trabajo de Grado", "correlativas": ["PIA2", "SIM", "INGA"], "nivel": 11},
    "PAS": {"nombre": "Pasantía", "correlativas": ["PIA2", "SIM", "INGA"], "nivel": 11},
}

MATERIAS_SIN_NOTA = ["ING", "SEM1", "SEM2", "SEM3"]

# --- LÓGICA DE DATOS ESTRICTA Y SENSITIVA ---
all_grades = []
st.session_state.aprobadas = []
st.session_state.cursando = []

if st.session_state.get("chk_ING", False):
    st.session_state.aprobadas.append("ING")

for codigo, info in materias.items():
    if codigo == "ING": continue
    
    estado = st.session_state.get(f"estado_{codigo}", "Pendiente ⚪")
    cumple_requisitos_motor = all(req in st.session_state.aprobadas for req in info['correlativas'])
    
    if estado == "Aprobada 🟢" and cumple_requisitos_motor:
        if codigo in MATERIAS_SIN_NOTA:
            st.session_state.aprobadas.append(codigo)
        else:
            intento = 1
            aprobacion_confirmada = False
            
            while True:
                nota_actual = st.session_state.get(f"nota_{codigo}_{intento}", 0)
                if nota_actual > 0:
                    all_grades.append(nota_actual)
                if nota_actual == 0:
                    break 
                if nota_actual > 1:
                    aprobacion_confirmada = True
                    break 
                intento += 1
            
            if aprobacion_confirmada:
                st.session_state.aprobadas.append(codigo)
                
    elif estado == "Cursando 🔵" and cumple_requisitos_motor:
        st.session_state.cursando.append(codigo)

# --- CORRECCIÓN MATEMÁTICA ---
total_materias_reales = len(materias) - 1
aprobadas_reales = [m for m in st.session_state.aprobadas if m != "ING"]
materias_aprobadas_count = len(aprobadas_reales)

porcentaje_avance = (materias_aprobadas_count / total_materias_reales) * 100 if total_materias_reales > 0 else 0
promedio_acumulado = sum(all_grades) / len(all_grades) if len(all_grades) > 0 else 0.0

# --- FUNCIONES DE GUARDADO Y CARGA ---
def get_backup_json():
    # Extrae todos los datos importantes de la sesión y los empaqueta
    data_to_save = {}
    for key in st.session_state.keys():
        if key.startswith("chk_") or key.startswith("estado_") or key.startswith("nota_"):
            data_to_save[key] = st.session_state[key]
    return json.dumps(data_to_save)

def cargar_backup(json_data):
    try:
        data = json.loads(json_data)
        for key, value in data.items():
            st.session_state[key] = value
        return True
    except:
        return False

# --- MENÚ LATERAL (SIDEBAR) REORGANIZADO ---
with st.sidebar:
    st.header("📊 Mi Progreso")
    
    st.markdown(f"""
    <style>
    .progress-circle {{
        position: relative;
        width: 130px;
        height: 130px;
        border-radius: 50%;
        background: conic-gradient(#8b5cf6 {porcentaje_avance}%, #3f3f46 {porcentaje_avance}%);
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 15px auto 30px auto;
        box-shadow: 0 4px 10px rgba(0,0,0,0.3);
    }}
    .progress-circle::before {{
        content: "";
        position: absolute;
        inset: 10px;
        background-color: var(--secondary-background-color);
        border-radius: 50%;
    }}
    .progress-value {{
        position: relative;
        font-size: 26px;
        font-weight: bold;
        color: #f4f4f5;
    }}
    </style>
    <div class="progress-circle">
        <div class="progress-value">{porcentaje_avance:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)
    
    col_sb1, col_sb2 = st.columns(2)
    col_sb1.metric("Aprobadas", f"{materias_aprobadas_count} / {total_materias_reales}")
    col_sb2.metric("Cursando", len(st.session_state.cursando))
    st.metric("Promedio Acumulado", f"{promedio_acumulado:.2f}")
    
    st.divider()

    st.header("📝 Inscripción")
    st.caption("Materias habilitadas para cursar.")
    
    hay_habilitadas = False
    for ano in range(1, 7):
        semestres_del_ano = [ano * 2 - 1, ano * 2]
        habilitadas_ano = []
        for nivel in semestres_del_ano:
            if nivel > 11: continue
            for codigo, info in materias.items():
                if info["nivel"] == nivel and codigo not in st.session_state.aprobadas and codigo not in st.session_state.cursando and codigo != "ING":
                    if all(req in st.session_state.aprobadas for req in info['correlativas']):
                        habilitadas_ano.append(f"✅ **{info['nombre']}** *(Sem. {nivel})*")
        
        if habilitadas_ano:
            hay_habilitadas = True
            st.markdown(f"**Año {ano}**")
            for mat in habilitadas_ano:
                st.write(mat)
            st.markdown("---")
            
    if not hay_habilitadas:
        if "ING" in st.session_state.aprobadas:
            st.success("No tienes materias pendientes por habilitar.")
        else:
            st.info("Aprueba el Examen de Admisión para habilitar materias.")
            
    st.divider()
    
    # --- SISTEMA DE GUARDADO ---
    st.header("💾 Mis Datos")
    st.caption("Guarda y recupera tu progreso.")
    
    # Descargar avance
    st.download_button(
        label="📥 Descargar Progreso (.json)",
        data=get_backup_json(),
        file_name="malla_progreso.json",
        mime="application/json",
        use_container_width=True
    )
    
    # Cargar avance
    uploaded_file = st.file_uploader("📤 Cargar Progreso anterior", type=["json"], label_visibility="collapsed")
    if uploaded_file is not None:
        if st.button("Restaurar Datos", type="primary", use_container_width=True):
            if cargar_backup(uploaded_file.getvalue()):
                st.rerun()
            else:
                st.error("Error al leer el archivo.")

    st.divider()
    if st.button("🗑️ Resetear Malla", use_container_width=True):
        st.session_state.clear()
        st.rerun()

# --- CUERPO PRINCIPAL ---
st.title("🎓 Malla Curricular UNA")
st.caption("Ingeniería de Alimentos - FCQ")

col_met1, col_met2, col_met3, col_met4 = st.columns(4)
col_met1.metric("Aprobadas", f"{materias_aprobadas_count} / {total_materias_reales}")
col_met2.metric("Cursando", len(st.session_state.cursando))
col_met3.metric("Avance", f"{porcentaje_avance:.1f}%")
col_met4.metric("Promedio Acumulado", f"{promedio_acumulado:.2f}")
st.progress(porcentaje_avance / 100)
st.divider()

# --- LEYENDA VISUAL ---
st.markdown("""
<div class="leyenda-container">
    <div class="leyenda-item">🟢 <b>Aprobada</b></div>
    <div class="leyenda-item">🔵 <b>Cursando</b></div>
    <div class="leyenda-item">⚪ <b>Pendiente</b> (Habilitada)</div>
    <div class="leyenda-item">🔒 <b>Bloqueada</b> (Faltan previas)</div>
</div>
""", unsafe_allow_html=True)

st.checkbox("🟢 Aprobar Examen de Admisión (ING)", key="chk_ING")
st.markdown("<br>", unsafe_allow_html=True)

# --- FUNCIÓN MAGISTRAL DE DIBUJO ---
def dibujar_materia(codigo, info, forzar_tarjeta=False):
    cumple_requisitos_ui = all(req in st.session_state.aprobadas for req in info['correlativas'])
    estado_actual = st.session_state.get(f"estado_{codigo}", "Pendiente ⚪")
    aprobacion_definitiva = codigo in st.session_state.aprobadas
    
    if not cumple_requisitos_ui: 
        icono = "🔒"
    else:
        icono = "⚪"
        if estado_actual == "Aprobada 🟢": icono = "🟢"
        elif estado_actual == "Cursando 🔵": icono = "🔵"
        
    def controles_materia():
        estado = st.selectbox(
            "Estado", 
            ["Pendiente ⚪", "Cursando 🔵", "Aprobada 🟢"], 
            key=f"estado_{codigo}", 
            label_visibility="collapsed",
            disabled=not cumple_requisitos_ui
        )
        
        if estado == "Aprobada 🟢" and codigo not in MATERIAS_SIN_NOTA and cumple_requisitos_ui:
            st.markdown("<div style='margin-top: 10px;'></div>", unsafe_allow_html=True)
            intento_draw = 1
            while True:
                nota_seleccionada = st.radio(
                    f"📝 **Intento {intento_draw}:**", 
                    options=[0, 1, 2, 3, 4, 5], 
                    format_func=lambda x: "---" if x == 0 else str(x),
                    key=f"nota_{codigo}_{intento_draw}", 
                    horizontal=True
                )
                
                if nota_seleccionada == 0: 
                    break 
                if nota_seleccionada > 1: 
                    break 
                intento_draw += 1

    if aprobacion_definitiva and not forzar_tarjeta:
        with st.expander(f"🟢 {info['nombre']} - Aprobada", expanded=False):
            st.caption(f"Cod: {codigo} | Req: {', '.join(info['correlativas']) or 'Ninguno'}")
            controles_materia()
    else:
        with st.container(border=True):
            st.markdown(f"**{icono} {info['nombre']}**")
            st.caption(f"Cod: {codigo} | Req: {', '.join(info['correlativas']) or 'Ninguno'}")
            controles_materia()

def procesar_semestre(nivel):
    materias_nivel = {cod: inf for cod, inf in materias.items() if inf["nivel"] == nivel}
    if not materias_nivel: return
    
    todas_aprobadas = True
    for cod in materias_nivel:
        if cod not in st.session_state.aprobadas:
            todas_aprobadas = False
            break

    if todas_aprobadas:
        with st.expander(f"✅ Semestre {nivel} (Completo)", expanded=False):
            for cod, inf in materias_nivel.items():
                dibujar_materia(cod, inf, forzar_tarjeta=True)
    else:
        st.markdown(f"**Semestre {nivel}**")
        for cod, inf in materias_nivel.items():
            dibujar_materia(cod, inf)

# --- GRILLA ESTILO KANBAN (AÑOS 1, 2, 3) ---
cols_arriba = st.columns(3)
años_arriba = [1, 2, 3]

for i, ano in enumerate(años_arriba):
    with cols_arriba[i]:
        st.markdown(f"<h3 style='text-align: center; color: #8b5cf6;'>Año {ano}</h3>", unsafe_allow_html=True)
        semestres = [ano * 2 - 1, ano * 2]
        for nivel in semestres:
            procesar_semestre(nivel)

st.markdown("<br><br>", unsafe_allow_html=True)

# --- GRILLA ESTILO KANBAN (AÑOS 4, 5, 6) ---
cols_abajo = st.columns(3)
años_abajo = [4, 5, 6]

for i, ano in enumerate(años_abajo):
    with cols_abajo[i]:
        st.markdown(f"<h3 style='text-align: center; color: #8b5cf6;'>Año {ano}</h3>", unsafe_allow_html=True)
        semestres = [ano * 2 - 1, ano * 2]
        for nivel in semestres:
            if nivel > 11: continue
            procesar_semestre(nivel)