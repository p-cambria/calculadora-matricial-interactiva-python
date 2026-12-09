import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

class DimensionError(Exception):
    pass

class Matriz:
    def __init__(
            self,
            filas: int,
            columnas: int,
            valores: list[list[float]] | None = None
    ) -> None:
        if valores is None:
            self.__datos = np.zeros((filas, columnas), dtype=float)
        else:
            self.__datos = np.array(valores, dtype=float)
            if self.__datos.shape != (filas, columnas):
                raise ValueError(
                    f"Se esperaba una matriz de forma {(filas, columnas)}, "
                    f"pero se recibió {self.__datos.shape}."
                )

    @property
    def filas(self) -> int:
        return self.__datos.shape[0]

    @property
    def columnas(self) -> int:
        return self.__datos.shape[1]

    @property
    def datos(self) -> np.ndarray:
        return self.__datos.copy()

    def __str__(self) -> str:
        return str(self.__datos)

    def __repr__(self) -> str:
        return f"Matriz(filas={self.filas}, columnas={self.columnas})"

    def sumar(self, otra: "Matriz") -> "Matriz":
        a = (self.filas, self.columnas)
        b = (otra.filas, otra.columnas)

        if a != b:
            raise DimensionError(
                f"El tamaño de las matrices {a} y {b} no son compatibles para la suma. "
                f"Los tamaños deben ser iguales, ejemplo: a(2,3) y b(2,3)"
            )
        
        resultado_suma = np.add(self.__datos, otra.datos)
        return Matriz(self.filas, self.columnas, resultado_suma.tolist())

    def restar(self, otra: "Matriz") -> "Matriz":
        a = (self.filas, self.columnas)
        b = (otra.filas, otra.columnas)

        if a != b:
            raise DimensionError(
                f"El tamaño de las matrices {a} y {b} no son compatibles para la resta. "
                f"Los tamaños deben ser iguales, ejemplo: a(2,3) y b(2,3)"
            )
        
        resultado_resta = np.subtract(self.__datos, otra.datos)
        return Matriz(self.filas, self.columnas, resultado_resta.tolist())

    def mult_elemento(self, otra: "Matriz") -> "Matriz":
        a = (self.filas, self.columnas)
        b = (otra.filas, otra.columnas)

        if a != b:
            raise DimensionError(
                f"El tamaño de las matrices {a} y {b} no son compatibles para la multiplicación de elemento a elemento."
                f"Los tamaños deben ser iguales, ejemplo: a(2,3) y b(2,3)"
            )
        
        resultado_mult = np.multiply(self.__datos, otra.datos)
        return Matriz(self.filas, self.columnas, resultado_mult.tolist())


    def mult_matricial(self, otra: "Matriz") -> "Matriz":
        a = (self.filas, self.columnas)
        b = (otra.filas, otra.columnas)

        if self.columnas != otra.filas:
            raise DimensionError(
                f"No se pueden multiplicar las matrices de formas {a} y {b}:"
                f"Las columnas de la primera matriz deben coincidir con las filas de la segunda."
            )
        
        resultado_mult = self.__datos @ otra.datos
        return Matriz(self.filas, otra.columnas, resultado_mult.tolist())

    def escalar(self, factor: float) -> "Matriz":
        resultado = np.multiply(self.__datos, factor)
        return Matriz(self.filas, self.columnas, resultado.tolist())

    def transpuesta(self) -> "Matriz":
        resultado = self.__datos.T
        return Matriz(self.columnas, self.filas, resultado.tolist())

    def determinante(self) -> float:
        if self.filas != self.columnas:
            raise DimensionError(
                f"El determinante requiere una matriz cuadrada. "
                f"Se recibió una matriz de forma {(self.filas, self.columnas)}."
            )
        return float(np.linalg.det(self.__datos))


def pedir_dimension(nombre: str) -> int:
    while True:
        try:
            cantidad = int(input(f"Cantidad de {nombre}: "))
            if cantidad <= 0:
                raise ValueError(f"La cantidad de {nombre} debe ser mayor que cero.")
            return cantidad
        except (ValueError, TypeError):
            print(f"Introduce un número entero mayor que cero para las {nombre}.")


def pedir_matriz() -> Matriz:
    filas = pedir_dimension("filas")
    columnas = pedir_dimension("columnas")
    valores = []

    for i in range(filas):
        fila = []
        for j in range(columnas):
            while True:
                try:
                    valor = float(input(f"Valor en fila {i + 1}, columna {j + 1}: "))
                    fila.append(valor)
                    break
                except (ValueError, TypeError):
                    print("Introduce un número válido para esta celda.")

        valores.append(fila)

    return Matriz(filas, columnas, valores)

### Función para mostrar el menú y obtener la opción del usuario
def mostrar_menu() -> int:
    print("\nCalculadora de matrices")
    print("1. Determinante de A")
    print("2. Sumar A + B")
    print("3. Restar A - B")
    print("4. Multiplicar A y B elemento a elemento")
    print("5. Multiplicar matrices A @ B")
    print("6. Multiplicar A por un escalar")
    print("7. Transponer A")
    print("8. Visualizar matrices A y B")
    print("9. Exportar una matriz a CSV")
    print("0. Salir")

    while True:
        try:
            opcion = int(input("Elige una opción: "))
            if opcion not in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9):
                raise ValueError()
            return opcion
        except (ValueError, TypeError):
            print("Introduce una opción válida.")

### Función para guardar el log de operaciones
def guardar_log(operacion:str, resultado:str) -> None:
    archivo = open("sesion_log.txt", "a", encoding="utf-8")
    try:
        fecha= datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        archivo.write(f"[{fecha}] {operacion} | {resultado}\n")
    finally:
        archivo.close()


### Funciones de opciones del menú
def calcular_determinante(matriz: Matriz) -> None:
    try:
        mensaje = f"{matriz.determinante():g}"
    except DimensionError as error:
        mensaje = f"Error: {error}"

    print(f"Determinante: {mensaje}")
    try:
        guardar_log("Determinante", mensaje)
    except OSError as error:
        print(f"No se pudo guardar el registro: {error}")

def opcion_sumar(a: Matriz, b: Matriz) -> Matriz | None:
    try:
        resultado = a.sumar(b)
        mensaje = str(resultado)
    except DimensionError as error:
        resultado = None
        mensaje = f"Error: {error}"

    print(f"Resultado de la suma:\n{mensaje}")
    try:
        guardar_log("Suma", mensaje)
    except OSError as error:
        print(f"No se pudo guardar el registro: {error}")
    return resultado

def opcion_restar(a: Matriz, b: Matriz) -> Matriz | None:
    try:
        resultado = a.restar(b)
        mensaje = str(resultado)
    except DimensionError as error:
        resultado = None
        mensaje = f"Error: {error}"

    print(f"Resultado de la resta:\n{mensaje}")
    try:
        guardar_log("Resta", mensaje)
    except OSError as error:
        print(f"No se pudo guardar el registro: {error}")
    return resultado

def opcion_multiplicar(a: Matriz, b: Matriz) -> Matriz | None:
    try:
        resultado = a.mult_elemento(b)
        mensaje = str(resultado)
    except DimensionError as error:
        resultado = None
        mensaje = f"Error: {error}"

    print(f"Resultado de la multiplicación:\n{mensaje}")
    try:
        guardar_log("Multiplicación", mensaje)
    except OSError as error:
        print(f"No se pudo guardar el registro: {error}")
    return resultado

def opcion_multiplicar_matricial(a: Matriz, b: Matriz) -> Matriz | None:
    try:
        resultado = a.mult_matricial(b)
        mensaje = str(resultado)
    except DimensionError as error:
        resultado = None
        mensaje = f"Error: {error}"

    print(f"Resultado de la multiplicación matricial:\n{mensaje}")
    try:
        guardar_log("Multiplicación Matricial", mensaje)
    except OSError as error:
        print(f"No se pudo guardar el registro: {error}")
    return resultado

def opcion_escalar(a: Matriz) -> Matriz | None:
    while True:
        try:
            factor = float(input("Introduce el factor escalar: "))
            break
        except (ValueError, TypeError):
            print("Introduce un número válido para el factor escalar.")

    resultado = a.escalar(factor)
    mensaje = str(resultado)
    print(f"Resultado de la multiplicación de la primera matriz 'A' por el escalar:\n{mensaje}")
    try:
        guardar_log("Multiplicación por Escalar", mensaje)
    except OSError as error:
        print(f"No se pudo guardar el registro: {error}")
    return resultado

def opcion_transpuesta(a: Matriz) -> Matriz | None:
    resultado = a.transpuesta()
    mensaje = str(resultado)
    print(f"Resultado de la transpuesta de la primera matriz 'A':\n{mensaje}")
    try:
        guardar_log("Transpuesta", mensaje)
    except OSError as error:
        print(f"No se pudo guardar el registro: {error}")
    return resultado

def visualizar_matrices(a: Matriz, b: Matriz) -> None:
    datos_a = a.datos
    datos_b = b.datos

    minimo = min(datos_a.min(), datos_b.min())
    maximo = max(datos_a.max(), datos_b.max())

    figura, ejes = plt.subplots(1, 2, figsize=(9, 4), constrained_layout=True)

    for eje, datos, titulo in zip(ejes, (datos_a, datos_b), ("Matriz A", "Matriz B")):
        imagen = eje.imshow(datos, cmap="viridis", vmin=minimo, vmax=maximo)
        eje.set_title(titulo)
        eje.set_xlabel("Columna")
        eje.set_ylabel("Fila")

        filas, columnas = datos.shape
        eje.set_xticks(range(columnas), labels=range(1, columnas + 1))
        eje.set_yticks(range(filas), labels=range(1, filas + 1))

    figura.colorbar(imagen, ax=ejes, label="Valor")
    nombre_png = "comparacion_matrices.png"

    try:
        figura.savefig(nombre_png, dpi=150)
        print(f"Gráfica guardada en {nombre_png}")
        plt.show()
    except OSError as error:
        print(f"No se pudo guardar la gráfica: {error}")
        return
    finally:
        plt.close(figura)

    try:
        guardar_log("Visualización de A y B", nombre_png)
    except OSError as error:
        print(f"No se pudo guardar el registro: {error}")

def exportar_csv(matriz: Matriz) -> None:
    while True:
        try:
            texto = input(
                f"Escribe {matriz.columnas} encabezados separados por comas: "
            )
            encabezados = [nombre.strip() for nombre in texto.split(",")]

            if len(encabezados) != matriz.columnas or "" in encabezados:
                raise ValueError("Escribe un nombre por cada columna.")

            break
        except (ValueError, TypeError) as error:
            print(error)

    tabla = pd.DataFrame(matriz.datos, columns=encabezados)

    while True:
        try:
            archivo = input("Nombre del archivo CSV: ").strip()
            if not archivo:
                raise ValueError("Escribe un nombre para el archivo.")

            if not archivo.lower().endswith(".csv"):
                archivo += ".csv"

            tabla.to_csv(archivo, index=False, encoding="utf-8-sig")
            print(f"Matriz exportada a {archivo}")
            break
        except (ValueError, TypeError, OSError) as error:
            print(f"No se pudo exportar: {error}")

    try:
        guardar_log("Exportación CSV", archivo)
    except OSError as error:
        print(f"No se pudo guardar el registro: {error}")


def seleccionar_matriz(a: Matriz, b: Matriz | None, ultimo: Matriz | None) -> Matriz:
    disponibles = {"A": a}
    if b is not None:
        disponibles["B"] = b
    if ultimo is not None:
        disponibles["R"] = ultimo
        print("R representa el último resultado matricial.")

    opciones = ", ".join(disponibles)
    while True:
        try:
            seleccion = input(f"Matriz para exportar ({opciones}): ").strip().upper()
            if seleccion not in disponibles:
                raise ValueError(f"Elige una de estas opciones: {opciones}.")
            return disponibles[seleccion]
        except (ValueError, TypeError) as error:
            print(error)


def main() -> None:
    print("Bienvenido a la calculadora de matrices.")
    print("Primero, ingresa la matriz 'A' con la que deseas trabajar.")
    a = pedir_matriz()
    b = None
    ultimo_resultado = None

    while True:
        resultado = None
        opcion = mostrar_menu()
        if opcion == 0:
            break
        elif opcion == 1:
            calcular_determinante(a)
        elif opcion == 2:
            if b is None:
                print("Primero, ingresa la segunda matriz 'B'.")
                b = pedir_matriz()
            resultado = opcion_sumar(a, b)
        elif opcion == 3:
            if b is None:
                print("Primero, ingresa la segunda matriz 'B'.")
                b = pedir_matriz()
            resultado = opcion_restar(a, b)
        elif opcion == 4:
            if b is None:
                print("Primero, ingresa la segunda matriz 'B'.")
                b = pedir_matriz()
            resultado = opcion_multiplicar(a, b)
        elif opcion == 5:
            if b is None:
                print("Primero, ingresa la segunda matriz 'B'.")
                b = pedir_matriz()
            resultado = opcion_multiplicar_matricial(a, b)
        elif opcion == 6:
            resultado = opcion_escalar(a)
        elif opcion == 7:
            resultado = opcion_transpuesta(a)
        elif opcion == 8:
            if b is None:
                print("Ingresa la segunda matriz 'B'.")
                b = pedir_matriz()
            visualizar_matrices(a, b)
        elif opcion == 9:
            exportar_csv(seleccionar_matriz(a, b, ultimo_resultado))

        if resultado is not None:
            ultimo_resultado = resultado


if __name__ == "__main__":
    main()
