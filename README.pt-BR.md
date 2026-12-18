# ARA 1638 · Atlas do Registro Fóssil

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Cada camada é uma página; cada fóssil, uma frase.

## O que faz

Um atlas de fósseis e eras geológicas: a partir de idade, profundidade de soterramento, completude e taxa de sedimentação, estima pontuação de preservação, tempo de soterramento, incerteza de datação e onde o espécime se situa no éon Fanerozoico.

Interface: strata fossil layers · acento `#fbbf24` · Python · trilíngue EN/PT/ES (inglês padrão, seletor + preferência salva).

## Demo (determinística, offline)

Entrada: `age_mya=150`, `depth_m=25`, `completeness_pct=68`, `sediment_mm_year=0.4`

| | |
|---|---|
| Pontuação de preservação | 52.6 |
| Tempo de soterramento (ka) | 62.5 |
| Incerteza de datação (Ma) | 3 |
| Posição no Fanerozoico (%) | 27.7264 |
| Densidade fóssil aprox. | 2.2667 |

## Print

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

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

## Testes

`make check` roda a suíte completa (incluindo checagens trilíngues), regenera o gráfico e faz diff, e roda a demo e o comando principal no exemplo.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:16380`, sem rede externa, sem CDN, sem telemetria, zero dependências (só biblioteca padrão).

## Limites honestos

Ferramenta educacional com as simplificações declaradas na interface. Não substitui professor, manual de laboratório nem julgamento profissional. Índices para ensino, não datação: idades reais vêm de métodos radiométricos e estratigrafia interpretados por especialistas.

## Licença

MIT © 2026 allyxzs
