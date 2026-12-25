# Notas de exploración: paro por municipios 2025 (SEPE)

Problemas que he encontrado explorando `data/raw/paro_por_municipios_2025.csv`.
Servirán para escribir la limpieza (paso 2), los tests (paso 3) y el README (paso 6).

## Problemas encontrados

| # | Problema | Cómo lo vi | Estado |
|---|---|---|---|
| 1 | Codificación Latin-1, no UTF-8 | Encontrado el 15-11 | Resuelto con `encoding="latin-1"` |
| 2 | El separador es `;`, no `,` | Encontrado el 15-11 | Resuelto con `sep=";"` |
| 3 | La primera línea es un título; la cabecera real está en el índice 1 | Columnas `Unnamed` y nombres reales en la fila 0 | Resuelto con `header=1` |
| 4 | Los nombres de columna tienen espacios sobrantes (`" Municipio"`, `"Código mes "`) | `raw_df["Municipio"]` da `KeyError` | Pendiente |
| 5 | Los nombres de columna son inconsistentes: `Código` con tilde y `Codigo` sin ella | Comparando `Código de CA` con `Codigo Provincia` | Pendiente |
| 6 | Valores enmascarados como `<5`, por eso las 12 columnas de paro se leen como texto | `head()` e `info()` | Pendiente |
| 7 | Los códigos pierden el cero inicial si se leen como número (`04001` pasa a `4001`). `Codigo Provincia` ya viene sin cero en el CSV (`4`, no `04`) | `dtypes` y `head()` con `dtype=str`; comparando con la línea 3 del CSV | Municipio resuelto con `dtype=str`. Provincia pendiente: `str` conserva lo que hay, no añade ceros |
| 8 | Un `dtype=` con un nombre de columna que no existe no da error: Pandas lo ignora sin avisar | `dtype={"zip_code": str}` dejaba `Codigo Municipio` como `int64` | Resuelto con `dtype={"Codigo Municipio": str}` |

## Por comprobar

- [x] `Codigo Municipio`: como `int64` sale `4001`; como `str` sale `04001` (25-12)
- [ ] Fechas: `Código mes` y `mes`, ¿alguna es de tipo fecha?
- [ ] Nulos: `raw_df.isna().sum()`
- [ ] Filas duplicadas: `raw_df.duplicated().sum()`
- [ ] ¿Algún municipio aparece dos veces en el mismo mes?

## Lo que he aprendido

- Pandas cuenta desde 0, como Java. `header=1` es la segunda línea del fichero.
- El encoding tiene que coincidir con cómo se guardó el fichero.
- Un código (provincia, municipio, código postal) no es un número aunque tenga cifras: no tiene sentido sumarlo, así que se guarda como texto.
- Si en `dtype=` pongo un nombre de columna que no existe (`zip_code`), Pandas no da error: lo ignora sin avisar. En Java no me dejaría ni ejecutar. Hay que copiar el nombre exacto, con mayúsculas y espacios.
- `dtype=str` deja lo que estaba: no añade ceros. `Codigo Municipio` viene como `04001` y se conserva, pero `Codigo Provincia` viene como `4` en el fichero y sigue siendo `4`.
- Los dos primeros dígitos del código de municipio son la provincia (`04001`: provincia `04`, municipio `001`).
- Para tener la provincia con dos cifras hay dos formas: sacar los dos primeros dígitos del código de municipio, o añadir un 0 delante si solo tiene un dígito.
- Para ver solo algunas columnas: `raw_df[["Codigo Provincia", "Codigo Municipio"]]`, como un `SELECT` de SQL. Con un corchete sale una columna; con dos, una tabla.
