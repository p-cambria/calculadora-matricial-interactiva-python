# Calculadora matricial en Python

Desarrollé esta aplicación de consola como práctica de mi maestría en Ciencia de Datos. Partí de una clase que representa una matriz y fui agregando operaciones, validación de entradas, visualización y exportación de resultados.

![Comparación de dos matrices de dos filas y dos columnas con una escala de color compartida](docs/comparacion.png)

## Una prueba desde el menú

Ingresa la matriz A con dos filas, dos columnas y los valores 1, 2, 3 y 4 en ese orden. Elige la opción 4 e ingresa B con las mismas dimensiones y los valores 5, 6, 7 y 8. La calculadora conserva B para las operaciones siguientes.

| Opción | Qué ocurre con estas matrices |
|---|---|
| 4 · Multiplicación elemento a elemento | La primera fila del resultado es 5, 12. |
| 5 · Producto matricial | La primera fila es 19, 22. El 19 se obtiene de 1 × 5 + 2 × 7. |
| 8 · Visualizar | Compara A y B con una escala de color común y guarda `comparacion_matrices.png`. Cierra la figura para volver al menú. |
| 9 · Exportar | Selecciona R para guardar el último resultado matricial. Escribe dos encabezados separados por comas y el nombre del archivo CSV. |

También puedes calcular el determinante, sumar, restar, multiplicar por un escalar y transponer A. Elige 0 para salir. Las operaciones quedan registradas con fecha y hora en `sesion_log.txt`, en la carpeta de ejecución.

## Qué practiqué

- **Programación orientada a objetos.** La clase `Matriz` encapsula un array 2D de NumPy. Las propiedades exponen sus dimensiones y permiten consultar una copia de los datos.
- **Manejo de excepciones.** Si las dimensiones son incompatibles, `DimensionError` indica qué operación falló. El menú permite seguir trabajando con las matrices ingresadas.
- **Trabajo con datos.** NumPy realiza los cálculos, Matplotlib compara las matrices y pandas exporta A, B o el último resultado matricial con encabezados configurables.

Pablo Cambria · [GitHub](https://github.com/p-cambria)
