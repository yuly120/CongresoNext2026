import os
from flask import Flask, render_template

app = Flask(__name__)

EVENTOS = [
    # LUNES 23 DE NOVIEMBRE (CON IMAGEN 1 A 8)
    {
        "num": "01",
        "dia": "Lunes 23 Nov",
        "tipo": "Conferencia",
        "fecha": "Lunes 23 de noviembre · 09:00 - 10:00 a.m.",
        "titulo": "De las Palabras a la Inteligencia Artificial: PLN en Español",
        "ponente": "Dr. Víctor Giovanni Morales Trujillo",
        "descripcion": "En esta plática entendí la importancia que tiene el español en todo el mundo y por qué hace falta entrenar modelos de IA directamente en nuestro idioma. Me quedó claro que no basta con traducir todo del inglés, porque se pierde el contexto real de cómo hablamos nosotros.",
        "img_prefix": "image1"
    },
    {
        "num": "02",
        "dia": "Lunes 23 Nov",
        "tipo": "Conferencia",
        "fecha": "Lunes 23 de noviembre · 10:00 - 11:00 a.m.",
        "titulo": "Innovación digital con Inteligencia Artificial responsable e inclusiva: sesgos algorítmicos, transparencia y representación equitativa",
        "ponente": "Dra. Yenny Villuendas-Rey",
        "descripcion": "Aquí nos hablaron sobre la ética al crear inteligencia artificial. Aprendí que un sistema no solo debe dar respuestas rápidas, sino también ser justo y cuidar que los datos con los que aprende no tengan prejuicios ni pongan en riesgo la privacidad de las personas.",
        "img_prefix": "image2"
    },
    {
        "num": "03",
        "dia": "Lunes 23 Nov",
        "tipo": "Conferencia",
        "fecha": "Lunes 23 de noviembre · 11:00 a.m. - 12:00 p.m.",
        "titulo": "No se acabó el futuro: cómo trabajar con IA, LLMs y agentes sin quedarte atrás",
        "ponente": "Mtra. Erika Vilches González (Microsoft)",
        "descripcion": "Esta conferencia me ayudó a ver que la IA no nos va a quitar el trabajo, sino que va a cambiar cómo lo hacemos. Nos explicó de forma muy clara cómo funcionan por dentro los modelos de lenguaje y la diferencia entre usar un chat normal, un copiloto de ayuda y un agente que hace tareas por sí solo.",
        "img_prefix": "image3"
    },
    {
        "num": "04",
        "dia": "Lunes 23 Nov",
        "tipo": "Conferencia",
        "fecha": "Lunes 23 de noviembre · 01:00 - 02:00 p.m.",
        "titulo": "Hackeando Mentes: La ingeniería Social y su impacto en México",
        "ponente": "MGTI. Ricardo Luis Ignacio Sánchez",
        "descripcion": "En esta sesión vi que muchos ataques informáticos no ocurren por fallos técnicos, sino porque engañan a las personas con mensajes, correos o llamadas falsas. Aprendí a identificar esas trampas que juegan con la prisa o el miedo para no caer en ellas.",
        "img_prefix": "image4"
    },
    {
        "num": "05",
        "dia": "Lunes 23 Nov",
        "tipo": "Conferencia",
        "fecha": "Lunes 23 de noviembre · 02:00 - 03:00 p.m.",
        "titulo": "Ask Me Anything: Pregunta lo que quieras a un Ex-Googler y emprendedor en IA Responsable",
        "ponente": "Dr. Héctor Pérez-Urbina (Tlanextli Group)",
        "descripcion": "Fue una plática muy abierta de preguntas y respuestas donde el ponente nos contó cómo fue trabajar en Google y emprender su propio proyecto. El consejo que más me gustó fue que hagamos proyectos propios desde ahorita en la universidad y los tengamos bien documentados.",
        "img_prefix": "image5"
    },
    {
        "num": "06",
        "dia": "Lunes 23 Nov",
        "tipo": "Conferencia",
        "fecha": "Lunes 23 de noviembre · 03:00 - 04:00 p.m.",
        "titulo": "IA en entornos de desarrollo reales",
        "ponente": "Ing. Irving Jahir Ramírez Flores",
        "descripcion": "El ingeniero nos enseñó cómo se usan los asistentes de IA en equipos de programación de verdad para encontrar errores y avanzar más rápido. Eso sí, nos recalcó mucho que nunca debemos copiar y pegar código a ciegas, sino revisarlo y entenderlo bien.",
        "img_prefix": "image6"
    },
    {
        "num": "07",
        "dia": "Lunes 23 Nov",
        "tipo": "Conferencia",
        "fecha": "Lunes 23 de noviembre · 04:00 - 05:00 p.m.",
        "titulo": "Multimodal Architecture for Mobile Robot Navigation Combining Natural Language Commands and Learning from Demonstration",
        "ponente": "Mtro. Alexander Agudelo Cardenas",
        "descripcion": "Aquí vimos cómo se une la IA con la robótica para que un robot pueda entender órdenes habladas o escritas mientras ve por dónde va con sus cámaras. Me pareció muy interesante cómo aprende a moverse sin chocar a partir de ejemplos.",
        "img_prefix": "image7"
    },
    {
        "num": "08",
        "dia": "Lunes 23 Nov",
        "tipo": "Conferencia",
        "fecha": "Lunes 23 de noviembre · 05:00 - 06:00 p.m.",
        "titulo": "Análisis de datos para la toma de decisiones estratégicas",
        "ponente": "Dra. Lesly Katherin Herrera Riveros",
        "descripcion": "En esta plática aprendí que tener muchos datos no sirve de nada si están desordenados. La doctora nos explicó cómo limpiar esa información y convertirla en gráficas o resultados claros para tomar buenas decisiones en un proyecto.",
        "img_prefix": "image8"
    },

    # MIÉRCOLES 25 DE NOVIEMBRE (CENTRO CULTURAL XICOTEPEC)
    {
        "num": "09",
        "dia": "Miércoles 25 Nov",
        "tipo": "Conferencia",
        "fecha": "Miércoles 25 de noviembre · 09:00 - 09:50 a.m. · Centro Cultural Xicotepec",
        "titulo": "Análisis de la marcha humana basado en inteligencia artificial y ambientes virtuales",
        "ponente": "Dr. Juan Carlos González Islas",
        "descripcion": "En esta conferencia conocí cómo usan sensores, entornos virtuales e IA para analizar la forma en que camina una persona. Esto ayuda mucho en el área médica para detectar problemas físicos y apoyar en terapias de rehabilitación.",
        "img_prefix": "conferenciamiercoles"
    },
    {
        "num": "10",
        "dia": "Miércoles 25 Nov",
        "tipo": "Conferencia",
        "fecha": "Miércoles 25 de noviembre · 09:50 - 10:40 a.m. · Centro Cultural Xicotepec",
        "titulo": "Estado Actual de la Inteligencia Artificial",
        "ponente": "Dr. Felix Agustín Castro Espinoza",
        "descripcion": "Aquí nos dieron un repaso de cómo ha avanzado la inteligencia artificial hasta llegar a las herramientas que usamos hoy en día, explicando qué cosas ya puede hacer muy bien y en qué aspectos todavía tiene fallas.",
        "img_prefix": ""
    },
    {
        "num": "11",
        "dia": "Miércoles 25 Nov",
        "tipo": "Conferencia",
        "fecha": "Miércoles 25 de noviembre · 10:40 - 11:30 a.m. · Centro Cultural Xicotepec",
        "titulo": "Conectar, proteger y evolucionar: seguridad informática en la era de la inteligencia artificial",
        "ponente": "Ing. Sergio Cruz Molina",
        "descripcion": "El ingeniero nos explicó cómo la inteligencia artificial también se está usando tanto para atacar sistemas como para defenderlos, y por qué es tan importante mantener seguras nuestras cuentas, redes y datos personales.",
        "img_prefix": ""
    },
    {
        "num": "12",
        "dia": "Miércoles 25 Nov",
        "tipo": "Conferencia",
        "fecha": "Miércoles 25 de noviembre · 12:00 - 12:50 p.m. · Centro Cultural Xicotepec",
        "titulo": "Machine Learning: aplicaciones en la salud",
        "ponente": "Dra. Abril Valeria Uriarte Arcia",
        "descripcion": "Me gustó mucho ver cómo el aprendizaje automático se aplica en hospitales y clínicas para revisar estudios médicos y ayudar a detectar enfermedades a tiempo.",
        "img_prefix": ""
    },
    {
        "num": "13",
        "dia": "Miércoles 25 Nov",
        "tipo": "Conferencia",
        "fecha": "Miércoles 25 de noviembre · 12:50 - 01:40 p.m. · Centro Cultural Xicotepec",
        "titulo": "La transición hacia el diagnóstico Médico Aumentado por IA",
        "ponente": "Dr. Antonio Alarcón Paredes",
        "descripcion": "En esta plática entendí que la IA no busca reemplazar a los doctores, sino servirles como una herramienta de apoyo para analizar radiografías o estudios con mayor precisión.",
        "img_prefix": ""
    },
    {
        "num": "14",
        "dia": "Miércoles 25 Nov",
        "tipo": "Conferencia",
        "fecha": "Miércoles 25 de noviembre · 01:40 - 02:30 p.m. · Centro Cultural Xicotepec",
        "titulo": "Descifrando el sueño: El impacto de la Inteligencia Artificial en la Apnea Obstructiva",
        "ponente": "Dr. Elías Jesús Ventura Molina",
        "descripcion": "Nos mostraron cómo se pueden analizar datos del sueño con inteligencia artificial para detectar problemas como la apnea de una manera más sencilla y cómoda para los pacientes.",
        "img_prefix": "evidenciamiercoles"
    },

    # JUEVES 26 DE NOVIEMBRE (TALLERES Y CONFERENCIA ADOLFO LAZZARI)
    {
        "num": "T1",
        "dia": "Jueves 26 Nov",
        "tipo": "Taller",
        "fecha": "Jueves 26 de noviembre · 08:00 - 10:00 a.m. · Lab 1 (Parte I)",
        "titulo": "Ingeniería de Prompts y LLMs: Integración de Modelos de Lenguaje Avanzados en Aplicaciones con Python (Parte I)",
        "ponente": "M.C.I.C. Alan Carlos Curiel Consuelos, M.C.C. Antonello Garibaldi Rodríguez y D.C.C. Emmanuel Alejandro Ruiz Fonseca (CIC - IPN)",
        "descripcion": "En la primera parte de este taller aprendí a usar Google Colab desde cero y empezamos a trabajar con código en Python. Nos enseñaron cómo escribir buenas instrucciones (prompts) para conectar modelos de lenguaje dentro de nuestros programas.",
        "img_prefix": "talleringenieria"
    },
    {
        "num": "15",
        "dia": "Jueves 26 Nov",
        "tipo": "Conferencia",
        "fecha": "Jueves 26 de noviembre · 10:00 - 11:00 a.m. · Cancha Techada",
        "titulo": "Construyendo tu ventaja desde cero",
        "ponente": "Adolfo Lazzari (Ponente Principal)",
        "descripcion": "Fue una charla muy motivadora sobre cómo empezar proyectos propios sin esperar a tenerlo todo perfecto, aprovechando nuestras habilidades y manteniendo una mentalidad constante para salir adelante.",
        "img_prefix": "evideniaconfe"
    },
    {
        "num": "T2",
        "dia": "Jueves 26 Nov",
        "tipo": "Taller",
        "fecha": "Jueves 26 de noviembre · 11:00 a.m. - 01:00 p.m. · Lab 1 (Parte II)",
        "titulo": "Ingeniería de Prompts y LLMs: Integración de Modelos de Lenguaje Avanzados en Aplicaciones con Python (Parte II)",
        "ponente": "M.C.I.C. Alan Carlos Curiel Consuelos, M.C.C. Antonello Garibaldi Rodríguez y D.C.C. Emmanuel Alejandro Ruiz Fonseca (CIC - IPN)",
        "descripcion": "En la segunda parte seguimos practicando en Google Colab con código en Python y aprendimos a usar LLMs directamente en Python para resolver ejercicios prácticos y comprobar que las respuestas del programa funcionaran bien.",
        "img_prefix": "evideniatalleringenieri"
    },
    {
        "num": "T3",
        "dia": "Jueves 26 Nov",
        "tipo": "Taller",
        "fecha": "Jueves 26 de noviembre · 02:00 - 06:00 p.m. · Lab 1",
        "titulo": "Houston, tenemos un bug: pruebas automatizadas y observabilidad en una app real, caso de uso OrbitaKids",
        "ponente": "Ing. René Jesús Nochebuena Guerrero",
        "descripcion": "Este taller estuvo muy interesante porque fue totalmente práctico: hicimos una práctica con un juego en tiempo real llamado OrbitaKids que nos compartió el ingeniero. Ahí nos pusimos a detectar fallos (bugs) directamente en el juego y vimos en tiempo real cómo actuaba y respondía el sistema ante cada error.",
        "img_prefix": "evidenciaorvitakids"
    },

    # VIERNES 27 DE NOVIEMBRE (CANCHA TECHADA)
    {
        "num": "16",
        "dia": "Viernes 27 Nov",
        "tipo": "Conferencia",
        "fecha": "Viernes 27 de noviembre · 09:00 a.m. · Cancha Techada",
        "titulo": "6ª Demostración de Proyectos Integradores 2026",
        "ponente": "Área de Tecnologías de la Información",
        "descripcion": "Estuve viendo los proyectos integradores que presentaron los compañeros de la carrera, donde aplicaron programación, bases de datos y desarrollo web para resolver problemas reales.",
        "img_prefix": ""
    },
    {
        "num": "17",
        "dia": "Viernes 27 Nov",
        "tipo": "Conferencia",
        "fecha": "Viernes 27 de noviembre · 09:00 - 10:30 a.m. · Cancha Techada",
        "titulo": "Si todo está saliendo bien, algo estás haciendo mal",
        "ponente": "Rafa Carbajal (Ponente Principal)",
        "descripcion": "Fue una plática muy entretenida donde nos hizo reflexionar sobre que equivocarse y enfrentar problemas es parte normal de aprender ciencia y tecnología, y que de esos errores salen las mejores mejoras.",
        "img_prefix": ""
    },
    {
        "num": "18",
        "dia": "Viernes 27 Nov",
        "tipo": "Conferencia",
        "fecha": "Viernes 27 de noviembre · 10:30 - 11:00 a.m. · Cancha Techada",
        "titulo": "Conferencia Magistral: Disciplina y alto rendimiento",
        "ponente": "Atleta Duilio Jared Carrillo González",
        "descripcion": "Nos platicó su experiencia como deportista de alto rendimiento y cómo la constancia, el esfuerzo diario y la disciplina sirven tanto en el deporte como en nuestros estudios.",
        "img_prefix": ""
    },
    {
        "num": "19",
        "dia": "Viernes 27 Nov",
        "tipo": "Conferencia",
        "fecha": "Viernes 27 de noviembre · 11:00 - 11:30 a.m. · Cancha Techada",
        "titulo": "¿IA-tu sabes?",
        "ponente": "L.S.C.A. Raúl Eduardo González Argote",
        "descripcion": "En esta charla repasamos de forma sencilla cómo está presente la inteligencia artificial en las herramientas que usamos todos los días y cómo sacarle provecho en la escuela.",
        "img_prefix": ""
    },
    {
        "num": "20",
        "dia": "Viernes 27 Nov",
        "tipo": "Conferencia",
        "fecha": "Viernes 27 de noviembre · 11:30 a.m. - 12:00 p.m. · Cancha Techada",
        "titulo": "Copilotos en el Aula: Código, Algoritmos y el Futuro de la Educación con IA",
        "ponente": "Ing. Fernando Alberto Aguilar Cano",
        "descripcion": "Aprendí cómo podemos usar las herramientas de IA como un apoyo para entender mejor la lógica de programación y los algoritmos, sin dejar que hagan toda la tarea por nosotros.",
        "img_prefix": ""
    },
    {
        "num": "21",
        "dia": "Viernes 27 Nov",
        "tipo": "Conferencia",
        "fecha": "Viernes 27 de noviembre · 12:45 - 01:30 p.m. · Cancha Techada",
        "titulo": "¿De qué escuela vienes?",
        "ponente": "I.T.I.C. Rodolfo J. Cuevas Cabrera",
        "descripcion": "Fue una plática muy cercana sobre lo que significa estudiar en una universidad tecnológica y cómo nuestra preparación práctica nos ayuda a competir en el mundo laboral.",
        "img_prefix": ""
    },
    {
        "num": "22",
        "dia": "Viernes 27 Nov",
        "tipo": "Conferencia",
        "fecha": "Viernes 27 de noviembre · 01:30 - 02:15 p.m. · Cancha Techada",
        "titulo": "Del Código al Dato: Construyendo la Tecnología del Futuro",
        "ponente": "Ing. Uriel Arturo Leal Romero",
        "descripcion": "Aquí nos explicaron cómo se conecta el saber programar con el buen manejo de los datos para crear aplicaciones útiles y bien hechas.",
        "img_prefix": ""
    },
    {
        "num": "23",
        "dia": "Viernes 27 Nov",
        "tipo": "Conferencia",
        "fecha": "Viernes 27 de noviembre · 02:15 - 03:00 p.m. · Cancha Techada",
        "titulo": "Más Allá del Producto: Personas, Procesos e Innovación",
        "ponente": "I.T.I.C. Edith Calva Pacheco",
        "descripcion": "Me quedó claro que para que un proyecto tecnológico funcione bien no solo importa el código, sino también saber trabajar en equipo, organizar bien los pasos y pensar en quien lo va a usar.",
        "img_prefix": ""
    },
    {
        "num": "24",
        "dia": "Viernes 27 Nov",
        "tipo": "Conferencia",
        "fecha": "Viernes 27 de noviembre · 03:00 - 03:45 p.m. · Cancha Techada",
        "titulo": "Ecosistemas Digitales y Clausura del Congreso",
        "ponente": "M.B.A. Perla Salcedo Sánchez",
        "descripcion": "Con esta plática cerramos el Congreso NEXT 2026, viendo cómo todas las plataformas, servicios y herramientas digitales se conectan entre sí hoy en día.",
        "img_prefix": ""
    }
]

ALBUM_EVIDENCIAS = [
    ("evidencia1", "Evidencia 01 · Congreso NEXT 2026"),
    ("evidencia2", "Evidencia 02 · Congreso NEXT 2026"),
    ("evidencia3", "Evidencia 03 · Congreso NEXT 2026"),
    ("evidencia4", "Evidencia 04 · Congreso NEXT 2026"),
    ("evidencia5", "Evidencia 05 · Congreso NEXT 2026"),
    ("evidencia6", "Evidencia 06 · Congreso NEXT 2026"),
    ("evidencia7", "Evidencia 07 · Congreso NEXT 2026"),
    ("conferenciamiercoles", "Conferencia Miércoles 25 Nov · Centro Cultural Xicotepec"),
    ("evidenciamiercoles", "Evidencia Miércoles 25 Nov · Conferencias Presenciales"),
    ("evideniaconfe", "Conferencia Magistral · Adolfo Lazzari"),
    ("talleringenieria", "Taller IPN · Google Colab, Python y LLMs"),
    ("evideniatalleringenieri", "Evidencia Taller · Ingeniería de Prompts en Python"),
    ("evidenciaorvitakids", "Taller OrbitaKids · Pruebas y Búsqueda de Bugs en Tiempo Real"),
    ("evidenciaorbitakids", "Evidencia OrbitaKids · Detección de Fallos en Tiempo Real")
]

def buscar_archivo(carpeta, prefijo):
    if not prefijo or not os.path.exists(carpeta):
        return ""
    for archivo in sorted(os.listdir(carpeta)):
        if archivo.lower().startswith(prefijo.lower()):
            return f"/static/img/{archivo}"
    return ""

@app.route("/")
def index():
    carpeta_img = os.path.join(app.static_folder, "img")

    for ev in EVENTOS:
        ev["imagen"] = buscar_archivo(carpeta_img, ev["img_prefix"])

    album = []
    for prefijo, titulo in ALBUM_EVIDENCIAS:
        ruta = buscar_archivo(carpeta_img, prefijo)
        if ruta:
            album.append({"imagen": ruta, "titulo": titulo})

    portada = buscar_archivo(carpeta_img, "conferenciamiercoles") or buscar_archivo(carpeta_img, "evidencia1")
    return render_template("index.html", eventos=EVENTOS, album=album, portada=portada)

if __name__ == "__main__":
    app.run(debug=True, port=5000)