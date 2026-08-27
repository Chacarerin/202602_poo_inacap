# POO INACAP | Control de acceso para gimnasio

> Repositorio académico para explorar los fundamentos de la programación orientada a objetos mediante un caso práctico de gestión de socios.

[![Lenguaje](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Asignatura](https://img.shields.io/badge/Área-Programación%20Orientada%20a%20Objetos-1F4E79)](#propósito)
[![Estado](https://img.shields.io/badge/Estado-en%20desarrollo-C58B2A)](#estado-del-proyecto)

## Propósito

Este proyecto representa una primera aproximación práctica a la **programación orientada a objetos (POO)**. El dominio elegido es un gimnasio que necesita identificar a sus socios, registrar sus visitas y determinar si pueden ingresar según el estado de sus pagos.

La propuesta conecta conceptos abstractos de la asignatura con una situación reconocible: cada socio se modela como un objeto con información propia y comportamientos definidos.

## Objetivos de aprendizaje

- Reconocer una clase como molde para crear objetos.
- Definir atributos que representen el estado de un socio.
- Implementar métodos que modifiquen o consulten ese estado.
- Utilizar condiciones para controlar el acceso al gimnasio.
- Organizar un programa Python de manera legible y progresiva.

## Modelo conceptual

La clase `Socio` reúne tres ideas principales:

| Elemento | Representación | Función |
| --- | --- | --- |
| Identidad | `nombre`, `numero` | Distingue a cada socio. |
| Estado | `al_dia`, `visitas` | Describe su situación actual. |
| Comportamiento | `registrar_visita()`, `puede_entrar()` | Define acciones y consultas. |

En el archivo `gym.py`, la clase `Clientes` se utiliza para consultar si un cliente existe y si sus pagos están al día antes de autorizar su ingreso.

## Estructura del repositorio

```text
.
├── gym.py                     # Ejemplo funcional de control de ingreso
├── gym_sol.py                 # Ejercicio POO en desarrollo
├── apuntes.md                 # Notas de aprendizaje de la asignatura
├── informe.md                 # Registro reflexivo de la clase
├── changelog.md               # Bitácora de prompts y respuestas
├── gemini.md                  # Instrucciones para el trabajo en el repositorio
└── prueba/                    # Copia de referencia del ejercicio
    └── 202602_poo_inacap/
```

## Ejecución

Se requiere Python 3. Desde la raíz del repositorio:

```bash
python3 gym.py
```

El programa solicitará el nombre y el número de socio. La ejecución de referencia contempla los siguientes casos:

- `Juan Perez`, número `12345`: acceso autorizado.
- `Maria Soto`, número `67890`: acceso rechazado por pagos pendientes.
- Cualquier otro número: socio no encontrado.

Para revisar la sintaxis de los archivos Python:

```bash
python3 -m py_compile gym.py gym_sol.py
```

## Estado del proyecto

El repositorio se encuentra en una etapa temprana de desarrollo académico. `gym.py` permite observar un flujo completo de verificación de ingreso. `gym_sol.py` contiene la estructura de la clase `Socio`, el contador de visitas y el método de consulta de acceso, y será completado y validado durante el avance de la asignatura.

## Próximos pasos

1. Completar la lógica de `Socio.puede_entrar()`.
2. Incorporar pruebas funcionales para visitas y autorización de ingreso.
3. Mejorar la separación entre datos, lógica y presentación.
4. Ampliar el modelo con operaciones de registro y búsqueda de socios.
5. Documentar cada avance con ejemplos y conclusiones.

## Enfoque académico

Este repositorio prioriza la comprensión gradual de los conceptos por sobre la complejidad técnica. Cada modificación debe poder explicarse en términos de clases, objetos, atributos, métodos y reglas del dominio.

---

**Asignatura:** Programación Orientada a Objetos  
**Institución:** INACAP  
**Periodo:** 2026
