# ARA 1638 · Atlas del Registro Fósil

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Cada capa es una página; cada fósil, una frase.

## Qué hace

Un atlas de fósiles y eras geológicas: desde edad, profundidad de enterramiento, completitud y tasa de sedimentación, estima puntuación de preservación, tiempo de enterramiento, incertidumbre de datación y dónde se sitúa el espécimen en el eón Fanerozoico.

Interfaz: strata fossil layers · acento `#fbbf24` · Python · trilingüe EN/PT/ES (inglés por defecto, selector + preferencia guardada).

## Demo (determinista, sin conexión)

Entrada: `age_mya=150`, `depth_m=25`, `completeness_pct=68`, `sediment_mm_year=0.4`

| | |
|---|---|
| Puntuación de preservación | 52.6 |
| Tiempo de enterramiento (ka) | 62.5 |
| Incertidumbre de datación (Ma) | 3 |
| Posición en el Fanerozoico (%) | 27.7264 |
| Densidad fósil aprox. | 2.2667 |

## Captura

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

```sh
./bin/ara1638 demo
./bin/ara1638 explore exemplo/entrada.json
./bin/ara1638 grafico assets/grafico.svg
./bin/ara1638 serve   # http://127.0.0.1:16380
./bin/ara1638 --version
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1638","porta":16380}`
- `GET /api/demo`
- `POST /api/explore` with a JSON body like `exemplo/entrada.json`

## Pruebas

`make check` ejecuta la suite completa (incluidas comprobaciones trilingües), regenera el gráfico y lo compara, y ejecuta la demo y el comando principal en el ejemplo.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:16380`, sin red externa, sin CDN, sin telemetría, cero dependencias (solo biblioteca estándar).

## Límites honestos

Herramienta educativa con las simplificaciones declaradas en la interfaz. No sustituye a un profesor, manual de laboratorio ni juicio profesional. Índices para enseñar, no datación: las edades reales vienen de métodos radiométricos y estratigrafía interpretados por especialistas.

## Licencia

MIT © 2026 allyxzs
