"""Utilidades compartidas del núcleo."""

import unicodedata


def normalizar_texto(texto: str) -> str:
    """Te deja un texto listo para buscar: sin tildes, en minúsculas y sin espacios de más.

    Por ejemplo, "  José   María " queda "jose maria".
    """
    sin_tildes = "".join(
        caracter
        for caracter in unicodedata.normalize("NFKD", texto)
        if not unicodedata.combining(caracter)
    )
    return " ".join(sin_tildes.casefold().split())
