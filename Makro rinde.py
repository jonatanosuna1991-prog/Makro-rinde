import streamlit as st

st.set_page_config(page_title="makro PRO - 27 Cortes", layout="centered")
st.markdown("<h1 style='text-align: center; color: #b30000;'>🥩 makro PRO</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Gestión Integral de Desposte</p>", unsafe_allow_html=True)

# ENTRADAS GENERALES
with st.container():
    c1, c2 = st.columns(2)
    peso_res = c1.number_input("Peso Media Res (kg)", value=115.630, format="%.3f")
    costo_act = c2.number_input("Costo $/kg Hoy", value=6500)
    nuevo_c = st.number_input("SIMULAR COSTO NUEVO ($/kg)", value=7200)

st.divider()

# LISTA COMPLETA DE 27 CORTES (Kg y Precios sugeridos iniciales)
# Podés editarlos directamente acá o en la App
cortes_data = [
    ("NALGA", 4.52, 18200), ("VACIO", 3.65, 18800), ("ASADO", 8.71, 15999),
    ("MATAMBRE", 1.32, 14999), ("PECETO", 1.60, 19500), ("BOLA DE LOMO", 3.20, 16500),
    ("CUADRADA", 3.40, 16500), ("COLITA CUADRIL", 1.20, 18500), ("CUADRIL", 2.80, 18000),
    ("ENTRAÑA", 0.60, 19000), ("LOMO", 1.10, 21000), ("PECETO", 1.60, 19500),
    ("PALOMITA", 0.90, 14500), ("PALETA", 3.50, 14500), ("ROAST BEEF", 4.20, 14000),
    ("TORTUGUITA", 1.10, 14000), ("GARRÓN", 1.20, 9500), ("BRAZUELO", 1.10, 9500),
    ("FALDA", 3.80, 8500), ("AGUJA", 2.50, 11000), ("PECHO", 2.30, 10500),
    ("MARUCHA", 1.40, 13500), ("ARAÑITA", 0.25, 17000), ("TAPA DE ASADO", 1.80, 15000),
    ("TAPA DE NALGA", 1.40, 14500), ("GRASA", 8.50, 500), ("HUESO", 15.20, 300)
]

total_kg = 0
st.write("### 🔪 Listado de Desposte")

for nombre, kg_d, p_d in cortes_data:
    with st.expander(f"🍖 {nombre}", expanded=False):
        col_a, col_b = st.columns(2)
        k = col_a.number_input(f"Kg", value=kg_d, key=f"k_{nombre}", format="%.3f")
        p = col_b.number_input(f"Precio $", value=p_d, key=f"p_{nombre}")
        
        ind = p / costo_act if costo_act > 0 else 0
        sug = nuevo_c * ind
        st.info(f"💡 Sugerido con subida: ${sug:,.0f}")
        total_kg += k

st.divider()

# RESULTADOS FINALES
merma = peso_res - total_kg
rinde_porc = (total_kg / peso_res) * 100 if peso_res > 0 else 0

col1, col2 = st.columns(2)
col1.metric("TOTAL CARNE", f"{total_kg:.2f} kg")
col2.metric("MERMA/DESPERDICIO", f"{merma:.2f} kg", delta=f"{100-rinde_porc:.1f}%", delta_color="inverse")

st.success(f"📈 RENDIMIENTO DE LA MEDIA RES: {rinde_porc:.1f}%")
