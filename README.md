# Risultati

Raccolta dei risultati di valutazione di modelli di generazione di codice. Ogni esecuzione (benchmark + modello + configurazione) sta in una cartella separata.

## Esecuzioni

| Cartella | Benchmark | Modello | Backend | Temp. | Data | pass@1 `base` | pass@1 `plus` |
|---|---|---|---|---|---|---|---|
| `humaneval+_qwen3_30B_A3B_no_think/` | HumanEval+ | `qwen3-30b-a3b-nothink` | Ollama | 0.0 | 2026-12-26 | 91,5% (150/164) | 87,2% (143/164) |
| `humaneval+_qwen2.5_coder_1.5B_instruct_q8_0/` | HumanEval+ | `qwen2.5-coder-1.5b-instruct:q8_0` | Ollama | 0.0 | 2026-12-27 | 66,5% (109/164) | 58,5% (96/164) |

## Struttura del repo

```
results/
├── README.md
└── <benchmark>_<modello>_<variante>/
    ├── <modello>_<backend>_temp_<t>.raw.jsonl
    ├── <modello>_<backend>_temp_<t>.jsonl
    └── <modello>_<backend>_temp_<t>.eval_results.json
```

Esempio di nome cartella: `humaneval+_qwen3_30B_A3B_no_think` (benchmark `humaneval+`, modello `qwen3_30B_A3B`, variante `no_think`).

## File di un'esecuzione EvalPlus

I tre file corrispondono alle tre fasi: generazione grezza, codice ripulito, valutazione.

| File | Contenuto |
|---|---|
| `.raw.jsonl` | L'output del modello così come è uscito |
| `.jsonl` | Il solo codice estratto da quell'output |
| `.eval_results.json` | L'esito dei test su quel codice |

- **`.raw.jsonl`**: una riga per problema, con i campi `task_id` (es. `HumanEval/0`) e `solution`. Qui `solution` è la risposta grezza, compresi i blocchi markdown e l'eventuale testo attorno al codice.
- **`.jsonl`**: stessa struttura, ma `solution` è "sanificata": resta solo il codice Python, che è la versione testata.
- **`.eval_results.json`**: un unico oggetto JSON con:
  - `date`: data della valutazione
  - `hash`: identificativo di controllo
  - `eval`: per ogni problema, il codice testato, `base_status` e `plus_status` (pass/fail) e gli input dei test falliti (`base_fail_tests`, `plus_fail_tests`)
  - `pass_at_k`: il punteggio complessivo

## Metriche

- **`base`**: i test originali del benchmark.
- **`plus`**: i test estesi di EvalPlus, molto più numerosi.
- **pass@1**: quota di problemi risolti con un solo tentativo.

Se `plus` è più basso di `base`, alcune soluzioni passano i test originali ma falliscono sui casi limite aggiunti da EvalPlus.

## Aggiungere una nuova esecuzione

1. Creare una cartella `<benchmark>_<modello>_<variante>/`.
2. Copiarci i file prodotti da EvalPlus, senza rinominarli.
3. Aggiungere una riga alla tabella [Esecuzioni](#esecuzioni), con i punteggi presi da `pass_at_k`.

Confrontare direttamente solo i punteggi ottenuti sullo stesso benchmark.
