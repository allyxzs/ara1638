# ARA 1638 · Fossil Record Atlas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Every layer is a page; every fossil, a sentence.

## What it does

An atlas of fossils and geological eras: from age, burial depth, completeness and sedimentation rate it estimates preservation score, burial time, dating uncertainty and where the specimen sits inside the Phanerozoic eon.

Interface: strata fossil layers · accent `#fbbf24` · Python · trilingual EN/PT/ES (English default, selector + saved preference).

## Demo (deterministic, offline)

Input: `age_mya=150`, `depth_m=25`, `completeness_pct=68`, `sediment_mm_year=0.4`

| | |
|---|---|
| Preservation score | 52.6 |
| Burial time (kyr) | 62.5 |
| Dating uncertainty (Myr) | 3 |
| Position in Phanerozoic (%) | 27.7264 |
| Fossil-density proxy | 2.2667 |

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run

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

## Tests

`make check` runs the full test suite (including trilingual checks), regenerates the chart and diffs it, and runs the demo and the main command on the example.

## Privacy

Local and private: the server binds only to `127.0.0.1:16380`, no external network, no CDN, no telemetry, zero dependencies (standard library only).

## Honest limits

Educational tool with the simplifications stated in the interface. It does not replace a teacher, laboratory manual or professional judgement. Indices for teaching, not dating: real ages come from radiometric methods and stratigraphy interpreted by specialists.

## License

MIT © 2026 allyxzs
