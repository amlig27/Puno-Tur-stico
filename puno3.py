"""
PUNO TRAVEL GUIDE
streamlit run puno_streamlit.py

Para agregar fotos: crea carpeta "imagenes/" con archivos
nombrados igual que la clave "img" de cada actividad (ej: imagenes/uros.jpg)
"""
import streamlit as st
from pathlib import Path
import base64

st.set_page_config(page_title="Puno Travel Guide", page_icon="🌊", layout="wide")

IMG_DIR = Path("imagenes")

def get_img(key):
    for ext in ("jpg","jpeg","png","webp"):
        p = IMG_DIR / f"{key}.{ext}"
        if p.exists():
            mime = "jpeg" if ext in ("jpg","jpeg") else ext
            return f"data:image/{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"
    return None

TIPOS = {
    "🌾 Rural": {
        "actividades": [
            {"nombre":"Comunidad Llachón",    "desc":"Vive con familia aymara a orillas del lago. Tejido en telar, balsas de totora y cocina en fogón de barro.","dur":"1-2 días",    "dif":"Fácil",   "precio":"S/ 80-150","img":"llachon"},
            {"nombre":"Isla Taquile",          "desc":"Patrimonio UNESCO. Terrazas incas, almuerzo comunitario y tejidos milenarios en el lago Titicaca.","dur":"Día completo","dif":"Fácil",   "precio":"S/ 60-90", "img":"taquile"},
            {"nombre":"Granja de alpacas",     "desc":"Esquila, hilado artesanal y tienda de fibra fina en granja familiar de Chucuito con vista al lago.","dur":"Medio día",   "dif":"Fácil",   "precio":"S/ 40-60", "img":"alpacas"},
            {"nombre":"Pesca artesanal",       "desc":"Antes del alba con pescadores locales en balsas de totora. Técnicas ancestrales y desayuno a orillas del lago.","dur":"3-4 horas",   "dif":"Fácil",   "precio":"S/ 35-55", "img":"pesca"},
            {"nombre":"Siembra andina",        "desc":"Papa nativa con chakitaqlla (arado de pie) en la Península de Capachica.","dur":"Medio día",   "dif":"Moderada","precio":"S/ 50-70", "img":"siembra"},
            {"nombre":"Astronomía rural",      "desc":"La Vía Láctea desde 3,800 msnm con guía de astronomía andina. Lejos de toda contaminación lumínica.","dur":"2-3 horas",   "dif":"Fácil",   "precio":"S/ 45-65", "img":"astronomia","nuevo":True},
            {"nombre":"Plantas medicinales",   "desc":"Recorrido con curanderos por jardines de muña, cola de caballo y plantas del altiplano.","dur":"2 horas",     "dif":"Fácil",   "precio":"S/ 30-50", "img":"plantas"},
        ],
        "tip": "🧥 Lleva ropa en capas. Las noches bajan hasta -2°C incluso en verano altiplánico.",
    },
    "🏛️ Cultural": {
        "actividades": [
            {"nombre":"Islas Flotantes Uros",  "desc":"Únicas islas artificiales del mundo, hechas de totora. Ecosistema vivo desde antes del Imperio Inca.","dur":"Medio día",   "dif":"Fácil",   "precio":"S/ 50-80", "img":"uros"},
            {"nombre":"Chullpas de Sillustani","desc":"Torres funerarias colla de hasta 12m. Atardecer sobre el lago Umayo es uno de los más fotogénicos del Perú.","dur":"Medio día",   "dif":"Fácil",   "precio":"S/ 45-70", "img":"sillustani"},
            {"nombre":"Museo Carlos Dreyer",   "desc":"Colección completa: piezas Pucará, Tiahuanaco e Inca. Cráneos de deformación ritual y quipus originales.","dur":"2 horas",     "dif":"Fácil",   "precio":"S/ 10-20", "img":"museo"},
            {"nombre":"Festival Candelaria",   "desc":"El mayor carnaval andino (febrero). 150+ danzas, 200 bandas, 40,000 bailarines. Patrimonio UNESCO.","dur":"2-3 días",    "dif":"Fácil",   "precio":"Libre",    "img":"candelaria"},
            {"nombre":"Catedral de Puno",      "desc":"Barroco mestizo del s. XVII con elementos andinos únicos. La peatonal Calle Lima conserva arquitectura colonial.","dur":"2 horas",     "dif":"Fácil",   "precio":"Libre",    "img":"catedral"},
            {"nombre":"Taller cerámica Pucará","desc":"Cerámica con artesanos herederos de 3,000 años de tradición. Te llevas tu pieza cocida en horno de barro.","dur":"3 horas",     "dif":"Fácil",   "precio":"S/ 60-90", "img":"ceramica","nuevo":True},
            {"nombre":"Ruta de danzas",        "desc":"Talleres de las comparsas más antiguas: Diablada, Morenada y Qhapaq Chuncho.","dur":"Medio día",   "dif":"Fácil",   "precio":"S/ 55-75", "img":"danzas"},
        ],
        "tip": "🎫 Contrata guía certificado MINCETUR en Plaza de Armas (S/60-120).",
    },
    "🍽️ Gastronómico": {
        "actividades": [
            {"nombre":"Trucha del Titicaca",   "desc":"La trucha arco iris del lago al ajo, a la plancha o en ceviche. El plato emblema de Puno.","dur":"1-2 horas",   "dif":"Fácil",   "precio":"S/ 20-40", "img":"trucha"},
            {"nombre":"Tour papas nativas",    "desc":"Más de 300 variedades del altiplano. Mercado, historia y clase de cocina andina incluida.","dur":"Medio día",   "dif":"Fácil",   "precio":"S/ 60-90", "img":"papas"},
            {"nombre":"Chichería artesanal",   "desc":"5,000 años de chicha de jora. Proceso familiar y rol ceremonial en la cosmovisión andina.","dur":"2 horas",     "dif":"Fácil",   "precio":"S/ 25-40", "img":"chicha"},
            {"nombre":"Restaurante Mojsa",     "desc":"El mejor de Puno: quinoa, cañihua y carachi del lago en haute cuisine andina.","dur":"2 horas",     "dif":"Fácil",   "precio":"S/ 80-150","img":"mojsa"},
            {"nombre":"Mercado Laykakota",     "desc":"Desde las 5am: mantequilla de alpaca, api morado caliente. El mejor desayuno puneño por S/5.","dur":"1-2 horas",   "dif":"Fácil",   "precio":"S/ 5-20",  "img":"mercado"},
            {"nombre":"Granos andinos",        "desc":"Quinoa, kiwicha, cañihua y tarwi: cata guiada con maridaje de infusiones ancestrales.","dur":"2 horas",     "dif":"Fácil",   "precio":"S/ 45-70", "img":"quinua","nuevo":True},
            {"nombre":"Dulcería colonial",     "desc":"Rosquetes de anís, turtillas de maíz y leche asada con canela: la repostería del altiplano.","dur":"1 hora",      "dif":"Fácil",   "precio":"S/ 20-35", "img":"dulces"},
        ],
        "tip": "☕ Mejor desayuno: té de muña + pan de horno + queso fresco. S/5 en cualquier mercado.",
    },
    "🧗 Aventura": {
        "actividades": [
            {"nombre":"Kayak al amanecer",      "desc":"El lago más alto del mundo a 3,812 msnm. La luz del amanecer sobre los Andes es absolutamente irreal.","dur":"3-4 horas",   "dif":"Moderada","precio":"S/ 80-130", "img":"kayak"},
            {"nombre":"Ciclismo a Cutimbo",     "desc":"30km en mountain bike con vistas al lago y volcanes hasta las chullpas de Cutimbo.","dur":"Día completo","dif":"Moderada","precio":"S/ 90-140", "img":"ciclismo"},
            {"nombre":"Trekking Isla del Sol",  "desc":"Isla sagrada del Sol inca. Caminata de 7km con ruinas en cada kilómetro. Requiere pasaporte.","dur":"2 días",      "dif":"Moderada","precio":"S/ 200-350","img":"islasol"},
            {"nombre":"Escalada Silpani",       "desc":"Formaciones volcánicas a 30min de Puno. Rutas 5a-7c UIAA. Las más largas del altiplano.","dur":"Día completo","dif":"Alta",    "precio":"S/ 120-180","img":"escalada"},
            {"nombre":"Windsurf Titicaca",      "desc":"Viento constante y extensión del lago crean condiciones únicas. Base náutica en Chucuito.","dur":"Medio día",   "dif":"Moderada","precio":"S/ 100-160","img":"windsurf","nuevo":True},
            {"nombre":"Nevado Chachani 6,057m", "desc":"El 6,000m más accesible del Perú. Sin glaciar activo. Vistas desde la cima al lago Titicaca.","dur":"2-3 días",    "dif":"Alta",    "precio":"S/ 400-600","img":"chachani"},
            {"nombre":"Snorkel en el Titicaca", "desc":"A 10m: ranas gigantes endémicas y bosques de algas que solo existen en este lago.","dur":"2-3 horas",   "dif":"Moderada","precio":"S/ 90-140", "img":"snorkel","nuevo":True},
        ],
        "tip": "🌿 Aclimatate mínimo 48h antes de actividades intensas. La coca es el mejor aliado.",
    },
    "🧘 Espiritual": {
        "actividades": [
            {"nombre":"Pago a la Tierra",      "desc":"Ofrenda a la Pachamama con paqo certificado. Coca, chicha y elementos simbólicos ancestrales.","dur":"2-3 horas",   "dif":"Fácil",   "precio":"S/ 80-150","img":"pachamama"},
            {"nombre":"Meditación amanecer",   "desc":"El silencio del altiplano y la luz naranja sobre el Titicaca crean un escenario que detiene el tiempo.","dur":"2 horas",     "dif":"Fácil",   "precio":"S/ 50-80", "img":"meditacion"},
            {"nombre":"Termas de Putina",      "desc":"Aguas minerales 38-42°C a 2h de Puno. Pozas al aire libre con vista a montañas nevadas.","dur":"Día completo","dif":"Fácil",   "precio":"S/ 40-70", "img":"termas"},
            {"nombre":"Retiro en Amantaní",    "desc":"Sin carreteras ni hoteles. Familias locales y estrellas desde 4,100m.","dur":"2 días",      "dif":"Fácil",   "precio":"S/ 100-160","img":"amantani"},
            {"nombre":"Lectura de coca",       "desc":"Los yatiris aymaras leen hojas de coca. Práctica oracular de más de 2,000 años.","dur":"1 hora",      "dif":"Fácil",   "precio":"S/ 40-80", "img":"coca"},
            {"nombre":"Yoga frente al lago",   "desc":"Hatha yoga al atardecer con el Titicaca como horizonte. La altitud amplifica la experiencia.","dur":"1.5 horas",  "dif":"Fácil",   "precio":"S/ 45-65", "img":"yoga"},
            {"nombre":"Retiro de silencio",    "desc":"48h en Capachica: yoga, vipassana y caminata consciente en la península más tranquila del lago.","dur":"2 días",      "dif":"Fácil",   "precio":"S/ 250-380","img":"retiro","nuevo":True},
        ],
        "tip": "🙏 El Titicaca es sagrado. Antes de entrar al agua o las islas, pide permiso en voz baja.",
    },
}

# ── CSS ────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@400;500;600;700&display=swap');
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;background:#eef2f7;color:#0f172a}
.stApp{background:#eef2f7}
#MainMenu,footer,header{visibility:hidden}
.block-container{padding:2rem 3rem 5rem;max-width:1180px;margin:auto}
h1,h2,h3{font-family:'DM Serif Display',serif}
input:-webkit-autofill,input:-webkit-autofill:hover,input:-webkit-autofill:focus{-webkit-box-shadow:0 0 0 1000px #fff inset!important;-webkit-text-fill-color:#0f172a!important}
.hero{text-align:center;padding:2.5rem 0 2rem}
.hero-badge{display:inline-flex;align-items:center;gap:.4rem;font-size:.72rem;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:#92400e;background:#fef3c7;border:2px solid #f59e0b;padding:.3rem 1rem;border-radius:100px;margin-bottom:1rem}
.hero h1{font-size:clamp(2.5rem,5vw,4rem);color:#0f172a;margin:0 0 .5rem;line-height:1.05}
.hero-sub{font-size:1.05rem;color:#475569}
.slabel{font-size:.68rem;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:#1e3a5f;margin:1.8rem 0 .7rem;display:block}
label{color:#334155!important;font-size:.87rem!important;font-weight:600!important}
.stTextInput input{background:#fff!important;border:2px solid #c8d4e3!important;border-radius:9px!important;color:#0f172a!important;box-shadow:0 1px 4px rgba(0,0,0,.07)!important}
.stTextInput input:focus{border-color:#1e3a5f!important;box-shadow:0 0 0 3px rgba(30,58,95,.12)!important}
.stSelectbox>div>div{background:#fff!important;border:2px solid #c8d4e3!important;border-radius:9px!important;color:#0f172a!important}
div[role="radiogroup"] label{background:#fff!important;border:2px solid #c8d4e3!important;border-radius:100px!important;color:#334155!important;padding:.45rem 1.2rem!important;font-size:.88rem!important;font-weight:600!important}
div[role="radiogroup"] label:has(input:checked){background:#1e3a5f!important;border-color:#1e3a5f!important;color:#fff!important}
.stButton button{background:#1e3a5f!important;color:#fff!important;font-family:'DM Sans',sans-serif!important;font-weight:700!important;font-size:.95rem!important;border:none!important;border-radius:10px!important;width:100%!important;padding:.75rem 2rem!important;box-shadow:0 4px 14px rgba(30,58,95,.25)!important}
.stButton button:hover{background:#2d5282!important}
.result-header{background:linear-gradient(135deg,#1e3a5f,#2d5282);border-radius:16px;padding:1.8rem 2.2rem;margin:2rem 0 1.5rem;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:1rem;box-shadow:0 6px 24px rgba(30,58,95,.3)}
.result-header h2{font-size:2rem;color:#fff;margin:0 0 .25rem}
.result-header p{color:#bfdbfe;margin:0;font-size:.92rem}
.rtag{background:rgba(255,255,255,.15);border:1.5px solid rgba(255,255,255,.3);color:#fff;border-radius:100px;padding:.3rem .85rem;font-size:.77rem;font-weight:600}
.sec-title{font-family:'DM Serif Display',serif;font-size:1.7rem;color:#0f172a;margin:2rem 0 1rem;padding-bottom:.7rem;border-bottom:3px solid #1e3a5f}
.tip-box{background:#f0fdf4;border-left:4px solid #16a34a;border-radius:0 12px 12px 0;padding:1rem 1.4rem;margin:1.2rem 0;font-size:.9rem;color:#14532d;line-height:1.6;box-shadow:0 2px 8px rgba(22,163,74,.1)}
.tip-box strong{color:#16a34a}
.info-card{background:#fff;border:2px solid #d1dae8;border-radius:13px;padding:1.3rem;height:100%;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.info-label{font-size:.67rem;letter-spacing:2.5px;text-transform:uppercase;color:#1e3a5f;margin-bottom:.8rem;font-weight:700}
.info-card p{font-size:.85rem;color:#475569;margin:.35rem 0;line-height:1.5}
.info-card strong{color:#1e293b}
.footer{text-align:center;color:#64748b;font-size:.78rem;padding:2.5rem 0 0}
</style>
""", unsafe_allow_html=True)

# ── Hero ───────────────────────────────────────────────────────────────────────
st.markdown('<div class="hero"><div class="hero-badge">🌏 Perú · Altiplano · 3,812 msnm</div><h1>Descubre Puno</h1><p class="hero-sub">Tu guía personalizada del lago sagrado de los Andes</p></div>', unsafe_allow_html=True)

# ── Formulario ─────────────────────────────────────────────────────────────────
st.markdown('<span class="slabel">Tu perfil de viajero</span>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
with c1:
    origen = st.text_input("Ciudad / País de origen", value="", key="origen", autocomplete="off")
with c2:
    grupo = st.selectbox("Viajo con", ["Solo/a","En pareja","Con familia","Con amigos","Grupo organizado"])
with c3:
    dias = st.selectbox("Días en Puno", ["1 día","2 días","3 días","4-5 días","1 semana","Más de 1 semana"])

c4, c5, c6 = st.columns(3)
with c4:
    edad = st.selectbox("Edad", ["18-25 años","26-35 años","36-50 años","51-65 años","65+"])
with c5:
    presupuesto = st.selectbox("Presupuesto / día", ["Bajo (< S/80)","Medio (S/80-200)","Alto (S/200-400)","Premium (> S/400)"])
with c6:
    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)

st.markdown('<span class="slabel" style="margin-top:1rem">Tipo de experiencia</span>', unsafe_allow_html=True)
tipo_sel = st.radio("tipo", list(TIPOS.keys()), horizontal=True, label_visibility="collapsed")

st.markdown("<br>", unsafe_allow_html=True)
generar = st.button("Ver mis recomendaciones →")

# ── Resultado ──────────────────────────────────────────────────────────────────
if generar:
    d    = TIPOS[tipo_sel]
    acts = d["actividades"]

    tags = "&nbsp;".join(f'<span class="rtag">{t}</span>' for t in [
        f"📍 {origen.strip() or 'Visitante'}", f"👥 {grupo}", f"📅 {dias}", f"💰 {presupuesto}"
    ])
    st.markdown(f'<div class="result-header"><div><h2>{tipo_sel}</h2><p>Puno, Perú</p></div><div style="display:flex;flex-wrap:wrap;gap:.45rem">{tags}</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-title">Actividades recomendadas</div>', unsafe_allow_html=True)

    # ── Renderizar tarjetas — HTML construido como string puro, sin saltos ──
    for row_i in range(0, len(acts), 3):
        fila = acts[row_i : row_i + 3]
        cols = st.columns(3, gap="medium")

        for j in range(3):
            with cols[j]:
                if j >= len(fila):
                    st.markdown('<div style="height:370px;visibility:hidden;"></div>', unsafe_allow_html=True)
                    continue

                act  = fila[j]
                idx  = row_i + j + 1
                dif  = act["dif"]
                dcls = {"Fácil":"b-easy","Moderada":"b-mid","Alta":"b-hard"}.get(dif,"b-easy")

                # Badge nuevo
                nuevo_html = '<span class="badge b-new">\u2736 Nuevo</span>' if act.get("nuevo") else ""

                # Imagen o placeholder — usando st.image para evitar HTML roto
                img_src = get_img(act["img"])

                # Construir tarjeta en una sola línea sin f-string anidado complejo
                card_top = '<div style="background:#fff;border:2px solid #d1dae8;border-radius:14px;overflow:hidden;height:370px;display:flex;flex-direction:column;box-shadow:0 2px 10px rgba(0,0,0,.07)">'

                if img_src:
                    img_part = '<img src="' + img_src + '" style="width:100%;height:160px;object-fit:cover;display:block;flex-shrink:0"/>'
                else:
                    img_part = '<div style="width:100%;height:160px;flex-shrink:0;background:linear-gradient(135deg,#dce7f5,#eef2f7);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px"><span style="font-size:2rem">📷</span><span style="font-size:.65rem;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:#7b93b0">Agrega tu foto</span></div>'

                body_part = (
                    '<div style="padding:.85rem 1rem 1rem;flex:1;display:flex;flex-direction:column;overflow:hidden">'
                    + '<div style="font-size:.6rem;font-weight:700;letter-spacing:2.5px;color:#1e3a5f;text-transform:uppercase;margin-bottom:.25rem">0' + str(idx) + '</div>'
                    + '<div style="font-family:\'DM Serif Display\',serif;font-size:1rem;color:#0f172a;margin-bottom:.3rem;line-height:1.3">' + act["nombre"] + '</div>'
                    + '<div style="font-size:.8rem;color:#475569;line-height:1.5;margin-bottom:.5rem;flex:1;overflow:hidden">' + act["desc"] + '</div>'
                    + '<div style="display:flex;flex-wrap:wrap;gap:.3rem;margin-top:auto">'
                    + '<span class="badge b-dur">⏱ ' + act["dur"] + '</span>'
                    + '<span class="badge ' + dcls + '">⚡ ' + dif + '</span>'
                    + '<span class="badge b-prec">' + act["precio"] + '</span>'
                    + nuevo_html
                    + '</div>'
                    + '</div>'
                )

                card_html = card_top + img_part + body_part + '</div>'

                # CSS de badges inline para no depender del bloque <style> en columnas
                badges_css = '<style>.badge{font-size:.7rem;font-weight:700;padding:.22rem .65rem;border-radius:100px;border:2px solid transparent;display:inline-flex;align-items:center}.b-dur{background:#eff6ff;color:#1d4ed8;border-color:#93c5fd}.b-easy{background:#dcfce7;color:#15803d;border-color:#86efac}.b-mid{background:#fef9c3;color:#a16207;border-color:#fde047}.b-hard{background:#fee2e2;color:#b91c1c;border-color:#fca5a5}.b-prec{background:#fef3c7;color:#92400e;border-color:#fcd34d}.b-new{background:#ede9fe;color:#6d28d9;border-color:#c4b5fd}</style>'

                st.markdown(badges_css + card_html, unsafe_allow_html=True)

    st.markdown(f'<div class="tip-box"><strong>Consejo del guía —</strong> {d["tip"]}</div>', unsafe_allow_html=True)

    st.markdown('<div class="sec-title">Información práctica</div>', unsafe_allow_html=True)
    i1, i2, i3 = st.columns(3)
    with i1:
        st.markdown('<div class="info-card"><div class="info-label">Clima</div><p><strong>Temperatura</strong> 5°C – 18°C</p><p><strong>Época seca</strong> Mayo – Octubre</p><p><strong>Época lluviosa</strong> Nov – Abril</p><p><strong>Altitud</strong> 3,812 msnm</p></div>', unsafe_allow_html=True)
    with i2:
        st.markdown('<div class="info-card"><div class="info-label">Cómo llegar</div><p><strong>Desde Cusco</strong> Bus 6h · S/35-80</p><p><strong>Desde Arequipa</strong> Bus 6h · S/30-70</p><p><strong>Vuelo</strong> Aeropuerto Juliaca 45min</p><p><strong>Bolivia</strong> Bus a Copacabana 3h</p></div>', unsafe_allow_html=True)
    with i3:
        st.markdown('<div class="info-card"><div class="info-label">Tips esenciales</div><p><strong>Moneda</strong> Sol peruano (S/)</p><p><strong>Soroche</strong> Reposa las primeras 24h</p><p><strong>Agua</strong> Solo embotellada</p><p><strong>Emergencias</strong> 105 PNP · 106 Salud</p></div>', unsafe_allow_html=True)

st.markdown('<div class="footer">Puno Travel Guide · Lago Titicaca, Perú</div>', unsafe_allow_html=True)
