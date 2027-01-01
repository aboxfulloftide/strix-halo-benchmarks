# Maintaining the two-machine benchmark report

Both machines use the same repository and run `python3 render.py` from its root. The renderer reads the committed files for both hosts. It works offline and does not start a model.

## What changed

The old README mixed recommendations, benchmark tables and individual run groups. The [overview](README.md#benchmark-overview) now starts with one table per host, sorted by model, engine and GPU count. The complete results are available from the links below it. Existing run IDs, paths, CSV schemas and benchmark commands are unchanged.

| File | Purpose |
|---|---|
| [README.md](README.md) | Generated overview, recommendations, prompt sizes, CPU estimates and portable speed runs |
| [reports/comparison.md](reports/comparison.md) | Generated comparisons by protocol, settings, context, build and GPU count, with links to individual runs |
| [reports/strix.md](reports/strix.md) | Generated Strix archive with inference, coding, agent, Nano, vision and search tests |
| [reports/workloads.md](reports/workloads.md) | Generated Gufo, Hermes, long-context, refusal, ARTEX and research results |
| [data/use-cases.csv](data/use-cases.csv) | Editable local observations keyed by host, model, engine and GPU count |
| [recommendations.md](recommendations.md) | Editable recommendations and supporting evidence |
| [overview.py](overview.py) | Profile labels, historical aliases, rate selection and automatic workload notes |
| [render.py](render.py) | Generates all four Markdown reports. Edit the source text here for changes to the detailed reports. |
| [compare.py](compare.py) | Validates run identities and groups comparable records. Run `python3 compare.py` for the comparison alone. |

The previous README anchors for machine comparison and likely matches now live in [comparison.md](reports/comparison.md). The historical inference and agent anchors moved to [strix.md](reports/strix.md). The prompt processing and recommendation anchors remain in the README.

## Add a run on the dual RTX 5060 Ti machine

Start with a clean checkout and pull the latest changes. Use [RUNNING.md](RUNNING.md) for the engine setup and workload suites. The example below assumes a CUDA build of llama-bench, a stopped server and `MODEL` set to the Qwen2.5 7B Instruct Q4_K_M GGUF. Set `BUILD` to the actual build label and `GPUS` to the number of cards used. Run each command separately.

```bash
git pull --ff-only
export BENCH_MACHINE=dual-5060ti
python3 bench.py --suite synthetic --weights Qwen2.5-7B-Instruct-Q4_K_M \
  --engine llama-cuda --version "$BUILD" --gpus "$GPUS" --gguf "$MODEL"
python3 bench.py --suite pp --weights Qwen2.5-7B-Instruct-Q4_K_M \
  --engine llama-cuda --version "$BUILD" --gpus "$GPUS" --gguf "$MODEL" \
  --prompt-tokens 65536 262144
python3 render.py
python3 -m unittest -v
git status --short
```

Each invocation creates a new JSON file under [results/dual-5060ti](results/dual-5060ti/). The Strix host uses `BENCH_MACHINE=strix-halo` and [results/strix-halo](results/strix-halo/). Leave prior files in place. The renderer discovers both folders automatically. For a new portable run there is no CSV import step.

Use the same public weight label for identical weights. Give different quantizations, adapters and merged models separate labels. Use the engine label to distinguish layer split, tensor split, offload, draft mode and cache settings. For example, `llama-cuda` and `llama-cuda-tensor` get separate rows. Record the actual build with `--version`. The synthetic suite uses llama-bench device defaults. Check the actual GPU placement before labeling the result.

## How the overview selects measurements

- **PP512 and TP128** come from the short synthetic test. TP128 is the runner's `tg128` field. The archived matrix also includes engine and API timings. Check [timing methods](data/throughput.csv) before comparing them.
- **PP4K, PP64K and PP256K** measure 4,096, 65,536 and 262,144 input tokens. Other sizes appear under [prompt processing](README.md#prompt-processing). A dash means the overview has no measurement for that size. Failed sizes and samples stay in the JSON.
- **HTTP** is the short server decode speed including request overhead. It has a separate column because generation lengths and timing methods vary. A configured context window alone supplies no PP measurement.
- The overview starts with the last applicable [inference](data/inference.csv) and [agent](data/agents.csv) rows, then uses the [throughput matrix](data/throughput.csv) for available PP and TP values. Portable runs take precedence for each measured value in UTC filename order. Missing values leave earlier measurements intact. A row may combine tests from different builds or windows. Use the detailed comparison for matched settings and repeat medians.
- The local note comes from [use-cases.csv](data/use-cases.csv) when present. Otherwise the renderer shows up to two workload observations. Review handwritten notes after retesting.

## Add or revise a local note

Copy the machine, model, engine and GPU count from the overview. Edit the matching row in `data/use-cases.csv` or append one row for a new profile. Use a short observation with a workload and a measured outcome. Quote CSV fields containing commas. Duplicate or unmatched keys stop rendering. For a new model, the original JSON weight label works without an alias. Only add aliases in `overview.py` when the historical names refer to the same configuration.

For example, the existing single-card Gemma row records the guided tool result. Edit that row in place if a new test changes the recommendation.

```csv
dual-5060ti,gemma-4-26B-A4B-it-UD-IQ4_XS,llama-cuda-mtp,1,Fast tools on one card · 120/140 guided answers in 0.21 s to first response
```

## Publish changes

Review the new JSON for public metrics and settings only. Keep model paths, prompts, responses, logs, private identifiers and credentials out of the repository. Stage the new runs and the regenerated reports. Include `data/use-cases.csv` or `recommendations.md` if edited.

```bash
git add results/dual-5060ti README.md reports/
git diff --cached --check
git diff --cached
git commit -m "Update dual RTX 5060 Ti benchmarks"
git push
```

If both hosts publish at once, fetch the other commit and keep both sets of run files and any hand-edited notes. Resolve generated report conflicts by running `python3 render.py` on the combined sources, then stage all four generated files and finish the merge or rebase. Run the tests again before pushing. Pull the resulting branch on the other host.
