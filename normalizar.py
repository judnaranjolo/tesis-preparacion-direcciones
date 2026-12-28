"""Piloto educativo de preparación de direcciones. No realiza geocodificación."""
import re
import unicodedata


TIPOS = {
    "CALLE": "CL", "CLLE": "CL", "CLL": "CL", "CL": "CL",
    "CARRERA": "KR", "CARERA": "KR", "CRA": "KR", "KRA": "KR",
    "CR": "KR", "KR": "KR", "K": "KR",
    "DIAGONAL": "DG", "DIAG": "DG", "DG": "DG",
    "TRANSVERSAL": "TV", "TRASVERSAL": "TV", "TRV": "TV", "TV": "TV",
}
RURAL = re.compile(r"\b(FINCA|CORREGIMIENTO|CORREGIMENTO|VEREDA|VRD|VDA|VRDA|KILOMETRO|KM)\b")


def preparar_direccion(valor):
    """Devuelve dirección normalizada, estado y motivo sin descartar registros.

    'preparada' indica una transformación sintáctica; no certifica existencia,
    exactitud postal ni aptitud para un proveedor concreto.
    """
    if valor is None:
        return {"normalizada": "", "estado": "revision", "motivo": "vacia"}
    if not isinstance(valor, str):
        return {"normalizada": "", "estado": "revision", "motivo": "tipo_no_texto"}
    texto = "".join(c for c in unicodedata.normalize("NFKD", valor)
                    if not unicodedata.combining(c)).upper().strip()
    if not texto:
        return {"normalizada": "", "estado": "revision", "motivo": "vacia"}
    rural = bool(RURAL.search(texto))
    texto = re.sub(r"\b(?:NUMERO|N[°º]|NO\.?)\s*(?=\d)", " ", texto)
    texto = re.sub(r"[#.()\-]", " ", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    avenida = re.match(r"^(?:AVENIDA|AV)\s+", texto)
    cuerpo = texto[avenida.end():] if avenida else texto
    prefijo = re.match(r"^([A-Z]+)\s*(?=\d)", cuerpo)
    tipo = TIPOS.get(prefijo.group(1)) if prefijo else None
    if tipo:
        if avenida:
            tipo = {"CL": "AC", "KR": "AK"}.get(tipo, "AV " + tipo)
        texto = tipo + " " + cuerpo[prefijo.end():]
    motivo = "rural" if rural else "sin_numero" if not re.search(r"\d", texto) else "prefijo_no_reconocido" if not tipo else ""
    return {"normalizada": texto, "estado": "revision" if motivo else "preparada", "motivo": motivo}


def preparar_registros(registros):
    """Conserva orden, identificadores y texto original de cada registro."""
    return [{**registro, **preparar_direccion(registro.get("direccion"))}
            for registro in registros]


if __name__ == "__main__":
    import json
    ejemplos = [
        {"id": "SINTETICO-01", "direccion": "calle 123 # 45-67"},
        {"id": "SINTETICO-02", "direccion": "Av. Carrera 234 No. 56-78"},
        {"id": "SINTETICO-03", "direccion": "Vereda Ejemplo kilometro 9"},
        {"id": "SINTETICO-04", "direccion": None},
    ]
    print(json.dumps(preparar_registros(ejemplos), indent=2, ensure_ascii=False))
