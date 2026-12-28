# Preparación de direcciones para análisis espacial

Piloto de portafolio de [judnaranjolo](https://github.com/judnaranjolo), derivado de la etapa de preparación de direcciones de su tesis. Presenta un problema frecuente al trabajar con datos administrativos: convertir textos heterogéneos en entradas consistentes y separar los casos que requieren revisión.

**Todos los ejemplos son inventados.** No se incluyen bases de la investigación, direcciones de participantes, coordenadas, resultados empíricos ni conexiones a servicios externos.

## Ejecutar en dos pasos

Requiere Python 3.9 o posterior; usa únicamente la biblioteca estándar.

```sh
python normalizar.py
python -m unittest -v
```

El primer comando muestra cuatro registros sintéticos y su clasificación; el segundo ejecuta las pruebas. No se escriben archivos ni se envían datos por internet.

## Ejemplo

| Entrada inventada | Salida | Estado |
|---|---|---|
| calle 123 # 45-67 | CL 123 45 67 | preparada |
| Av. Carrera 234 No. 56-78 | AK 234 56 78 | preparada |
| Vereda Ejemplo kilometro 9 | VEREDA EJEMPLO KILOMETRO 9 | revisión: rural |
| valor ausente | texto vacío | revisión: vacía |

`preparada` significa que se reconoció el prefijo vial y se normalizó la sintaxis. No implica que la dirección exista, esté completa o pueda localizarse.

## Relación con la tesis

Los notebooks originales de preparación de direcciones contienen reglas para eliminar tildes, unificar mayúsculas, reconocer variantes de calle/carrera/diagonal/transversal y preparar insumos de georreferenciación. Otro notebook realiza cruces espaciales entre puntos, manzanas y UPZ.

Este piloto extrae una parte de esa lógica y la refactoriza con asistencia de IA para facilitar su lectura y uso docente. No es una copia exacta del procesamiento original ni una reproducción de los resultados de la tesis. Incluye pruebas nuevas con entradas inventadas; no se ha validado equivalencia con las bases originales.

Cambios deliberados respecto de los notebooks:

- Conserva los registros rurales y no reconocidos, con un motivo de revisión, en lugar de eliminarlos.
- Aplica sustituciones delimitadas para evitar modificar fragmentos de palabras como NORTE.
- Trata explícitamente los valores vacíos y los tipos que no son texto.
- Sustituye dependencias de procesamiento tabular por funciones pequeñas de la biblioteca estándar.
- Elimina rutas locales, lecturas de bases, salidas históricas y llamadas a geocodificadores.

## Uso en una clase de análisis de datos

1. Ejecutar los ejemplos y distinguir normalización, validación y geocodificación.
2. Proponer una variante de escritura y escribir una prueba antes de ampliar el diccionario `TIPOS`.
3. Comparar cuántos registros quedarían fuera del análisis al descartar todos los casos de revisión.
4. Discutir cómo conservar la trazabilidad: identificador, entrada original, transformación y motivo.

## Límites y siguiente etapa

El diccionario no cubre todas las convenciones de nomenclatura. No interpreta apartamentos, interiores ni todos los sufijos; cualquier uso real requiere validación adicional. La función conserva el texto original en memoria: sus resultados pueden contener información sensible cuando se utilicen datos reales y deben mantenerse fuera del repositorio.

La asignación de coordenadas y el cruce con unidades geográficas quedan para una siguiente entrega. Esa etapa requiere documentar proveedor, cobertura, sistema de referencia, distancias en metros, registros sin coincidencia y puntos sobre límites. No se publica todavía el código econométrico ni la tesis completa.

## Archivos

- `normalizar.py`: funciones reutilizables y demostración sintética.
- `test_normalizar.py`: pruebas de variantes, faltantes, trazabilidad y sustituciones.
- `.gitignore`: exclusiones preventivas de bases y resultados; no reemplaza la revisión de cada archivo que se publique.
