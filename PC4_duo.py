# python -m venv .venv
# pip install Streamlit
# pip install streamlit_option_menu
# pip install streamlit.components.v1
# python -m streamlit hello
# python -m streamlit run PC4_duo.py

import streamlit as st
from html import escape
from streamlit_option_menu import option_menu
import streamlit.components.v1 as components
st.markdown("""
<style>
.stApp {
    background-color: #F3E5F5;
}
</style>
""", unsafe_allow_html=True)
### Opción 1: Menú vertical
#with st.sidebar:
   # opciones = option_menu("Selecciona una sección: ",['Presentación', 'Experiencia', 'Gráficos'] , 
        #icons=['0-circle','1-circle', '2-circle'], menu_icon="filetype-py", default_index=0)

### Opción 2: Menú horizontal
opciones_2 = option_menu(
    menu_title="Selecciona una sección: ", 
    options=['Presentación', 'Experiencia', 'Gráficos'], 
    icons=['1-circle-fill','2-circle-fill', '3-circle-fill'], 
    menu_icon="cast", default_index=0, orientation="horizontal")

if opciones_2 == 'Presentación':
    st.markdown("<h1 style='text-align: center; font-size: 50 px; color: #4B236E'>Alexandra y Yamilé</h1>", unsafe_allow_html=True)

    # Alumno a
    col1, col2 = st.columns(2)
    
    col1.image("Alexandra.png", caption='Alexandra', width=300)

    texto = """Hola a todos, me llamo Alexandra. Soy de Lima y estudio en la PUCP. Estoy en la carrera de Comunicación Audiovisual. Lo que me gusta de mi carrera es que puedo contar todo tipo de historias y transmitir una infinidad de mensajes en bien de quienes más lo necesiten. En el futuro me gustaría dirigir una película que pueda llegar a festivales de cine. En mis tiempos libres me gusta escuchar música y escribir poemas."""

    col2.markdown(f"<div style='text-align: justify; font-size: 15px;'>{texto}</div>", unsafe_allow_html=True)

    # Alumno b
    col1, col2 = st.columns(2)
    
    texto_2 = """Hola, mi nombre es Yamilé , tengo 21 años y estudio Publicidad en la Pontificia Universidad Católica del Perú, en la Facultad de Ciencias y Artes de la Comunicación. Me gusta mucho mi carrera porque me permite ser creativa, aprender cosas nuevas y desarrollar ideas. En mi tiempo libre disfruto bailar, nadar y cantar. También me gustan mucho los animales, especialmente los perros. Tengo una mascota llamada Wanda, que es mi perrita y tiene cinco años. Me gusta pasar tiempo con mi familia y mis amigos, porque disfruto compartir momentos con las personas que quiero. En el futuro, me gustaría trabajar como productora o formar parte de una empresa, donde pueda seguir aprendiendo, creciendo profesionalmente y desarrollando mi creatividad."""
    col1.markdown(f"<div style='text-align: justify; font-size: 15px;'>{texto_2}</div>", unsafe_allow_html=True)
    
    col2.image("Yamile.png", caption='Yamilé', width=300)
    
elif opciones_2 == 'Experiencia':

    st.markdown("<h1 style='text-align: center; font-size: 50 px; color: black'>Nuestra experiencia en el curso 💻</h1>", unsafe_allow_html=True)

    # Alumno a
    texto_3 = """
    Alexandra: Al principio programar me pareció difícil, porque nunca antes había usado Python y todo era nuevo para mí. Con el tiempo, la programación me enseñó a resolver problemas y a pensar en distintas opciones para entender mejor al usuario. Lo que más me gusta de programar es la creatividad que puedes poner en acción, porque con ella puedes hacer de todo. En el futuro me gustaría usar la programación para ayudar a las personas a mejorar su salud mental."""
    st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{escape(texto_3.strip())}</div>", unsafe_allow_html=True)
    
    # Formato Google Drive
    st.subheader("🎥 Video de la PC 2")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:  
        st.link_button("🎥 Video aquí",
                       "https://drive.google.com/file/d/1_-FCoyuNGGnKKP-mmclEAl5hhatW9W9l/view?usp=share_link",
                       use_container_width=True
            )

    # Alumno b
    texto_4 = """
    Yamilé: Al principio, me sentí bastante tranquila porque pensé que aprender programación sería cuestión de práctica y de ir aprendiendo poco a poco. Sin embargo, conforme avanzaban las clases, algunas cosas se fueron volviendo un poco más complicadas, pero entendí que era cuestión de seguir practicando y tener paciencia. Creo que me ha permitido descubrir cómo funcionan los programas y las aplicaciones que usamos todos los días, algo que antes veía simplemente desde afuera. Lo que más me gusta de programar es que puedo crear y modificar cosas a mi manera. Me parece interesante poder hacer que un programa funcione como yo quiero, cambiar cosas, probar diferentes ideas y obtener un resultado que tenga mi propio estilo. Es como tener la posibilidad de jugar con la creatividad, pero a través de la programación. En el futuro, me gustaría poder crear una página web, quizás alguna que pueda ser útil para mí o para mis amigas. Actualmente, no veo la programación como algo a lo que me gustaría dedicarme profesionalmente, porque me inclino más por el lado creativo, pero sí me gustaría seguir aprendiendo y utilizarla como un hobby. Siento que ha sido una buena experiencia y que me ha dado una base que podría aprovechar más adelante."""
    st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_4}</div>", unsafe_allow_html=True)
        
    # Formato YouTube
    st.subheader("🎥 Video PC 1")
    st.video("https://www.youtube.com/watch?v=Z6ziMdjFaCY")
        
    # Formato Google Drive
    st.subheader("🎥 Video PC 2")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:  
        st.link_button("🎥 Video aquí",
                       "https://www.youtube.com/watch?v=zwoMmmpgKfE",
                       use_container_width=True
             )
            
else:

    st.markdown("<h1 style='text-align: center;font-size: 50 px; color: black'>Gráficos de la PC 3</h1>", unsafe_allow_html=True)
    
    # Aquí todos los integrantes deben poner sus 3 gráficos y su mapa en la lista 
    # y aumentar la estructura condicional como sea necesaria
    graficos = ['Gráfico 1', 'Gráfico 2', 'Mapa A', 'Gráficos 3 y 4', 'Gráfico 5', 'Mapa B']
    grafico_seleccionado = st.selectbox('Selecciona un gráfico', graficos)
    
    if grafico_seleccionado == 'Gráfico 1':
        st.subheader("📊 Gráfico 1: Goles de Oviedo como local y visitante")
        texto_5 = """
        Interpretación del Gráfico 1
        Como local, el Oviedo anotó muy poco, pues no marcó en 10 de sus 19 partidos y solo hizo 1 gol en los otros 9, sin superar nunca un gol por partido (9 goles en total). Como visitante, en cambio, recibió goles con mucha frecuencia, debido a que lo más común fue recibir 3 goles (7 partidos), seguido de 1 gol (5 partidos) y 2 goles (4 partidos). Solo en un partido de visita no recibió goles, y en dos recibió 4. En total recibió 42 goles de visitante, con un promedio de unos 2.2 por partido, mientras que de local anotó un promedio de unos 0.5. La comparación muestra dos tendencias: un ataque poco productivo en casa y una defensa muy frágil fuera de casa. La distribución de goles anotados se concentra en valores bajos, mientras que la de goles recibidos está más dispersa y desplazada hacia valores altos.
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{escape(texto_5.strip())}</div>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 7, 1])
        with col2:
                st.image("Gráfico 1.png", width=800)

    elif grafico_seleccionado == 'Gráfico 2':
        st.subheader("📊 Gráfico 2: Goles de Oviedo recibidos como visitante")
        texto_6 = """
        Interpretación del Gráfico 2 
        De los 19 partidos que el Oviedo jugó como local, perdió 8 (42.1%), empató 7 (36.8%) y ganó solo 4 (21.1%). Es decir, casi 8 de cada 10 partidos en casa terminaron sin victoria. Los empates fueron la segunda categoría más frecuente, lo que muestra que el equipo logró sacar al menos un punto en varios partidos. Aun así, jugar de local no le dio una ventaja clara, porque las derrotas fueron el resultado más común.

        """
        st.markdown(f"<div style='text-align: justify; font-size: 20px;'>{escape(texto_6.strip())}</div>", unsafe_allow_html=True)
    
        col1, col2, col3 = st.columns([1, 7, 1])
        with col2:
            st.image("Gráfico 2.png", width=800)
    elif grafico_seleccionado == 'Mapa A':
        st.subheader("🗺️ Mapa 1: Distribución geográfica")
        texto_7 = """
        Interpretación del mapa: 
        Organicé la ventana emergente en un solo bloque <div> centrado para que toda la información del piloto aparezca agrupada y ordenada, con un ancho fijo que evita que se vea desproporcionada. Usé <h2> para el nombre porque es lo más importante y debe destacar como subtítulo sin ser tan grande como un título principal. Debajo puse la fotografía con <img> en un tamaño pequeño (150 px), para identificar visualmente al piloto sin que la ventana ocupe demasiado espacio en el mapa. Para los datos usé párrafos <p>, de modo que cada dato quede en su propia línea, con la etiqueta en negrita <b> para que se distinga de su valor, y el puntaje en cursiva <i> para resaltar la cifra. El orden va de lo general a lo específico: primero quién es el piloto, luego su imagen y al final sus datos de la temporada 2016 (escudería y puntaje), lo que facilitará una lectura rápida.
        """
        st.markdown(f"<div style='text-align: justify; font-size: 20px;'>{escape(texto_7.strip())}</div>", unsafe_allow_html=True)
            
        with open("Mapa A.html", "r", encoding="utf-8") as mapa:
                html_content = mapa.read()
    
        components.html(html_content,height=600)
    elif grafico_seleccionado == 'Gráficos 3 y 4':
        st.subheader("📊 Juegos de Osasuna como local y visitante")
        texto_7 = """
        Al observar ambos gráficos, puedo identificar que el Osasuna tiene un comportamiento diferente cuando juega como local y cuando juega como visitante. En el primer gráfico, noto que cuando juega en casa suele anotar principalmente entre 1 y 2 goles por partido, siendo estos los resultados más frecuentes, mientras que marcar 3 goles ocurre con menor frecuencia. Por otro lado, en el segundo gráfico observo que, cuando juega como visitante, lo más común es que no reciba ningún gol, ya que esta situación se repite en 12 partidos. También puedo notar que recibir 2 goles ocurre en algunos encuentros, pero recibir 3 goles es mucho menos frecuente. Al comparar ambos gráficos, me llama la atención que el equipo suele tener una mayor frecuencia de goles anotados cuando juega en casa, mientras que fuera de ella destaca la cantidad de partidos en los que logra no recibir goles.
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{escape(texto_7)}</div>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.image("Gráfico 3.png", use_container_width=True)
        with col2:
            st.image("Gráfico 4.png", use_container_width=True)

    elif grafico_seleccionado == 'Gráfico 5':
        st.subheader("Partidos de Osasuna como visitante")
        texto_8 = """
        Al observar el gráfico, puedo notar que Osasuna tuvo más dificultades cuando jugó como visitante, ya que perdió 13 de sus 19 partidos. Por otro lado, consiguió ganar solo 2 encuentros y empató 4. Algo que me llama la atención es la gran diferencia entre las derrotas y las victorias, porque perdió muchos más partidos de los que logró ganar. Al compararlo con su desempeño como local, puedo ver si jugar en su propio estadio representa una ventaja para el equipo.
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{escape(texto_8)}</div>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 7, 1])
        with col2:
            st.image("Gráfico 5.png", width=800)

    elif grafico_seleccionado == 'Mapa B':
        st.subheader("🗺️ Mapa B: distribución geográfica")
        texto_9 = """
        Interpretación del mapa:
        Para el popup puse primero el nombre del piloto, luego la foto y al final sus datos, porque me pareció el orden más natural para conocer a alguien. Todo lo metí dentro de un div con ancho fijo para que la ventana no se vea desordenada, y el nombre va en h2 para que resalte sin ser tan grande como un h1. Los datos (escudería, ciudad de nacimiento y puntaje) los puse en una lista con ul y li, porque son del mismo nivel y así se leen rápido y se comparan fácil entre los dos pilotos. Usé b en cada etiqueta para que se ubique el dato y un span rojo solo en el puntaje total, ya que es el resultado que calculé en la tarea y quería que se notara. También cambié el color y el icono de cada marcador para distinguir a los dos pilotos, y dejé los créditos del mapa base porque la licencia lo pide.
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{escape(texto_9)}</div>", unsafe_allow_html=True)

        with open("Mapa B.html", "r", encoding="utf-8") as mapa:
            html_content = mapa.read()
        components.html(html_content, height=600)