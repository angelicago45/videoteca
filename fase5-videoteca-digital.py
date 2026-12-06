"""Fase 5 - Fundamentos de Programacion, problema 4: videoteca digital.

Ejemplo educativo: contar los titulos que cumplen simultaneamente
un umbral de calificacion y un anio minimo de lanzamiento.
"""

# Matriz: [titulo, anio de lanzamiento, calificacion (1 a 10), genero].
CATALOGO = [
    ["Aventura Espacial", 2023, 9, "Ciencia ficcion"],
    ["Misterio Nocturno", 2018, 8, "Suspenso"],
    ["Mundo Digital", 2024, 7, "Animacion"],
    ["Viaje al Futuro", 2022, 10, "Ciencia ficcion"],
    ["Ciudad Perdida", 2019, 6, "Aventura"],
    ["El Ultimo Portal", 2020, 8, "Fantasia"],
    ["Suenos Animados", 2021, 9, "Animacion"],
]

# Criterios propuestos para este ejercicio.
CALIFICACION_MINIMA = 8
ANIO_LIMITE = 2020


def contar_titulos(catalogo, calificacion_minima, anio_limite):
    """Cuenta los titulos que cumplen ambos criterios al mismo tiempo."""
    cantidad = 0
    for pelicula in catalogo:
        titulo, anio, calificacion, genero = pelicula
        if calificacion >= calificacion_minima and anio >= anio_limite:
            cantidad += 1
    return cantidad


def main():
    total = contar_titulos(CATALOGO, CALIFICACION_MINIMA, ANIO_LIMITE)
    print("=== VIDEOTECA DIGITAL ===")
    print("Titulos registrados:", len(CATALOGO))
    print("Calificacion minima:", CALIFICACION_MINIMA)
    print("Anio limite:", ANIO_LIMITE)
    print("Titulos que cumplen ambos criterios:", total)


if __name__ == "__main__":
    main()
