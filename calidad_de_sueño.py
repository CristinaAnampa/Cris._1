import streamlit as st

# Título principal
st.title("😴 La falta de sueño en el Perú")

# Introducción
st.header("Datos generales")
st.write("""
En los últimos años, la calidad del sueño ha empeorado notablemente en el Perú. 
Según un estudio de Sleep Cycle citado por *Infobae (2025)*, el país se encuentra 
entre los casos más críticos del mundo en cuanto a descanso insuficiente. 
Factores como el estrés laboral, el uso excesivo del celular y la falta de rutinas saludables 
han incrementado los problemas de insomnio y fatiga.
""")

# Datos destacados
st.subheader("Cifras relevantes")
st.write("""
- **El Perú ocupa uno de los primeros lugares en el mundo con menor calidad de sueño**, según datos de Sleep Cycle (2025).  
- **El 40% de los peruanos** duerme menos de 6 horas diarias en promedio.  
- *EsSalud (2024)* advierte que **dormir menos de 6 horas** por noche **aumenta el riesgo de desarrollar Alzheimer** y otras enfermedades neurológicas.  
- El *Instituto Nacional de Ciencias Neurológicas (INCN)* destaca que **dormir bien fortalece la memoria, el sistema inmune y el estado de ánimo**.
""")

# Soluciones
st.header("Soluciones propuestas")
st.write("""
Para enfrentar este problema de salud pública, se podrían implementar las siguientes acciones:
""")
st.markdown("""
1. 🕒 **Promover horarios regulares de descanso:** campañas educativas sobre la importancia de dormir entre 7 y 8 horas diarias.  
2. 📱 **Reducir el uso de pantallas antes de dormir:** fomentar programas escolares y laborales que promuevan desconexión digital.  
3. 🧘 **Implementar talleres de manejo del estrés y mindfulness:** en escuelas y centros laborales para mejorar la calidad del sueño.  
4. 🏥 **Campañas de salud preventiva:** dirigidas por *EsSalud* y el *Ministerio de Salud*, para detectar y tratar trastornos del sueño de manera temprana.  
""")

# Fuentes
st.header("Fuentes")
st.markdown("""
- [Infobae (2025) - La calidad del sueño empeoró en Perú](https://www.infobae.com/peru/2025/05/13/la-calidad-del-sueno-empeoro-en-peru-las-preocupantes-razones-que-ponen-al-pais-entre-los-casos-mas-criticos-del-mundo/)  
- [EsSalud (2024) - Falta de sueño y riesgo de Alzheimer](https://www.gob.pe/institucion/essalud/noticias/1129172-essalud-alerta-que-la-falta-de-sueno-expone-a-mayor-riesgo-de-alzheimer)  
- [INCN (2024) - Dormir bien es salud](https://www.incn.gob.pe/2024/03/13/mas-alla-del-descanso-dormir-bien-es-salud-cualquier-alteracion-tiene-efectos-nocivos/)
""")
