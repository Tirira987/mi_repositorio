Sistema de Gestión de Mascotas

Este repositorio contiene la resolución de la tarea práctica que compara dos paradigmas de desarrollo de software en Python: Programación Tradicional (Estructurada) y Programación Orientada a Objetos (POO).

Información del Estudiante
Nombre Completo: Richard Arturo Tirira Díaz.
Asignatura: Programacion Orientada a Objetos.
Fecha: 14 Junio 2026

---

 Descripción de los Programas

El proyecto está diseñado para resolver la misma necesidad de negocio: registrar y exponer los datos básicos de una mascota (Nombre, Especie, Edad). Sin embargo, se divide en dos enfoques:

programacion_tradicional: Desarrollado de manera secuencial y modular mediante funciones y diccionarios, solicitando la entrada de datos directamente por consola al usuario (`input()`).
programacion_poo: Desarrollado de manera modular dividiendo la responsabilidad en dos archivos (`mascota.py` y `main.py`). Modela el concepto de una mascota a través de una clase, instanciando objetos en memoria con estados y comportamientos propios.

---

 Reflexión: Diferencias entre Programación Tradicional y POO

Tras el desarrollo de ambas soluciones, se identifican las siguientes diferencias críticas entre ambos paradigmas:

* Organización y Estructura: En la Programación Tradicional, los datos (variables/diccionarios) y la lógica (funciones) están separados; las funciones operan *sobre* los datos que se les pasan. En la POO, los datos (atributos) y el comportamiento (métodos) se unifican en una sola entidad lógica llamada Clase.
* Abstracción y Reutilización: La POO permite generar un "molde" (`Mascota`) que facilita crear múltiples registros (instancias u objetos como `mascota1` y `mascota2`) sin duplicar lógica ni generar estructuras de control complejas para almacenar datos volátiles. En la tradicional, escalar el programa para manejar múltiples mascotas requeriría matrices, listas de diccionarios y un control manual más propenso a errores.
* Mantenibilidad: El enfoque POO distribuido en archivos (`main.py` y `mascota.py`) promueve un código más limpio y escalable (Arquitectura Limpia). Si en el futuro se requiere agregar una nueva propiedad (como la "Raza"), en POO basta con modificar la clase, mientras que en el enfoque tradicional se tendrían que rastrear y actualizar todas las funciones que manipulan esa estructura de datos manual.
