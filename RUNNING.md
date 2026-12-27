# Run the same benchmarks on both machines

Run the commands **on the computer hosting the model**. The runner connects to a local OpenAI-compatible server. It never starts a model, changes a running engine or connects to the other machine. Use Python 3.10+ and Git. The core suites have no Python package dependencies. Examples use a Bash shell. On Windows, use Python 3 and run each command on one line with `--machine dual-5060ti` instead of the Bash export.

## First run on the dual GPU machine

1. Clone the private repository using an account with access. For an existing clone, switch to the repository and run `git pull --ff-only`.

   ```bash
   git clone https://github.com/aboxfulloftide/strix-halo-benchmarks.git
   cd strix-halo-benchmarks
   export BENCH_MACHINE=dual-5060ti
   python3 -m unittest -v
   ```

2. In your normal engine, load **Qwen2.5 7B Instruct Q4_K_M** with a **4,096-token** context, thinking off, one parallel slot, and tool support enabled. Use the same GGUF as the Strix reference [I13 and A11](README.md#machine-comparison). Start with the small model to check compatibility before loading larger weights. You can use either or both GPUs. Use the GPU count actually selected by the engine.

   [Qwen2.5 7B Instruct GGUF](https://huggingface.co/bartowski/Qwen2.5-7B-Instruct-GGUF) · `Qwen2.5-7B-Instruct-Q4_K_M.gguf` · SHA-256 `65b8fcd92af6b4fefa935c625d1ac27ea29dcb6ee14589c55a8f115ceaaa1423`.

   If you already have a CUDA build of llama.cpp, this is an example launch in a separate terminal. Set `MODEL` to the GGUF file on that machine. Confirm the split in the startup log and check both devices with `nvidia-smi`. Equal layer splitting is an example for two cards with similar available memory. Adjust it to fit. System RAM is separate from GPU memory.

   ```bash
   llama-server -m "$MODEL" --host 127.0.0.1 --port 8080 --alias q7 \
     -c 4096 -np 1 -ngl 99 --split-mode layer --tensor-split 1,1 \
     --jinja --reasoning off
   ```

3. In the repository terminal, verify the API, then run the exact five skills and speed test from I13. Follow with the guided 20-repeat tool test from A11. These commands assume both GPUs are used. Set `--gpus 1` for a single card. Replace `llama-cuda` if using another engine. Append `--version` followed by your actual build label for more precise reporting.

   ```bash
   python3 bench.py --list
   python3 bench.py --machine dual-5060ti --suite v3 --engine llama-cuda \
     --weights Qwen2.5-7B-Instruct-Q4_K_M --context 4096 --gpus 2
   python3 bench.py --machine dual-5060ti --suite guided --repeats 20 \
     --engine llama-cuda --weights Qwen2.5-7B-Instruct-Q4_K_M --context 4096 --gpus 2
   python3 compare.py
   python3 render.py
   ```

   The runner defaults to port 8080 and selects the only model returned by the server. Otherwise add `--port NUMBER` and `--model API_ID`. Use the ID from `--list`. A local server requiring authentication can read a bearer key through the runner's `BENCH_API_KEY` environment variable. Set it only for the intended service. Do not put keys in files or Git. The server must support nonstreaming chat completions, report completion token usage and support function calls for tool suites.

4. Inspect the new JSON and README. Each invocation creates a new file under `results/dual-5060ti/` or `results/strix-halo/`. Filenames contain the machine, UTC start time and random suffix. The same machine ID is embedded in the file. No copying or editing historical CSVs is needed.

   ```bash
   git status --short
   git add results/dual-5060ti README.md
   git diff --cached
   git commit -m "Record dual RTX 5060 Ti benchmarks"
   git push
   ```

   Pull the updated branch on the other computer. If two machines publish concurrently, keep both sets of JSON and rerender README.md after incorporating both histories. The runner does not push automatically.

## Strix Halo

Set `export BENCH_MACHINE=strix-halo`. Use the **same context and weights** and the actual engine and GPU count. For example, with the corresponding 4K profile already loaded:

```bash
python3 bench.py --machine strix-halo --suite v3 --engine llama-vulkan \
  --weights Qwen2.5-7B-Instruct-Q4_K_M --context 4096 --gpus 1
python3 render.py
```

The current dashboard may default to a larger context. If it uses 16K, record `--context 16384` on both machines for a new matched pair. Do not label a 16K run as 4K. The machine ID is required via flag or environment on each host. The runner checks for obvious mismatches using local GPU names or the Linux CPU description when available. If detection is unavailable the declared ID is authoritative. A remote tunnel, reverse proxy or agent routed to a third machine can defeat hardware detection. Confirm the inference host.

## Larger comparison

Use [Qwen4 35B A3B UD-Q4_K_XL](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF), both shards, when memory allows. The historical 4K runs used one slot. Gufo had speculation and thinking disabled. Compare I14–I16 and A12–A14 with the following commands after loading that model. Check actual offloading and GPU participation in the engine. Some combinations may require CPU offload. Use a distinct engine label such as `llama-cuda-offload` to distinguish that configuration.

```bash
export BENCH_MACHINE=dual-5060ti
python3 bench.py --engine llama-cuda --weights Qwen4-35B-A3B-UD-Q4_K_XL --context 4096 --gpus 2 --suite v3
python3 bench.py --engine llama-cuda --weights Qwen4-35B-A3B-UD-Q4_K_XL --context 4096 --gpus 2 --suite agent
python3 render.py
```

## Suites and special requirements

The default `core` combines v3 with one guided pass. Run separate v3 and guided commands for direct archive grouping. The versioned tests share the [original synthetic test inputs](cases.json). The three number-list requests in v1–v5 and five in v6 use a 128-token cap. Speed includes request overhead and any reported reasoning tokens.

| Suite | What runs |
|---|---|
| v1 / v2 | Three basic checks and speed. v2 requests low reasoning effort. |
| v3 / v4 / v5 | Five coding and Linux checks and speed. v4 uses low effort and 512 answer tokens. v5 allows 1,024. |
| v6 / dealign-agent | dealign sampling with five skills and speed, or the baseline tool test. |
| early-agent / agent / guided | Seven mock scenarios. The first two historical rows used case-sensitive arguments and an earlier timeout rule. Guided instructions handle missing locations and untrusted data. Use `--repeats 20` for 140 cases. |
| nano | Five skills, two capped speed requests, three benign text checks, seven guided tool scenarios. |
| coding | Two generated Python functions with 100 fixture inputs each. Requires explicit `--allow-sandboxed-code`, Linux, bubblewrap, a compatible /usr layout and user namespaces. Only run in an isolated test environment. The runner never falls back to unsandboxed execution. A null score indicates a failed or unscorable function. |
| synthetic | Local llama-bench PP512 and TG128 with three repeats. Stop competing servers first. Supply `--gguf "$MODEL"` instead of `--context` and optionally `--bench-bin`. Uses the build's own device defaults and requests 99 GPU layers. |
| search | Optional live Ubuntu URL lookup through `--harness opencode` or `--harness pi`. The CLI must already point at this model with a search tool. Run only in a trusted disposable workspace. This can use paid services. URL matching alone cannot verify which provider ran. Provider latency, pilot CLI timing and GPU sensor traces are historical only. |

For the retained Nano model, use the following with a running Maya server and its compatible drafting file. Use `--ablate on` or `--ablate off` only with a loaded refusal direction. Omit the option on engines without it. Use `--effort-field template` for the llama.cpp Nano runs, or `--effort omit` for a server that does not accept the parameter. The recommended request sets temperature 1.0, top-p 1.0 and min-p 0.005. Use `--sampling greedy` for the earlier temperature-zero baseline. These options apply to nano and coding.

```bash
python3 bench.py --machine strix-halo --engine maya --version 1.2.42 \
  --weights Nano-95B-UD-Q4_K_XL --context 32768 --gpus 1 --suite nano --ablate on
```

## Reading and sharing results

- Use identical public weight labels, quantization, token limits, prompts, chat template, cache state, reasoning, drafting and workload across hosts where possible. One idle host per run. Run three or more times before drawing conclusions.
- The report groups by protocol, case fingerprint, suite, weights, context, repeat count and explicit sampling overrides. Within a group it separates machines, engines, versions and GPUs used. Settings outside the API, actual weights and GPU placement cannot be verified by a model alias. Use different weights labels if the underlying artifacts or adapters differ.
- The fixed CSV archive and portable run files use the same machine IDs. Eight historical references have matching conditions recorded for automatic comparison. The rest remain in the historical tables. Only submitted results are shown. The report never estimates the second machine's scores.
- Public labels are saved exactly as entered. Never use personal or network identifiers. API model IDs, API keys, paths, responses and generated code are omitted from new result files. Review every diff. Keep the archive and software under version control, and keep private configuration outside the repository.

## Repeating the Gufo 256K comparison

Use Gufo 0.44.0 or 0.45.0 with the first Qwen4 35B UD-Q4_K_XL shard in `MODEL` and the Q4_K_M DFlash2 GGUF in `DRAFT`. Use loopback on the inference machine and one session.

```bash
gufo serve llm --model "$MODEL" --served-model-name q4 --host 127.0.0.1 --port 8080 \
  --context 262144 --think off --speculative dflash2 --dflash-model "$DRAFT"
```

In a second terminal run the two suites. The second command executes generated Python in the isolated Linux test fixture.

```bash
opts=(--machine strix-halo --weights Qwen4-35B-UD-Q4_K_XL --gpus 1 --context 262144 --engine gufo-dflash2 --version 0.45.0)
python3 bench.py "${opts[@]}" --suite core
python3 bench.py "${opts[@]}" --suite coding --sampling greedy --effort omit --allow-sandboxed-code
```

For embedded MTP replace the speculative and draft options with `--speculative mtp`. For the baseline use `--speculative off`. Change the engine label and version to match. Stop the current server before each switch.

For Nano set MODEL to the first NemoChonk Nano Preview UD-Q4_K_XL shard and DRAFT to the corresponding Q8_0 MTP file. Use the following launch and then run the benchmark in a second terminal.

```bash
gufo serve llm --model "$MODEL" --served-model-name nemo --host 127.0.0.1 --port 8080 \
  --context 262144 --think off --speculative mtp --mtp-model "$DRAFT" \
  --stream-experts=false --temperature 1.0 --top-p 1.0 --min-p 0.005
```

```bash
python3 bench.py --machine strix-halo --weights NemoChonk-Nano-95B-UD-Q4_K_XL \
  --context 262144 --engine gufo-resident-mtp --version dev-696492c --gpus 1 --suite nano
```

Check startup logs for streamed experts and use the actual engine label and build. On 0.45.0 the log showed disk streaming even when explicitly disabled. The Nano baseline omitted both draft and streaming options and used `--speculative off`. Hermes was a separate integration check with a mock tool, independent of the portable benchmark suites.
