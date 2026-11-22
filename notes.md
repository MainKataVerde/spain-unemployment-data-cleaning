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
| 7 | Los códigos pierden el cero inicial (Almería sale `4` en vez de `04`) | `raw_df["Codigo Provincia"]` es `int64` | En curso: leerlos como texto con `dtype=` |

## Por comprobar

- [ ] `Codigo Municipio`: ¿sale `4001` en vez de `04001`?
- [ ] Fechas: `Código mes` y `mes`, ¿alguna es de tipo fecha?
- [ ] Nulos: `raw_df.isna().sum()`
- [ ] Filas duplicadas: `raw_df.duplicated().sum()`
- [ ] ¿Algún municipio aparece dos veces en el mismo mes?

## Lo que he aprendido

- Pandas cuenta desde 0, como Java. `header=1` es la segunda línea del fichero.
- El encoding tiene que coincidir con cómo se guardó el fichero.
- Un código (provincia, municipio, código postal) no es un número aunque tenga cifras: no tiene sentido sumarlo, así que se guarda como texto.
