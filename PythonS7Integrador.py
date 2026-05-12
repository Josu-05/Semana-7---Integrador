# Inicio Programa Principal ########

# Importar Bibliotecas
import pyodbc
import json


# Clase Principal

class GestorCanciones:

    # Constructor
    def __init__(self):

        try:

            # Leer archivo JSON

            with open('config.json', 'r') as archivo_config:

                config = json.load(archivo_config)

            # Recuperar datos del JSON

            self.name_server = config['name_server']
            self.database = config['database']
            self.username = config['username']
            self.password = config['password']
            self.controlador_odbc = config['controlador_odbc']

            # Cadena de conexión

            self.connection_string = f'''
            DRIVER={{{self.controlador_odbc}}};
            SERVER={self.name_server};
            DATABASE={self.database};
            UID={self.username};
            PWD={self.password};
            '''

            # Conexión SQL Server

            self.conexion = pyodbc.connect(self.connection_string)

            print("\n Conexion Exitosa con SQL Server\n")

        except Exception as e:

            print("\n\tOcurrió un error al conectar a SQL Server:\n\n", e)



    # =========================================
    # CONSULTAR CANCIONES
    # =========================================

    def consultar_registros(self):

        try:

            print("\n\t\tCONSULTA CANCIONES:\n")

            SQL_QUERY = """
            EXEC SP_ConsultarCanciones
            """

            cursor = self.conexion.cursor()

            cursor.execute(SQL_QUERY)

            records = cursor.fetchall()

            for r in records:

                print(
                    f"{r.idCancion}\t"
                    f"{r.tituloCancion}\t"
                    f"{r.duracionCancion}\t"
                    f"{r.idAlbum}\t"
                    f"{r.idArtista}"
                )

        except Exception as e:

            print("\n\tOcurrió un error al consultar a SQL Server:\n\n", e)



    # =========================================
    # INSERTAR CANCION
    # =========================================

    def crear_registros(self):

        try:

            print("\n\t\tINSERTAR NUEVA CANCION:\n")

            SQL_QUERY = """
            EXEC SP_InsertarCancion ?,?,?,?
            """
            l_tituloCancion = input("Ingrese Titulo Cancion:\t")
            l_duracionCancion = input("Ingrese Duracion (HH:MM:SS):\t")
            l_idAlbum = int(input("Ingrese ID Album:\t"))
            l_idArtista = int(input("Ingrese ID Artista:\t"))

            cursor = self.conexion.cursor()

            cursor.execute(
                SQL_QUERY,
                (
                    l_tituloCancion,
                    l_duracionCancion,
                    l_idAlbum,
                    l_idArtista
                )
            )

            self.conexion.commit()

            print("\n Inserción Exitosa\n")

        except Exception as e:

            print("\n\tOcurrió un error al insertar en SQL Server:\n\n", e)



    # =========================================
    # ACTUALIZAR CANCION
    # =========================================

    def actualizar_registros(self):

        try:

            print("\n\t\tACTUALIZAR CANCION:\n")

            SQL_QUERY = """
            EXEC SP_ActualizarCancion ?,?,?,?,?
            """

            l_idCancion = int(input("Ingrese ID Cancion a Actualizar:\t"))
            l_tituloCancion = input("Ingrese Nuevo Titulo:\t")
            l_duracionCancion = input("Ingrese Nueva Duracion (HH:MM:SS):\t")
            l_idAlbum = int(input("Ingrese Nuevo ID Album:\t"))
            l_idArtista = int(input("Ingrese Nuevo ID Artista:\t"))

            cursor = self.conexion.cursor()

            cursor.execute(
                SQL_QUERY,
                (
                    l_idCancion,
                    l_tituloCancion,
                    l_duracionCancion,
                    l_idAlbum,
                    l_idArtista
                )
            )

            self.conexion.commit()

            print("\n Actualización Exitosa\n")

        except Exception as e:

            print("\n\tOcurrió un error al actualizar en SQL Server:\n\n", e)



    # =========================================
    # ELIMINAR CANCION
    # =========================================

    def eliminar_registros(self):

        try:

            print("\n\t\tELIMINAR CANCION:\n")

            SQL_QUERY = """
            EXEC SP_EliminarCancion ?
            """

            l_idCancion = int(input("Ingrese ID Cancion a Eliminar:\t"))

            cursor = self.conexion.cursor()

            cursor.execute(SQL_QUERY, (l_idCancion,))

            self.conexion.commit()

            print("\n Eliminación Exitosa\n")

        except Exception as e:

            print("\n\tOcurrió un error al eliminar en SQL Server:\n\n", e)



    # =========================================
    # MENU PRINCIPAL
    # =========================================

    def mostrar_menu(self):

        while True:

            print("\n\t********************************")
            print("\t** SISTEMA CRUD CANCIONES **")
            print("\t********************************")

            print("\n\t1. Insertar Cancion")
            print("\t2. Consultar Canciones")
            print("\t3. Actualizar Cancion")
            print("\t4. Eliminar Cancion")
            print("\t5. Salir\n")

            opcion = input("Seleccione una opción (1-5):\t")

            if opcion == '1':

                self.crear_registros()

            elif opcion == '2':

                self.consultar_registros()

            elif opcion == '3':

                self.actualizar_registros()

            elif opcion == '4':

                self.eliminar_registros()

            elif opcion == '5':

                print("\nSaliendo del programa...")

                self.conexion.close()

                print("\n Conexion Cerrada")

                break

            else:

                print("\n Opción no válida")



# Programa Principal

gestor = GestorCanciones()

gestor.mostrar_menu()