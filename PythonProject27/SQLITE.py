import sqlite3

DB_NAME = "instituto.db"

class Estudiante:
    def __init__(self, nombre, carrera, promedio):
        self.nombre = nombre
        self.carrera = carrera
        self.promedio = promedio

    @staticmethod
    def _conn():
        conn = sqlite3.connect(DB_NAME)
        conn.row_factory = sqlite3.Row
        conn.execute("""
            CREATE TABLE IF NOT EXISTS estudiantes (
                id_estudiante INTEGER PRIMARY KEY AUTO_INCREMENT,
                nombre TEXT NOT NULL,
                carrera TEXT NOT NULL,
                promedio REAL
            );
        """)
        conn.commit()
        return conn

    def guardar(self):
        with self._conn() as conn:
            conn.execute(
                "INSERT INTO estudiantes (nombre, carrera, promedio) VALUES (?, ?, ?)",
                (self.nombre, self.carrera, self.promedio)
            )
        print(f"Estudiante '{self.nombre}' guardado con éxito.")

    @staticmethod
    def listar():
        with Estudiante._conn() as conn:
            cur = conn.execute("SELECT * FROM estudiantes")
            filas = cur.fetchall()
            if not filas:
                print("No hay estudiantes registrados.")
                return
            print("\n--- LISTADO DE ESTUDIANTES ---")
            for f in filas:
                print(f"ID: {f['id_estudiante']} | Nombre: {f['nombre']} | Carrera: {f['carrera']} | Promedio: {f['promedio']}")

    @staticmethod
    def modificar():
        ide = input("Ingrese ID del estudiante a modificar: ")
        with Estudiante._conn() as conn:
            cur = conn.execute("SELECT * FROM estudiantes WHERE id_estudiante = ?", (ide,))
            fila = cur.fetchone()
            if not fila:
                print("No se encontró el estudiante.")
                return
            nombre = input(f"Nuevo nombre [{fila['nombre']}]: ") or fila['nombre']
            carrera = input(f"Nueva carrera [{fila['carrera']}]: ") or fila['carrera']
            promedio = input(f"Nuevo promedio [{fila['promedio']}]: ") or fila['promedio']
            conn.execute("UPDATE estudiantes SET nombre=?, carrera=?, promedio=? WHERE id_estudiante=?",
                         (nombre, carrera, promedio, ide))
        print("Estudiante actualizado con éxito.")

    @staticmethod
    def eliminar():
        ide = input("Ingrese ID del estudiante a eliminar: ")
        with Estudiante._conn() as conn:
            cur = conn.execute("DELETE FROM estudiantes WHERE id_estudiante = ?", (ide,))
            if cur.rowcount == 0:
                print("No se encontró el estudiante.")
            else:
                print("Estudiante eliminado con éxito.")

    @staticmethod
    def promedio_general():
        with Estudiante._conn() as conn:
            cur = conn.execute("SELECT AVG(promedio) AS prom FROM estudiantes")
            prom = cur.fetchone()["prom"]
            if prom:
                print(f"\nPromedio general: {prom:.2f}")
            else:
                print("No hay datos para calcular el promedio.")

class Curso:
    def __init__(self, nombre, carrera, id_docente):
        self.nombre = nombre
        self.id_docente = id_docente

    @staticmethod
    def _conn():
        conn = sqlite3.connect(DB_NAME)
        conn.row_factory = sqlite3.Row
        conn.execute("""
            CREATE TABLE IF NOT EXISTS cursos (
                id_curso INTGER PRIMARY KEY AUTO_INCREMENT,
                nombre TEXT NOT NULL,
                id_docente TEXT NOT NULL,
                
            );
        """)
        conn.commit()
        return conn

    def guardar(self):
        with self._conn() as conn:
            conn.execute(
                "INSERT INTO curso (nombre, id:docente) VALUES (?, ?, ?)",
                (self.nombre, self.id_docente)
            )
        print(f"Curso '{self.nombre}' guardado con éxito.")

    @staticmethod
    def listar():
        with Curso._conn() as conn:
            cur = conn.execute("""SELECT * FROM c.id_cursos AS cursos, d.nombre AS docente""")
            filas = cur.fetchall()
            if not filas:
                print("No hay cursos registrados.")
                return
            print("\n--- LISTADO DE CURSOS ---")
            for f in filas:
                print(f"ID: {f['id_curso']} | Curso: {f['curso']} | Docente: {f['docente']}")

    @staticmethod
    def modificar():
        ide = input("Ingrese el ID del curso a modificar: ")
        with Curso._conn() as conn:
            cur = conn.execute("SELECT * FROM curso WHERE id_curso = ?", (ide,))
            fila = cur.fetchone()
            if not fila:
                print("No se encontró el curso.")
                return
            nombre = input(f"Nuevo nombre [{fila['nombre']}]: ") or fila['nombre']
            id_docente= input(f"Nuevo id_docente [{fila['id_docente']}]: ") or fila['id_docente']
            conn.execute("UPDATE curso SET nombre=?, id_docente=? WHERE id_curso=?",
                         (nombre, id_docente, ide))
        print("Curso actualizado con éxito.")

    @staticmethod
    def eliminar():
        ide = input("Ingrese ID del curso a eliminar: ")
        with Curso._conn() as conn:
            cur = conn.execute("DELETE FROM curso WHERE id_curso = ?", (ide,))
            if cur.rowcount == 0:
                print("No se encontró el curso.")
            else:
                print("Curso eliminado con éxito.")


class Curso:
    def __init__(self, nombre, id_docente):
        self.nombre = nombre
        self.id_docente = id_docente

    @staticmethod
    def _conn():
        conn = sqlite3.connect(DB_NAME)
        conn.row_factory = sqlite3.Row
        conn.execute("""
            CREATE TABLE IF NOT EXISTS cursos (
                id_curso INTEGER PRIMARY KEY AUTO_INCREMENT,
                nombre TEXT NOT NULL,
                id_docente TEXT NOT NULL,

            );
        """)
        conn.commit()
        return conn

    def guardar(self):
        with self._conn() as conn:
            conn.execute(
                "INSERT INTO curso (nombre, id:docente) VALUES (?, ?)",
                (self.nombre, self.id_docente)
            )
        print(f"Curso '{self.nombre}' guardado con éxito.")

    @staticmethod
    def listar():
        with Curso._conn() as conn:
            cur = conn.execute("""SELECT * FROM c.id_cursos AS cursos, d.nombre AS docente""")
            filas = cur.fetchall()
            if not filas:
                print("No hay cursos registrados.")
                return
            print("\n--- LISTADO DE CURSOS ---")
            for f in filas:
                print(f"ID: {f['id_curso']} | Curso: {f['curso']} | Docente: {f['docente']}")

    @staticmethod
    def modificar():
        ide = input("Ingrese el ID del curso a modificar: ")
        with Curso._conn() as conn:
            cur = conn.execute("SELECT * FROM curso WHERE id_curso = ?", (ide,))
            fila = cur.fetchone()
            if not fila:
                print("No se encontró el curso.")
                return
            nombre = input(f"Nuevo nombre [{fila['nombre']}]: ") or fila['nombre']
            id_docente = input(f"Nuevo id_docente [{fila['id_docente']}]: ") or fila['id_docente']
            conn.execute("UPDATE curso SET nombre=?, id_docente=? WHERE id_curso=?",
                         (nombre, id_docente, ide))
        print("Curso actualizado con éxito.")

    @staticmethod
    def eliminar():
        ide = input("Ingrese ID del curso a eliminar: ")
        with Curso._conn() as conn:
            cur = conn.execute("DELETE FROM curso WHERE id_curso = ?", (ide,))
            if cur.rowcount == 0:
                print("No se encontró el curso.")
            else:
                print("Curso eliminado con éxito.")

class Docente:
    def __init__(self, nombre, id_docente):
        self.nombre = nombre
        self.id_docente = id_docente

    @staticmethod
    def _conn():
        conn = sqlite3.connect(DB_NAME)
        conn.row_factory = sqlite3.Row
        conn.execute("""
            CREATE TABLE IF NOT EXISTS docente (
                id_docente INTGER PRIMARY KEY AUTO_INCREMENT,
                nombre TEXT NOT NULL,
                id_docente TEXT NOT NULL,

            );
        """)
        conn.commit()
        return conn

    def guardar(self):
        with self._conn() as conn:
            conn.execute(
                "INSERT INTO docente (nombre, id:docente) VALUES (?, ?)",
                (self.nombre, self.id_docente)
            )
        print(f"Docente '{self.nombre}' guardado con éxito.")

    @staticmethod
    def listar():
        with Docente._conn() as conn:
            cur = conn.execute("""SELECT * FROM docente""")
            filas = cur.fetchall()
            if not filas:
                print("No hay docente registrados.")
                return
            print("\n--- LISTADO DE DOCENTES ---")
            for f in filas:
                print(f"ID: {f['id_docente']} | Nombre: {f['nombre']}")

    @staticmethod
    def modificar():
        ide = input("Ingrese el ID del docente a modificar: ")
        with Docente._conn() as conn:
            cur = conn.execute("SELECT * FROM docente WHERE id_docnete = ?", (ide,))
            fila = cur.fetchone()
            if not fila:
                print("No se encontró al docente.")
                return
            nombre = input(f"Nuevo nombre [{fila['nombre']}]: ") or fila['nombre']
            id_docente = input(f"Nuevo id_docente [{fila['id_docente']}]: ") or fila['id_docente']
            conn.execute("UPDATE docentes SET nombre=?, id_docente=? WHERE id_docente=?",
                         (nombre, ide))
        print("Docente actualizado con éxito.")

    @staticmethod
    def eliminar():
        ide = input("Ingrese ID del docente a eliminar: ")
        with Curso._conn() as conn:
            cur = conn.execute("DELETE FROM docente WHERE id_docente = ?", (ide,))
            if cur.rowcount == 0:
                print("No se encontró al docente.")
            else:
                print("Docente eliminado con éxito.")

# --- MENÚ PRINCIPAL ---
def menu():
    while True:
        print("\n--- MENU ---")
        print("1. Estudiantes")
        print("2. Docentes")
        print("3. Cursos")
        print("4. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            while True:
                print("\n===== MENÚ DE ESTUDIANTES =====")
                print("1. Ingresar estudiante")
                print("2. Listar estudiantes")
                print("3. Modificar estudiante")
                print("4. Eliminar estudiante")
                print("5. Promedio general")
                print("6. Regresar")
                sub = input("Seleccione una opción: ")

                if sub == "1":
                    nombre = input("Nombre: ")
                    carrera = input("Carrera: ")
                    promedio = float(input("Promedio: "))
                    e = Estudiante(nombre, carrera, promedio)
                    e.guardar()
                elif opcion == "2":
                    Estudiante.listar()
                elif opcion == "3":
                    Estudiante.modificar()
                elif opcion == "4":
                    Estudiante.eliminar()
                elif opcion == "5":
                    Estudiante.promedio_general()
                elif opcion == "6":
                    print("Saliendo del programa...")
                    break
                else:
                    print("Opción inválida. Intente nuevamente.")
        elif opcion == "2":
            while True:
                print("\n=====DOCENTES =====")
                print("1. Ingresar docente")
                print("2. Listar docentes")
                print("3. Modificar docente")
                print("4. Eliminar docente")
                print("5. Regresar")
                sub = input("Seleccione una opcion: ")
                if sub == "1":
                    nombre = input("Nombre: ")
                    id_docente = input("Ingrese ID_docente: ")
                    Docente(nombre, id_docente).guardar()
                elif sub == "2":
                    Docente.listar()
                elif sub == "3":
                    Docente.modificar()
                elif sub == "4":
                    Docente.eliminar()
                elif sub == "5":
                    break
                else:
                    print("Opción inválida.Vuelva a intentarlo.")
        elif opcion == "3":
            while True:
                print("\n=====CURSOS=====")
                print("1. Ingresar curso")
                print("2. Listar cursos")
                print("3. Modificar curso")
                print("4. Eliminar curso")
                print("5. Regresar")
                sub = input("Seleccione una opcion: ")
                if sub == "1":
                    nombre = input("Nombre: ")
                    id_curso = input("Ingrese id_curso: ")
                    Curso(nombre, id_curso).guardar()
                elif sub == "2":
                    Curso.listar()
                elif sub == "3":
                    Curso.modificar()
                elif sub == "4":
                    Curso.eliminar()
                elif sub == "5":
                    break
                else:
                    print("Opción inválida.")
        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu()
