# Setup dei benchmark

Script e versioni comuni per eseguire gli stessi test su modelli Ollama diversi, su Linux e macOS.

| Nome | Benchmark | Problemi | Formato |
|---|---|---|---|
| `evalplus` | [HumanEval+](https://github.com/evalplus/evalplus) | 164 | funzione singola |
| `code2bench` | [Code2Bench-2509](https://github.com/Code2Bench/Code2Bench), Python senza dipendenze | 177 | funzione singola |
| `livecodebench` | [LiveCodeBench](https://github.com/LiveCodeBench/LiveCodeBench), versioni v5 e v6 | 342 | 125 LeetCode (funzione), 217 AtCoder (programma completo) |

## Uso

Servono Python 3, `git`, [`uv`](https://docs.astral.sh/uv/) e Ollama avviato.

1. Impostare il contesto di Ollama a 8192 (vedi sotto).
2. Preparare i benchmark, una volta sola:

   ```bash
   python3 setup/prepare.py
   ```

3. Scaricare il modello ed eseguire i test:

   ```bash
   ollama pull <modello>
   python3 setup/run.py evalplus --model <modello>
   python3 setup/run.py code2bench --model <modello>
   python3 setup/run.py livecodebench --model <modello>
   ```

`<modello>` è il nome mostrato da `ollama list`. Non serve registrarlo da nessuna parte.

I valori predefiniti sono i [parametri comuni](#parametri-comuni). Le opzioni di ogni benchmark si vedono con `--help`, per esempio `python3 setup/run.py livecodebench --help`. Code2Bench accetta solo `--model` e `--no-thinking`.

Per una prova veloce di LiveCodeBench su 15 problemi: `python3 setup/run.py livecodebench --model <modello> --debug`. La prova scrive negli stessi file della run completa, che poi la sovrascrive.

Per eseguire solo alcune difficoltà di LiveCodeBench: `python3 setup/run.py livecodebench --model <modello> --difficulty easy medium`. I risultati finiscono in file separati (`..._easy-medium*.json`) e non toccano quelli della run completa, che riporta comunque la difficoltà di ogni problema in `*_eval_all.json`.

Se LiveCodeBench si interrompe durante la valutazione, dopo aver salvato le risposte, rilanciare lo stesso comando con `--continue-existing`: valuta le risposte già salvate. Senza questa opzione vengono rigenerate e sovrascritte.

Chi ha preparato LiveCodeBench prima di una modifica alla patch deve mettere al sicuro la cartella `output/`, eliminare `.bench/livecodebench` e rilanciare `python3 setup/prepare.py livecodebench`.

Se `prepare.py` si interrompe, eliminare la cartella `.bench/<nome>` e rilanciarlo.

> **Attenzione:** i benchmark eseguono sul computer il codice scritto dal modello, senza una vera sandbox.

## Ollama
### Server
Gli script usano il server Ollama su `localhost:11434`. Per usarne un altro, impostare la variabile d'ambiente `OLLAMA_HOST` nel formato `host:porta`:

```bash
OLLAMA_HOST=<host>:11434 python3 setup/run.py evalplus --model <modello>
```

Il modello deve essere presente su quel server, e il contesto di Code2Bench e LiveCodeBench va configurato lì (vedi sotto). Il codice scritto dal modello viene comunque eseguito sul computer che lancia lo script.

### Contesto
Ollama sceglie il contesto predefinito in base alla memoria della GPU, quindi può cambiare da un computer all'altro. EvalPlus lo imposta da solo; per gli altri due va configurato nel server.

- **Linux (systemd):** `sudo systemctl edit ollama`, aggiungere le righe seguenti, poi `sudo systemctl restart ollama`.

  ```ini
  [Service]
  Environment="OLLAMA_CONTEXT_LENGTH=8192"
  ```

- **macOS (app):** `launchctl setenv OLLAMA_CONTEXT_LENGTH 8192`, poi riavviare Ollama. Va ripetuto dopo ogni riavvio del computer.

Le run Code2Bench e LiveCodeBench di Qwen2.5-Coder 1.5B e 7B del 2026-12-27 sono state fatte con contesto 4096, senza troncamenti: in LiveCodeBench il caso più lungo, tra prompt e risposta, è di circa 2.300 token, e in Code2Bench i testi sono ancora più corti.

Alla fine di ogni run lo script mostra `ollama ps`: la colonna `CONTEXT` deve indicare 8192.

## Parametri comuni

| Parametro | Valore |
|---|---|
| Temperatura | 0 |
| Tentativi per problema | 1 |
| Contesto | 8192 |
| Token massimi per risposta | EvalPlus: nessun limite; Code2Bench: 4096; LiveCodeBench: 2000 |

I modelli che "ragionano" prima di rispondere possono esaurire i token prima di scrivere il codice: aggiungere `--no-thinking`, disponibile per tutti i benchmark, oppure usare una variante senza ragionamento, come `qwen3-30b-a3b-nothink`.

```bash
python3 setup/run.py evalplus --model <modello> --no-thinking
```

Con `--no-thinking` EvalPlus salva i risultati in `evalplus_results_no_thinking/`, perché altrimenti riuserebbe le risposte già generate con il ragionamento. LiveCodeBench e Code2Bench usano invece la stessa cartella: mettere al sicuro i risultati precedenti dello stesso modello prima di rilanciarli.

LiveCodeBench usa di norma 10 tentativi a temperatura 0,2: i nostri punteggi non sono direttamente confrontabili con la classifica ufficiale.

## Dove sono i risultati

Tutto ciò che viene scaricato o generato sta in `.bench/`, che è esclusa da git.

| Benchmark | Cartella in `.bench/` | Punteggio |
|---|---|---|
| `evalplus` | `evalplus/evalplus_results/humaneval/` (`evalplus_results_no_thinking/` con `--no-thinking`) | `pass_at_k` in `*.eval_results.json` |
| `code2bench` | `code2bench/benchmark/Python/<modello>/` | `Success Rate` in `statistics.json`, ultimo elemento della lista |
| `livecodebench` | `livecodebench/output/<modello>/` | `pass@1` in `*_eval.json` |

Per pubblicare una run, copiare i file in `<benchmark>_<modello>_<variante>/` come descritto nel [README principale](../README.md#aggiungere-una-nuova-esecuzione).

In LiveCodeBench, i problemi a funzione singola sono quelli con `starter_code` non vuoto in `*_eval_all.json`.

## Modifiche ai repo ufficiali

I repo vengono scaricati al commit indicato in `prepare.py` e modificati con le patch di questa cartella.

**`livecodebench.patch`**:
- accetta qualsiasi modello quando si usa un server compatibile con OpenAI, come Ollama;
- limita a 4 GB la memoria di ogni soluzione, che se li supera conta come fallita: senza limite, una sola soluzione può esaurire la RAM e interrompere la valutazione;
- aggiunge l'opzione `--difficulty`.

**`code2bench.patch`**:
- esegue i problemi Python (lo script originale parte sempre in TypeScript) usando il server indicato;
- corregge un import mancante che impediva l'avvio;
- interrompe la run se Ollama non risponde, invece di contare gli errori come risposte sbagliate;
- conta come fallito un problema senza casi di test, invece che come superato;
- salva codice e statistiche di ogni modello in una cartella separata.

### Casi di test di Code2Bench

Il repo ufficiale contiene i generatori dei casi di test, ma non i casi. Quelli in `code2bench_tests.tar.gz` sono stati generati una volta sola (`--hypothesis-seed=0`, Hypothesis 6.168.5, Python 3.10), così tutti usano gli stessi. **Non vanno rigenerati**: i punteggi non sarebbero più confrontabili.

Dei 217 problemi originali, 40 sono esclusi (`code2bench_excluded.txt`) perché nemmeno la soluzione di riferimento supera i test. Quasi sempre la causa è il salvataggio in JSON, che trasforma le tuple in liste. Per questo i punteggi non sono direttamente confrontabili con quelli del paper, calcolati su 217 problemi.

Code2Bench è distribuito con licenza Apache 2.0.
