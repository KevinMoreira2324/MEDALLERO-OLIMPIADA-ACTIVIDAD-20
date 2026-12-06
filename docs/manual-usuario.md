# Manual de usuario - Control de Medallero de Olimpiada

## 1. Descripción del programa

Programa de consola con menú que permite registrar participantes de una
olimpiada, consultarlos y obtener el medallero por unidad educativa.
Todos los datos del manual son **ficticios**.

## 2. Instrucciones de ejecución

1. Instalar Python 3 o usar [Google Colab](https://colab.research.google.com).
2. Descargar `main.py` del repositorio.
3. Ejecutar:

```bash
python main.py
```

En Colab, abrir `proyecto.ipynb` y presionar el botón de ejecución.

## 3. Funcionalidades

| Opción | Función | Qué hace |
|---|---|---|
| 1 | Registrar participante | Pide nombre, unidad, área y medalla, y guarda el registro. |
| 2 | Mostrar participantes | Lista todos los registros guardados. |
| 3 | Mostrar medallero | Cuenta oro, plata y bronce por unidad educativa. |
| 4 | Buscar por área | Muestra los participantes de un área. |
| 5 | Salir | Cierra el programa. |

## 4. Ejemplos de utilización

### 4.1. Registrar un participante

1. Elegir la opción **1**.
2. Escribir el nombre: `Ana Perez`.
3. Escribir la unidad educativa: `Unidad Educativa A`.
4. Elegir el número del área (por ejemplo, `10` para Programacion).
5. Elegir la medalla (por ejemplo, `1` para Oro).

### 4.2. Consultar el medallero

Elegir la opción **3**. Ejemplo de salida:

```text
Unidad educativa        Oro  Plata  Bronce
--------------------------------------------
Unidad Educativa A        1      0       1
Unidad Educativa B        0      1       0
```

## 5. Capturas del funcionamiento

![Menú principal](img/menu.png)

![Registro de un participante](img/registro.png)

![Medallero](img/medallero.png)

## 6. Mensajes frecuentes

- **Opción inválida:** se escribió un número fuera del menú. Intente de nuevo.
- **El nombre y la unidad educativa son obligatorios:** no se pueden dejar vacíos.

[Volver al README](../README.md)
