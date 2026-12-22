import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


def conectar_db(): # Funcion para crear la base de datos
    conexion = sqlite3.connect("juegos.db")
    conexion.row_factory = sqlite3.Row
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion

# Funcion para crear tablas
def crear_tabla():

    conexion = conectar_db()
    cursor = conexion.cursor()

    # TABLA VIDEOJUEGOS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS videojuegos (
            id_videojuego INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            genero TEXT NOT NULL,
            valoracion REAL NOT NULL,
            imagen TEXT NOT NULL,
            descripcion TEXT NOT NULL)
    """)

    # TABLA EDICIONES VIDEOJUEGO (estandar y dexule)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ediciones(
            id_edicion INTEGER PRIMARY KEY AUTOINCREMENT,
            id_videojuego INTEGER NOT NULL,
            nombre_edicion TEXT NOT NULL,
            precio_edicion REAL NOT NULL,
            FOREIGN KEY (id_videojuego) REFERENCES videojuegos(id_videojuego),
            UNIQUE (id_videojuego, nombre_edicion)
        )
    """)

    # TABLA USUARIOS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellidos TEXT NOT NULL,
            correo_electronico TEXT NOT NULL UNIQUE,
            contraseña TEXT NOT NULL,
            fecha_registro TEXT NOT NULL
        )
    """)

    # TABLA PEDIDOS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pedidos (
            id_pedido INTEGER PRIMARY KEY AUTOINCREMENT,
            id_usuario INTEGER NOT NULL,
            fecha_pedido TEXT NOT NULL,
            total REAL NOT NULL,
            FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario)
        )
    """)

    # TABLA DETALLE_PEDIDOS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detalle_pedidos (
            id_detalle INTEGER PRIMARY KEY AUTOINCREMENT,
            id_edicion INTEGER NOT NULL,
            id_pedido INTEGER NOT NULL,
            precio_unidad REAL NOT NULL,
            FOREIGN KEY (id_edicion) REFERENCES ediciones(id_edicion),
            FOREIGN KEY (id_pedido) REFERENCES pedidos(id_pedido)
        )
    """)

    conexion.commit()
    conexion.close()


# Lista de videojuegos
def lista_videojuegos():
    juegos = [
        ("Grand Theft Auto V", "Acción", 9, 19.99, 29.99, "gta5.jpg", "Juego de acción y mundo abierto ambientado en Los Santos, donde puedes explorar libremente la ciudad, completar misiones, conducir vehículos y participar en una gran variedad de actividades."),
        ("Call Of Duty Black Ops", "Shooter", 8, 25.99, 39.90, "blackops.jpg", "Shooter ambientado en diferentes conflictos de la Guerra Fría, con una campaña centrada en operaciones militares y un modo multijugador con diferentes armas y mapas."),
        ("Call of Duty Black ops 2", "Shooter", 9, 29.99, 39.90, "blackops2.jpg", "Shooter que combina una campaña ambientada en dos épocas diferentes con decisiones que afectan a la historia, además de un completo modo multijugador y el popular modo Zombies."),
        ("Red Dead Redemption 2", "Acción", 9.8, 39.99, 49.80, "reddead2.jpg", "Aventura de mundo abierto ambientada en el Salvaje Oeste, donde acompañas a Arthur Morgan y a la banda de Van der Linde en una historia sobre lealtad, supervivencia y forajidos."),
        ("Cyberpunk 2077", "RPG", 9.2, 34.99, 59.99, "cyberpunk.jpg", "RPG de mundo abierto ambientado en Night City, una enorme ciudad futurista llena de tecnología, corporaciones y conflictos, donde controlas a V y puedes desarrollar diferentes estilos de juego."),
        ("The Witcher 3", "RPG", 9.7, 29.99, 49.99, "thewitcher.jpg", "RPG de mundo abierto protagonizado por Geralt de Rivia, un cazador de monstruos que recorre un enorme mundo lleno de misiones, personajes, decisiones y criaturas."),
        ("Elden Ring", "RPG", 9.6, 49.99, 69.90, "eldenring.jpg", "RPG de acción y mundo abierto ambientado en las Tierras Intermedias, donde tendrás que explorar, enfrentarte a enemigos y jefes y desarrollar tu personaje para descubrir sus secretos."),
        ("God of War Ragnarok", "Acción", 9.5, 49.99, 69.90, "ragnarok.jpg", "Aventura de acción protagonizada por Kratos y Atreus durante el Ragnarök, con combates intensos, exploración y una historia centrada en la mitología nórdica y su relación entre padre e hijo."),
        ("Marvel's Spider-Man Remastered", "Acción", 8.5, 39.99, 59.99, "spider-man.jpg", "Aventura de acción protagonizada por Spider-Man, donde puedes recorrer Nueva York balanceándote entre edificios, combatir criminales y seguir una historia basada en el universo de Marvel."),
        ("Assassin's Creed Valhalla", "Acción", 8.5, 29.99, 49.95, "valhalla.jpg", "Aventura de acción y mundo abierto ambientada durante la época vikinga, donde controlas a Eivor, exploras Inglaterra, participas en batallas y construyes tu propio asentamiento."),
        ("Far Cry 6", "Acción", 8.1, 27.99, 39.50, "farcry6.jpg", "Shooter de mundo abierto ambientado en la isla ficticia de Yara, donde Dani Rojas se une a una guerrilla para luchar contra el régimen del dictador Antón Castillo."),
        ("Hogwarts Legacy", "Aventuras", 8.2, 29.99, 55.90, "hogwarts.jpg", "RPG de acción ambientado en el mundo mágico de Harry Potter, donde puedes asistir a Hogwarts, aprender hechizos, explorar el mundo y descubrir una historia situada muchos años antes de los libros."),
        ("Uncharted 4", "Aventuras", 8.9, 19.99, 35.49, "uncharted4.jpg", "Aventura de acción protagonizada por Nathan Drake, que se embarca en una última búsqueda de un tesoro pirata mientras explora lugares exóticos y supera combates, puzles y persecuciones."),
        ("Tomb Raider", "Aventuras", 7.5, 19.99, 39.45, "tombraider.jpg", "Aventura de acción que cuenta los orígenes de Lara Croft, combinando exploración, resolución de puzles, combates y supervivencia en una isla peligrosa."),
        ("The Last of Us Part I", "Aventuras", 9.5, 39.99, 59.90, "tlof1.jpg", "Aventura de acción ambientada en un mundo devastado por una infección, donde Joel debe acompañar a Ellie a través de unos Estados Unidos peligrosos mientras ambos desarrollan una estrecha relación."),
        ("The Last of Us Part II", "Aventuras", 9.2, 49.99, 70.90, "tlof2.jpg", "Aventura de acción que continúa la historia de Ellie en un mundo postapocalíptico, combinando exploración, sigilo y combates con una historia centrada en las consecuencias de las decisiones de sus personajes."),
        ("Gran Turismo 7", "Carreras", 7.5, 25.99, 50.00, "granturismo7.jpg", "Simulador de conducción con una gran variedad de coches y circuitos, centrado en ofrecer una experiencia de conducción realista y diferentes modos de competición."),
        ("EA Sports FC 25", "Deportes", 8.5, 49.99, 70.95, "fifa25.jpg", "Videojuego de fútbol con numerosos equipos y competiciones reales, diferentes modos de juego y opciones para jugar partidos individuales, crear equipos y competir online."),
        ("NBA 2K25", "Deportes", 7.5, 49.99, 69.95, "nba2k25.jpg", "Simulador de baloncesto basado en la NBA que incluye partidos, diferentes modos de juego, creación y desarrollo de jugadores y competiciones online."),
        ("Forza Horizon 5", "Carreras", 9.2, 33.99, 59.99, "forzahorizon5.jpg", "Juego de conducción y mundo abierto ambientado en México, con cientos de vehículos, carreras y eventos mientras recorres diferentes paisajes y carreteras."),
        ("F1 2025", "Carreras", 8.2, 31.99, 59.99, "f12025.jpg", "Simulador oficial de Fórmula 1 que permite competir con los monoplazas y pilotos de la temporada, participar en carreras y gestionar diferentes aspectos de la competición."),
        ("Resident Evil 4", "Terror", 9.5, 49.99, 69.99, "residentevil4.jpg", "Survival horror protagonizado por Leon S. Kennedy, enviado a una zona rural de Europa para rescatar a la hija del presidente mientras se enfrenta a numerosos enemigos y peligros."),
        ("Resident Evil Village", "Terror", 9.9, 19.99, 34.50, "village.jpg", "Survival horror protagonizado por Ethan Winters, que llega a una misteriosa aldea en busca de su hija y se enfrenta a diferentes criaturas y personajes relacionados con una historia sobrenatural."),
        ("Silent Hill 2", "Terror", 9.5, 49.99, 80.90, "silenthill2.jpg", "Survival horror centrado en James Sunderland, quien llega a Silent Hill después de recibir una carta de su esposa fallecida y se enfrenta a una ciudad llena de misterios y criaturas."),
        ("Outlast", "Terror", 7.9, 19.99, 39.45, "outlast.jpg", "Juego de terror y supervivencia en primera persona donde un periodista investiga un antiguo hospital psiquiátrico y debe sobrevivir utilizando el sigilo y una cámara para orientarse."),
        ("Minecraft", "Aventuras", 9.5, 29.99, 49.50, "minecraft.jpg", "Juego de construcción y supervivencia basado en un mundo formado por bloques, donde puedes recolectar recursos, construir estructuras, explorar y enfrentarte a diferentes criaturas."),
        ("Fortnite", "Shooter", 9.5, 9.99, 29.49, "fortnite.jpg", "Battle royale en el que los jugadores compiten por ser el último superviviente, combinando combate, construcción y exploración en un mapa que cambia con diferentes temporadas y eventos."),
        ("The Elder Scrolls V: Skyrim", "RPG", 9.0, 19.99, 39.45, "elderscrolls.jpg", "RPG de mundo abierto ambientado en Skyrim, donde controlas a un personaje capaz de desarrollar diferentes habilidades mientras explora mazmorras, completa misiones y descubre los secretos de los dragones."),
        ("Fallout 4", "RPG", 8.5, 25.99, 45.99, "fallout4.jpg", "RPG de mundo abierto ambientado en un futuro postapocalíptico, donde exploras los restos de Boston, completas misiones, construyes asentamientos y tomas decisiones que afectan a la aventura."),
        ("Baldur's Gate 3", "RPG", 9.5, 49.99, 79.99, "baldursgate3.jpg", "RPG basado en el universo de Dungeons & Dragons, con combates por turnos, exploración, personajes con diferentes historias y decisiones que pueden cambiar el desarrollo de la aventura."),
        ("Pokémon Legends: Arceus", "RPG", 9.0, 19.99, 39.45, "pokemonlegends.jpg", "RPG de Pokémon ambientado en la antigua región de Hisui, donde exploras diferentes zonas, capturas Pokémon y completas una Pokédex mientras descubres los orígenes de la región."),
        ("StarCraft II", "Estrategia", 8.3, 15.99, 29.99, "starcraft2.jpg", "Juego de estrategia en tiempo real centrado en los enfrentamientos entre Terran, Zerg y Protoss, con campañas para un jugador y partidas competitivas basadas en la gestión de recursos y unidades."),
        ("Age of Empires IV", "Estrategia", 9.5, 9.99, 19.99, "ageofempires4.jpg", "Juego de estrategia en tiempo real donde desarrollas una civilización, recolectas recursos, construyes ciudades, investigas tecnologías y diriges ejércitos durante diferentes periodos históricos."),
        ("Civilization VI", "Estrategia", 8.0, 9.99, 19.99, "civilization6.jpg", "Juego de estrategia por turnos en el que diriges una civilización desde sus primeros asentamientos hasta convertirse en una gran potencia mediante la investigación, diplomacia, expansión y guerra."),
        ("XCOM 2", "Estrategia", 8.5, 14.99, 39.49, "xcom2.jpg", "Juego de estrategia por turnos en el que diriges una organización militar que lucha contra una ocupación alienígena, gestionando soldados, recursos, tecnología y operaciones tácticas."),
        ("Call of Duty: Modern Warfare II", "Shooter", 9.0, 39.99, 59.99, "codmw2.jpg", "Shooter militar con una campaña protagonizada por diferentes miembros de unidades especiales y un amplio modo multijugador con diferentes armas, mapas y modos de juego."),
        ("Call of Duty: Black ops III", "Shooter", 9.3, 29.99, 49.99, "codblackops3.jpg", "Shooter futurista con una campaña cooperativa, un completo modo multijugador basado en especialistas y el tradicional modo Zombies de la saga."),
        ("Battlefield 2042", "Shooter", 9.5, 49.99, 69.99, "btf2042.jpg", "Shooter multijugador ambientado en un futuro cercano marcado por conflictos militares a gran escala, con grandes mapas, vehículos, diferentes especialistas y combates con numerosos jugadores."),
        ("Counter-Strike 2", "Shooter", 9.3, 19.99, 39.49, "counterstrike2.jpg", "Shooter competitivo por equipos en el que terroristas y fuerzas antiterroristas se enfrentan en rondas basadas en objetivos, estrategia, precisión y coordinación entre jugadores."),
        ("DOOM Eternal", "Shooter", 7.5, 29.99, 49.50, "doometernal.jpg", "Shooter de acción frenética protagonizado por el Doom Slayer, que debe enfrentarse a hordas de demonios utilizando un amplio arsenal de armas y habilidades."),
        ("The Crew Motorfest", "Carreras", 8.5, 29.99, 45.99, "thecrewmotorfest.jpg", "Juego de conducción y mundo abierto ambientado en Hawái, con numerosos vehículos, carreras, eventos y diferentes actividades relacionadas con la cultura del motor."),
        ("Rocket League", "Deportes", 9.5, 19.99, 29.95, "rocketleague.jpg", "Juego multijugador que combina fútbol y conducción, donde equipos de coches propulsados por cohetes intentan marcar goles utilizando vehículos capaces de saltar y volar."),
        ("WWE 2K25", "Deportes", 6.5, 25.99, 49.99, "wwe2k25.jpg", "Videojuego de lucha libre basado en WWE que incluye luchadores, combates y diferentes modos de juego, además de opciones para crear personajes y disputar combates personalizados.")
]
        
    return juegos


# Funcion para introducir los videojuegos en la bbdd
def introducir_videojuegos():

    conexion = conectar_db()
    cursor = conexion.cursor()


    # Si no hay juegos...
    juegos = lista_videojuegos() # Creamos variable y llamamos a la lista de videojuegos

    for juego in juegos:

        nombre, genero, valoracion, precio_estandar, precio_deluxe, imagen, descripcion = juego # Separamos datos de cada juego

        videojuego_existente = cursor.execute("""
            SELECT id_videojuego FROM videojuegos WHERE nombre = ?
        """, (nombre,)).fetchone()

        # Si existe, pasamos al sigueinte videojuego
        if videojuego_existente:
            continue
        
        cursor.execute("""
            INSERT INTO videojuegos (nombre, genero, valoracion, imagen, descripcion) VALUES (?, ?, ?, ?, ?)
        """, (nombre, genero, valoracion, imagen, descripcion)) # Introducimos los juegos en la base de datos    )
    
        id_videojuego = cursor.lastrowid #Recuperamos el id del videojuego
        
        cursor.execute("""
            INSERT INTO ediciones (id_videojuego, nombre_edicion, precio_edicion) VALUES (?, ?, ?) 
        """, (id_videojuego, "Estándar", precio_estandar)) # Introducimos la edicion estandar en la tabla ediciones

        cursor.execute("""
            INSERT INTO ediciones (id_videojuego, nombre_edicion, precio_edicion) VALUES (?, ?, ?)
        """, (id_videojuego, "Deluxe", precio_deluxe)) # Introducimos la edicion deluxe en la tabla ediciones
    
    conexion.commit()
    conexion.close()

# Funcion para obtener todos los videojuegos
def obtener_juegos():

    conexion = conectar_db()
    cursor = conexion.cursor()
# Obtenemos los videojuegos con el precio de su edición Estándar
    cursor.execute("""
        SELECT videojuegos.id_videojuego,
               videojuegos.nombre,
               videojuegos.genero,
               videojuegos.valoracion,
               ediciones.precio_edicion AS precio,
               videojuegos.imagen,
               videojuegos.descripcion
        FROM videojuegos
        JOIN ediciones ON videojuegos.id_videojuego = ediciones.id_videojuego
        WHERE ediciones.nombre_edicion = 'Estándar'
    """)

    juegos = cursor.fetchall()

    conexion.close()
    return juegos


# FUNCION PARA OBTENER UN UNICO VIDEOJUEGO
def obtener_juego(id_videojuego):

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT videojuegos.id_videojuego,
               videojuegos.nombre,
               videojuegos.genero,
               videojuegos.valoracion,
               ediciones.precio_edicion AS precio,
               videojuegos.imagen,
               videojuegos.descripcion
        FROM videojuegos
        JOIN ediciones ON videojuegos.id_videojuego = ediciones.id_videojuego
        WHERE ediciones.nombre_edicion = 'Estándar' AND videojuegos.id_videojuego = ?
    """, (id_videojuego,))

    juego = cursor.fetchone() # Recuperamos solo una fila del resultado

    conexion.close()

    return juego # Devuelve los datos del videojuego

# FUNCION PARA OBTENER VIDEOJUEGOS DESTACADOS
def obtener_juegos_destacados():

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT videojuegos.id_videojuego,
               videojuegos.nombre,
               videojuegos.genero,
               videojuegos.valoracion,
               ediciones.precio_edicion AS precio,
               videojuegos.imagen,
               videojuegos.descripcion
        FROM videojuegos
        JOIN ediciones ON videojuegos.id_videojuego = ediciones.id_videojuego
        WHERE ediciones.nombre_edicion = 'Estándar'
        ORDER BY videojuegos.valoracion DESC LIMIT 10
    """)

    juegos = cursor.fetchall()

    conexion.close()

    return juegos

# FUNCION PARA OBTENER LAS EDICIONES DE UN VIDEOJUEGO
def obtener_ediciones(id_videojuego):

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM ediciones WHERE id_videojuego = ?", (id_videojuego,))
    ediciones = cursor.fetchall()

    conexion.close()
    return ediciones

# FUNCION PARA REGISTRAR USUARIO
def registrar_usuario(nombre, apellidos, correo_electronico, contraseña):

    contraseña_hash = generate_password_hash(contraseña)
    fecha_registro = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO usuarios (nombre, apellidos, correo_electronico, contraseña, fecha_registro) VALUES (?, ?, ?, ?, ?)
    """, (nombre, apellidos, correo_electronico, contraseña_hash, fecha_registro))

    conexion.commit()
    conexion.close()

# FUNCION PARA INICIAR SESION
def obtener_usuario(correo_electronico):

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM usuarios WHERE correo_electronico = ?", (correo_electronico,)) # Buscamos el videojuego por su correo electronico
    usuario = cursor.fetchone() # Recuperamos solo una fila del resultado

    conexion.close()

    return usuario


# FUNCION PARA VERIFICAR CREDENCIALES
def verificar_credenciales(correo_electronico, contraseña):

    # Buscamos al usuario en la base de datos utilizando su correo
    usuario = obtener_usuario(correo_electronico)

    # Comprobamos si hemos encontrado al usuario
    # Si usuario es diferente de None, significa que existe
    if usuario is not None:

        # Comprobamos si la contraseña introducida coincide con la contraseña guardada
        if check_password_hash(usuario["contraseña"], contraseña):

            # Si la contraseña es correcta, devolvemos todos los datos del usuario
            return usuario

        else:

            # Si la contraseña es incorrecta, devolvemos None
            return None

    else:

        # Si el usuario no existe, también devolvemos None
        return None

# FUNCION PARA AÑADIR PEDIDO A LA TABLA PEDIDOS
def crear_pedido(id_usuario, total, juegos_cesta):
    # Obtenemos fecha y hora de compra
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conexion = conectar_db()
    cursor = conexion.cursor()

    # Registramos el pedido con el usuario, la fecha y el importe total
    cursor.execute("""
        INSERT INTO pedidos (id_usuario, fecha_pedido, total) VALUES (?, ?, ?)
    """, (id_usuario, fecha, total))

    id_pedido = cursor.lastrowid # Recuperamos el identificador del pedido

    # Recorremos los videojuegos de la cesta
    for id_videojuego in juegos_cesta:
    
        # Recuperamos la edicion seleccionada y las ediciones disponibles
        id_edicion = juegos_cesta[id_videojuego]
        ediciones = obtener_ediciones(id_videojuego)

        # Recorremos las ediciones disponibles
        for edicion in ediciones:

            if id_edicion == edicion["id_edicion"]: # Comprobamos si coincide con la edicion seleccionada
                precio = edicion["precio_edicion"] # Recuperamos el precio de la edicion

                # Registramos la edicion adquirida y la asociamos al pedido
                cursor.execute("""
                    INSERT INTO detalle_pedidos (id_edicion, id_pedido, precio_unidad) VALUES (?, ?, ?)
                """, (id_edicion, id_pedido, precio))

                break # Una vez encontrada la edicion seleccionada no hay que recorrer mas

    conexion.commit()
    conexion.close()

    return id_pedido


# FUNCION PARA OBTENER LOS VIDEOJUEGOS DE LA BIBLIOTECA
def obtener_biblioteca(id_usuario):

    conexion = conectar_db()
    cursor = conexion.cursor()

    # Obtenemos los videojuegos adquiridos por el usuario
    cursor.execute("""
        SELECT videojuegos.id_videojuego,
               videojuegos.nombre,
               videojuegos.imagen,
               videojuegos.genero,
               ediciones.nombre_edicion
        FROM pedidos
        JOIN detalle_pedidos ON pedidos.id_pedido = detalle_pedidos.id_pedido
        JOIN ediciones ON detalle_pedidos.id_edicion = ediciones.id_edicion
        JOIN videojuegos ON ediciones.id_videojuego = videojuegos.id_videojuego
        WHERE pedidos.id_usuario = ?
    """, (id_usuario,))

    # Recuperamos todos los videojuegos adquiridos
    juegos = cursor.fetchall()

    conexion.close()

    # Devolvemos los videojuegos de la biblioteca
    return juegos




    
    

    




    


    