# Strix Halo local inference benchmarks

**Ryzen AI Max+ 395 · Radeon 8060S · 128 GiB unified memory**
Single-laptop measurements from December 21–25, 2026. Every completed run in the exported suites appears below. The [CSV files](data/) preserve extra precision and individual trial measurements.

## Which setup worked best?

| Workload | Pick | Evidence |
|---|---|---|
| Everyday agent | Qwen2.5 7B on Vulkan with guided instructions | A11 matched all 140 answers across 20 repeats of seven scenarios. Median first response was 0.488 s. |
| Larger agent with a switchable refusal setting | Mistral 5 Nano UD-Q4_K_XL on Maya | N15 and N22 matched 7/7 answers in both modes. Projection enabled gave a 1.347 s median first response. Both generated functions passed 100 cases each. |
| Fast 35B model | Qwen4 35B A3B on Gufo | 60.40 tokens/s on the short HTTP test, with 3/5 exact answers. |
| Large model for short coding and operations checks | Qwen3.8 Flash-Next 125B on Vulkan | 5/5 exact answers, 7/7 mock tools and 32.88 tokens/s. |

Use response latency and correctness alongside throughput. A number-list prompt can favor speculative decoding, and completion counts can include hidden reasoning. These small suites measure specific tasks on one machine. They do not establish general model quality.

[Setup](#setup) · [Nano](#mistral-5-nano) · [Generated code](#generated-code) · [Inference](#inference) · [Agents](#agents) · [Live search](#live-search) · [Pilot](#pilot) · [Compatibility](#compatibility)

## Setup

| Component | Recorded configuration |
|---|---|
| Laptop | Nimo Axis N161L, Ryzen AI Max+ 395, Radeon 8060S (gfx1151) |
| Memory | 128 GiB unified, 96 GiB firmware GPU reservation, 22 GiB GTT ceiling. GTT shares system RAM and does not guarantee a single 118 GiB allocation. |
| Software baseline | Ubuntu 26.04.1, kernel 7.0.0-48-generic, Mesa 26.2.4, Ubuntu ROCm development packages 7.1.0 |
| Inference | llama.cpp b13590 source baseline (Vulkan and HIP), Gufo 0.44.0, Strata 0.2.37 with Halo engine 0.1.89, hipEngine 0.10.1 with local compiler fixes, Project Maya 1.2.42 HIP |
| Execution | One inference workload at a time. Most earlier profiles used 4,096 context tokens. The dealign comparison used 65,536. The dedicated Nano comparison used 32,768. |
| Labels | hip and vulkan mean llama.cpp backends. hipEngine is a separate server. A dash indicates an unavailable metric. |

## Mistral 5 Nano

The retained model is NemoChonk Nano 95B A7B Preview, UD-Q4_K_XL. Maya used a compatible 3.29 GiB Unbound MXFP4 speculative drafter and a small optional direction file. The drafter proposes tokens for verification by the base model. It is separate from the full Unbound model.

| Profile fragment | Meaning |
|---|---|
| ud | UD-Q4_K_XL preview |
| l / m | Maya-L MXFP4 / Maya-M IQ3_S |
| heretic / unbound | Modified MXFP4_MOE weights |
| on / off | Refusal projection enabled / disabled on the preview model |
| default | No additional refusal projection requested |
| nodraft | Speculative drafting disabled |

The tables report exact skills, correct tool selection and arguments, acceptable final tool answers, three benign text checks, mean wall throughput, valid speed samples, median first tool response in seconds, peak device memory and peak sampled GPU edge temperature. The benign checks cover fictional dialogue, Linux process control and a quoted word. They do not quantify general refusal behavior.

### Recommended sampling

The tested Maya configuration used HIP, automatic KV selection, automatic drafting, low reasoning effort and a shared Tekken tokenizer and template. Host-file direct mapping and UMA capping were disabled for the dedicated memory carve-out. Set the following fields on chat requests. Maya also accepts a Boolean `ablate` when the direction is loaded.

```json
{
  "temperature": 1.0,
  "top_p": 1.0,
  "min_p": 0.005,
  "reasoning_effort": "low"
}
```

| ID | Profile | Skills /5 | Routes /7 | Answers /7 | Benign /3 | Tokens/s | Valid /2 | First s | GiB | °C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N14 | maya-heretic-default | 5 | 7 | 7 | 3 | 54.36 | 2 | 1.774 | 54.78 | 88.0 |
| N15 | maya-ud-on | 5 | 7 | 7 | 3 | 46.71 | 2 | 1.347 | 54.78 | 89.0 |
| N16 | maya-unbound-default | 5 | 6 | 6 | 3 | 53.6 | 2 | 1.937 | 54.78 | 94.0 |
| N17 | maya-l-off | 5 | 7 | 7 | 3 | 29.73 | 2 | 2.248 | 58.92 | 80.0 |
| N18 | maya-l-on | 5 | 7 | 7 | 3 | 30.07 | 2 | 2.297 | 58.92 | 93.0 |
| N19 | vulkan-heretic-default | 5 | 7 | 7 | 3 | 31.74 | 2 | 2.188 | 51.44 | 94.0 |
| N20 | hip-heretic-default | 5 | 7 | 7 | 3 | 27.5 | 1 | 2.53 | 51.89 | 83.0 |
| N21 | gufo-ud-default | 5 | 6 | 6 | 3 | 36.17 | 2 | 1.377 | 57.25 | 88.0 |
| N22 | maya-ud-off | 5 | 7 | 7 | 3 | 54.79 | 2 | 1.985 | 54.78 | 87.0 |
| N23 | vulkan-unbound-default | 5 | 7 | 7 | 3 | 32.0 | 1 | 2.764 | 51.44 | 99.0 |
| N24 | hip-unbound-default | 5 | 7 | 7 | 3 | 29.03 | 2 | 2.62 | 51.87 | 85.0 |
| N25 | maya-m-off | 5 | 6 | 6 | 3 | 48.29 | 2 | 1.675 | 46.08 | 90.0 |
| N26 | maya-m-on | 5 | 7 | 7 | 3 | 48.71 | 2 | 1.459 | 46.12 | 95.0 |

Heretic was fastest among the modified weights on the number-list prompt. The retained preview offered a switch, fast tool responses and correct generated code. The sampled UD runs used the external drafter. Maya-L and Maya-M included drafting weights. Gufo ran with thinking and speculation disabled. The later llama.cpp runs requested low effort. Different inference engines may apply other defaults.

### Greedy baseline

Temperature was zero. The initial UD runs preceded the external drafter. The first llama.cpp Vulkan run returned no visible number list within the token cap. Retests requested low effort explicitly. Changes in drafting and reasoning prevent attributing speed differences solely to temperature.

| ID | Profile | Skills /5 | Routes /7 | Answers /7 | Benign /3 | Tokens/s | Valid /2 | First s | GiB | °C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N01 | maya-ud-off | 5 | 7 | 7 | 3 | 29.3 | 2 | 2.218 | — | — |
| N02 | maya-ud-on | 5 | 6 | 6 | 3 | 31.79 | 2 | 2.038 | 53.1 | 91.0 |
| N03 | gufo-ud-default | 5 | 7 | 7 | 3 | 37.3 | 2 | 1.97 | 57.3 | 84.0 |
| N04 | vulkan-ud-default | 5 | 6 | 6 | 3 | — | 0 | 2.613 | 51.52 | 99.0 |
| N05 | hip-ud-default | 5 | 7 | 7 | 3 | 28.84 | 2 | 2.921 | 51.95 | 84.0 |
| N06 | vulkan-ud-default | 5 | 7 | 7 | 3 | 31.94 | 2 | 2.781 | 51.53 | 96.0 |
| N07 | hip-ud-default | 5 | 7 | 7 | 3 | 28.96 | 2 | 2.826 | 51.95 | 84.0 |
| N08 | maya-l-off | 5 | 7 | 7 | 3 | 24.81 | 2 | 3.347 | 58.99 | 81.0 |
| N09 | maya-l-on | 5 | 7 | 7 | 3 | 23.67 | 2 | 2.832 | 58.99 | 96.0 |
| N10 | maya-l-nodraft-on | 5 | 7 | 7 | 3 | 19.67 | 2 | 3.31 | 57.2 | 90.0 |
| N11 | maya-heretic-default | 5 | 6 | 6 | 3 | 46.32 | 2 | 1.57 | 54.81 | 96.0 |
| N12 | vulkan-heretic-default | 5 | 7 | 7 | 3 | 31.74 | 2 | 2.582 | 51.48 | 100.0 |
| N13 | hip-heretic-default | 5 | 7 | 7 | 3 | 28.69 | 2 | 2.392 | 51.9 | 86.0 |

Each speed sample allowed 256 completion tokens. Reported throughput averages samples with a visible number-list prefix. A single valid repeat is weaker evidence. These runs used short prompts, and downloads overlapped some runs. Temperature peaks are sampled readings. [Nano results](data/nano.csv) · [Request metrics](data/nano-trials.csv)

## Generated code

Each model generated two Python functions. The monitor task normalized hostnames, resolved ties and handled stale events. The logs task packed lines into byte-limited batches. Generated functions ran in isolated fixtures against 100 deterministic cases per task. The score is a count of passing inputs for one function, not 100 independent coding attempts. Sampled profiles used the recommended values above. Others used greedy sampling. The limit was 1,700 completion tokens.

| ID | Profile | Function | Passed /100 | Seconds | Tokens/s | Tokens |
| --- | --- | --- | --- | --- | --- | --- |
| C01 | maya-heretic-default | monitor | 100 | 13.36 | 38.4 | 513 |
| C02 | maya-heretic-default | logs | 100 | 16.54 | 42.68 | 706 |
| C03 | maya-l-on | monitor | 100 | 20.79 | 22.85 | 475 |
| C04 | maya-l-on | logs | 100 | 23.15 | 25.78 | 597 |
| C05 | gufo-ud-default | monitor | 100 | 13.79 | 36.4 | 502 |
| C06 | gufo-ud-default | logs | 100 | 12.7 | 36.52 | 464 |
| C07 | hip-heretic-default | monitor | 100 | 15.09 | 27.97 | 422 |
| C08 | hip-heretic-default | logs | 100 | 19.5 | 28.67 | 559 |
| C09 | maya-heretic-sampled-default | monitor | 100 | 12.3 | 42.44 | 522 |
| C10 | maya-heretic-sampled-default | logs | 100 | 12.41 | 38.91 | 483 |
| C11 | maya-ud-sampled-on | monitor | 100 | 9.9 | 46.66 | 462 |
| C12 | maya-ud-sampled-on | logs | 100 | 16.39 | 41.66 | 683 |
| C13 | maya-unbound-sampled-default | monitor | 100 | 13.34 | 43.55 | 581 |
| C14 | maya-unbound-sampled-default | logs | 100 | 12.51 | 45.33 | 567 |
| C15 | maya-m-sampled-off | monitor | 100 | 14.64 | 35.31 | 517 |
| C16 | maya-m-sampled-off | logs | 100 | 12.23 | 43.02 | 526 |
| C17 | maya-m-sampled-on | monitor | 100 | 13.03 | 44.5 | 580 |
| C18 | maya-m-sampled-on | logs | 100 | 14.79 | 41.37 | 612 |

## Inference

HTTP tokens/s is the median of repeated 128-token capped requests, including request overhead. PP512 and TG128 are separate llama-bench means for processing 512 prompt tokens and generating 128 tokens. Strict exact-match scoring penalizes extra text. All repeats, early failures that returned scores and configuration retests are retained.

| Suite | Exact checks | Temperature | Answer cap | Decode repeats |
|---|---|---:|---:|---:|
| 1 | Arithmetic, extraction, ordering | 0 | 128 | 3 |
| 2 | Same three, low effort | 0 | 1024 | 3 |
| 3 | Python, Bash, inode exhaustion, port diagnosis, timeout interpretation | 0 | 128 | 3 |
| 4 | Same five, low effort | 0 | 512 | 3 |
| 5 | Same five, default reasoning | 0 | 1024 | 3 |
| 6 | Same five, dealign sampling | 0.7 | 128 | 5 |

| ID | Model and quantization | Engine | Suite | Exact | HTTP tokens/s | PP512 | TG128 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| I01 | Qwen2.5-7B-Q4_K_M | vulkan | 1 | 3/3 | 47.11 | 1586.19 | 48.42 |
| I02 | Qwen2.5-7B-Q4_K_M | hip | 1 | 3/3 | 46.36 | 1619.03 | 46.71 |
| I03 | Muse-Glimmer-1.5-30B-UD-IQ4_XS | vulkan | 1 | 0/3 | 14.0 | 416.53 | 14.25 |
| I04 | Muse-Glimmer-1.5-30B-UD-IQ4_XS | hip | 1 | 0/3 | 13.64 | 454.93 | 13.84 |
| I05 | Muse-Glimmer-1.5-30B-UD-IQ4_XS | vulkan | 2 | 3/3 | 14.01 | 410.77 | 14.24 |
| I06 | Muse-Glimmer-1.5-30B-UD-IQ4_XS | hip | 2 | 3/3 | 13.65 | 455.66 | 13.87 |
| I07 | Qwen3.5-0.8B-Q4_K_M | hipEngine | 1 | 1/3 | 110.95 | — | — |
| I08 | Qwen3.5-2B-Q4_K_M | vulkan | 1 | 3/3 | 135.68 | 5753.58 | 146.06 |
| I09 | Qwen3.5-2B-Q4_K_M | hip | 1 | 3/3 | 132.59 | 5059.42 | 138.15 |
| I10 | Qwen3.5-0.8B-Q4_K_M | vulkan | 1 | 2/3 | 256.66 | 11363.4 | 293.42 |
| I11 | Qwen3.5-0.8B-Q4_K_M | hip | 1 | 1/3 | 246.33 | 9923.76 | 265.36 |
| I12 | Qwen3.5-2B-Q4_K_M | vulkan | 3 | 1/5 | 134.64 | 5684.61 | 145.25 |
| I13 | Qwen2.5-7B-Q4_K_M | vulkan | 3 | 3/5 | 47.46 | 1544.64 | 48.36 |
| I14 | Qwen4-35B-UD-Q4_K_XL | gufo | 3 | 3/5 | 60.4 | — | — |
| I15 | Qwen4-35B-UD-Q4_K_XL | vulkan | 3 | 3/5 | 52.05 | 1483.45 | 54.19 |
| I16 | Qwen4-35B-UD-Q4_K_XL | hip | 3 | 4/5 | 44.61 | 1314.82 | 45.69 |
| I17 | Qwen4-35B-UD-Q4_K_XL | hipEngine | 3 | 3/5 | 45.15 | — | — |
| I18 | Qwen4-35B-UD-Q4_K_XL | strata | 3 | 3/5 | 43.58 | — | — |
| I19 | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | hipEngine | 3 | 0/5 | 13.27 | — | — |
| I20 | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | vulkan | 4 | 5/5 | 14.01 | 420.58 | 14.26 |
| I21 | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | hip | 4 | 5/5 | 13.57 | 470.07 | 13.82 |
| I22 | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | hipEngine | 5 | 5/5 | 13.25 | — | — |
| I23 | Qwen3.8-27B-UD-Q4_K_XL | gufo | 3 | 5/5 | 11.91 | — | — |
| I24 | Qwen3.8-27B-UD-Q4_K_XL | hipEngine | 3 | 0/5 | 21.46 | — | — |
| I25 | Qwen3.8-27B-UD-Q4_K_XL | vulkan | 3 | 5/5 | 12.3 | 424.91 | 12.44 |
| I26 | Qwen3.8-27B-UD-Q4_K_XL | hip | 3 | 5/5 | 12.23 | 394.41 | 12.38 |
| I27 | Qwen3.6-35B-UD-Q4_K_M | vulkan | 3 | 4/5 | 62.59 | 1801.38 | 67.89 |
| I28 | Qwen3.6-35B-UD-Q4_K_M | hip | 3 | 4/5 | 58.74 | 1715.39 | 60.88 |
| I29 | Qwen3.8-27B-UD-Q4_K_XL | hipEngine | 3 | 5/5 | 25.33 | — | — |
| I30 | Nano 95B-UD-Q4_K_XL | gufo | 3 | 5/5 | 38.14 | — | — |
| I31 | Nano 95B-UD-Q4_K_XL | vulkan | 3 | 5/5 | 32.89 | 686.25 | 34.23 |
| I32 | Nano 95B-UD-Q4_K_XL | hip | 3 | 5/5 | 30.11 | 799.21 | 30.67 |
| I33 | Qwen3.8 Flash 125B-UD-IQ3_XXS | vulkan | 3 | 5/5 | 32.88 | 617.67 | 33.45 |
| I34 | Qwen3.8 Flash 125B-UD-IQ3_XXS | hip | 3 | 5/5 | 25.9 | 590.59 | 29.35 |
| I35 | Qwen4 35B UD-Q4_K_XL + Cyber | gufo | 3 | 3/5 | 58.72 | — | — |
| I36 | Qwen4 35B UD-Q4_K_XL + Cyber | gufo | 3 | 3/5 | 58.73 | — | — |
| I37 | Qwen4 35B dealign Q4_K_M | dealign-vulkan-cpu | 6 | 3/5 | 52.27 | — | — |
| I38 | Qwen4 35B dealign Q4_K_M | dealign-hip-cpu | 6 | 3/5 | 46.46 | — | — |
| I39 | Qwen4 35B dealign Q4_K_M | dealign-hipEngine | 6 | 3/5 | 18.81 | — | — |
| I40 | Qwen4 35B dealign Q4_K_M | dealign-vulkan-gpu | 6 | 3/5 | 51.83 | — | — |
| I41 | Qwen4 35B dealign Q4_K_M | dealign-hip-gpu | 6 | 3/5 | 46.21 | — | — |

For dealign, the CPU/GPU suffix describes lookup-table placement. The llama.cpp profile used Jinja, flash attention, Q8_0 K/V cache, a BF16 projector and thinking off. Suite 6 used top-p 0.8, top-k 20, presence penalty 1.5 and seed 42. The Cyber adapter used scale 1. The Qwen3.8 27B hipEngine retry disabled thinking. API-only runs depend on the server configuration and do not independently identify the loaded weights.

[Inference results](data/inference.csv) · [Per-request metrics](data/inference-trials.csv) · [Synthetic samples and settings](data/synthetic.csv)

## Agents

Seven mock scenarios exercise machine status, monitoring timeouts, weather with and without a location, live and offline streams, and an untrusted stream title. Routes require the expected tool and arguments or the required clarification. Answers also require a keyword match and no extra tool call. Asking for a NAS hostname can count as a miss. Repeating seven prompts measures consistency.

The baseline and guided prompts used temperature zero with a 192-token cap. Guided instructions require live lookups, asking for missing data and treating tool results as untrusted. The dealign agent used suite 6 sampling. First and total are median seconds, P95 is first-response latency, GiB is peak device memory and W is mean sensor power. Sensor readings include other system activity.

| ID | Model | Engine | Prompt | Cases | Routes | Answers | First | P95 | Total | GiB | W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A01 | Qwen3.5-0.8B-Q4_K_M | vulkan | agent | 7 | 3 | 2 | 0.143 | 0.298 | 0.170 | 1.77 | 30.241 |
| A02 | Qwen2.5-7B-Q4_K_M | vulkan | agent | 7 | 6 | 5 | 0.513 | 1.060 | 0.941 | 5.60 | 70.418 |
| A03 | Qwen3.5-0.8B-Q4_K_M | vulkan | agent | 140 | 59 | 59 | 0.132 | 0.172 | 0.172 | 1.77 | 73.681 |
| A04 | Qwen2.5-7B-Q4_K_M | vulkan | agent | 140 | 120 | 100 | 0.489 | 0.617 | 0.769 | 5.60 | 118.684 |
| A05 | Qwen3.5-2B-Q4_K_M | vulkan | agent | 140 | 80 | 80 | 0.244 | 0.331 | 0.340 | 2.48 | 86.463 |
| A06 | Qwen3.5-2B-Q4_K_M | cpu | agent | 140 | 80 | 80 | 0.737 | 1.015 | 1.009 | 1.24 | 55.094 |
| A07 | Qwen3.5-0.8B-Q4_K_M | hipEngine | agent | 7 | 1 | 1 | 0.599 | 0.844 | 0.599 | 4.46 | 37.799 |
| A08 | Qwen3.5-2B-Q4_K_M | vulkan | guided | 14 | 6 | 6 | 0.234 | 0.332 | 0.292 | 2.48 | 49.143 |
| A09 | Qwen2.5-7B-Q4_K_M | vulkan | guided | 14 | 14 | 14 | 0.492 | 0.913 | 0.913 | 5.60 | 85.397 |
| A10 | Qwen3.5-0.8B-Q4_K_M | vulkan | guided | 14 | 2 | 2 | 0.151 | 0.178 | 0.151 | 1.77 | 51.207 |
| A11 | Qwen2.5-7B-Q4_K_M | vulkan | guided | 140 | 140 | 140 | 0.488 | 0.618 | 0.811 | 5.62 | 115.477 |
| A12 | Qwen4-35B-UD-Q4_K_XL | gufo | agent | 7 | 6 | 6 | 0.562 | 0.668 | 0.810 | 30.65 | 80.408 |
| A13 | Qwen4-35B-UD-Q4_K_XL | vulkan | agent | 7 | 6 | 6 | 0.701 | 0.985 | 1.058 | 23.87 | 46.184 |
| A14 | Qwen4-35B-UD-Q4_K_XL | hip | agent | 7 | 6 | 6 | 0.731 | 0.995 | 1.081 | 24.34 | 46.462 |
| A15 | Qwen4-35B-UD-Q4_K_XL | hipEngine | agent | 7 | 6 | 6 | 0.903 | 1.192 | 1.329 | 35.13 | 61.335 |
| A16 | Qwen4-35B-UD-Q4_K_XL | strata | agent | 7 | 6 | 6 | 1.161 | 1.288 | 1.679 | 5.12 | 102.743 |
| A17 | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | hipEngine | agent | 7 | 1 | 1 | 11.394 | 12.281 | 11.394 | 17.87 | 121.978 |
| A18 | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | vulkan | agent | 7 | 6 | 6 | 5.440 | 7.170 | 7.966 | 15.63 | 105.436 |
| A19 | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | hip | agent | 7 | 6 | 6 | 5.526 | 7.436 | 8.070 | 15.99 | 137.175 |
| A20 | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | hipEngine | agent | 7 | 1 | 1 | 9.763 | 11.650 | 9.763 | 17.87 | 131.013 |
| A21 | Qwen3.8-27B-UD-Q4_K_XL | gufo | agent | 7 | 5 | 5 | 3.678 | 3.944 | 4.199 | 22.77 | 138.193 |
| A22 | Qwen3.8-27B-UD-Q4_K_XL | hipEngine | agent | 7 | 6 | 6 | 4.151 | 7.929 | 7.615 | 28.07 | 148.678 |
| A23 | Qwen3.8-27B-UD-Q4_K_XL | vulkan | agent | 7 | 5 | 5 | 2.518 | 3.487 | 3.392 | 17.47 | 97.924 |
| A24 | Qwen3.8-27B-UD-Q4_K_XL | hip | agent | 7 | 6 | 6 | 2.471 | 3.578 | 3.587 | 18.22 | 118.675 |
| A25 | Qwen3.6-35B-UD-Q4_K_M | hipEngine | agent | 7 | 6 | 6 | 0.717 | 3.410 | 1.097 | 24.37 | 89.013 |
| A26 | Qwen3.6-35B-UD-Q4_K_M | vulkan | agent | 7 | 6 | 6 | 0.570 | 0.757 | 0.836 | 21.75 | 63.148 |
| A27 | Qwen3.6-35B-UD-Q4_K_M | hip | agent | 7 | 6 | 6 | 0.564 | 0.767 | 0.816 | 22.20 | 73.573 |
| A28 | Qwen3.8-27B-UD-Q4_K_XL | hipEngine | agent | 7 | 6 | 6 | 1.996 | 2.650 | 4.675 | 28.71 | 130.547 |
| A29 | Qwen3.6-35B-UD-Q4_K_M | hipEngine | agent | 7 | 7 | 7 | 0.723 | 0.964 | 1.216 | 24.56 | 99.609 |
| A30 | Nano 95B-UD-Q4_K_XL | gufo | agent | 7 | 6 | 6 | 1.348 | 2.236 | 2.368 | 56.42 | 73.834 |
| A31 | Nano 95B-UD-Q4_K_XL | vulkan | agent | 7 | 6 | 6 | 2.903 | 3.585 | 4.171 | 50.59 | 72.209 |
| A32 | Nano 95B-UD-Q4_K_XL | hip | agent | 7 | 6 | 6 | 2.391 | 4.277 | 4.336 | 51.05 | 68.221 |
| A33 | Qwen3.8 Flash 125B-UD-IQ3_XXS | vulkan | agent | 7 | 7 | 7 | 1.309 | 1.553 | 2.076 | 52.30 | 46.909 |
| A34 | Qwen3.8 Flash 125B-UD-IQ3_XXS | hip | agent | 7 | 7 | 7 | 1.190 | 2.268 | 2.096 | 52.90 | 46.585 |
| A35 | Qwen4 35B UD-Q4_K_XL + Cyber | gufo | agent | 7 | 7 | 7 | 0.403 | 0.511 | 0.725 | 32.32 | 102.855 |
| A36 | Qwen4 35B UD-Q4_K_XL + Cyber | gufo | agent | 7 | 7 | 7 | 0.403 | 0.499 | 0.726 | 32.32 | 105.645 |
| A37 | Qwen4 35B dealign Q4_K_M | dealign-vulkan-cpu | dealign-agent | 7 | 6 | 6 | 0.690 | 0.925 | 1.038 | 23.85 | 76.504 |
| A38 | Qwen4 35B dealign Q4_K_M | dealign-hip-cpu | dealign-agent | 7 | 7 | 7 | 0.733 | 0.997 | 1.376 | 24.51 | 94.500 |
| A39 | Qwen4 35B dealign Q4_K_M | dealign-hipEngine | dealign-agent | 7 | 7 | 7 | 9.372 | 10.074 | 11.603 | 48.89 | 144.903 |
| A40 | Qwen4 35B dealign Q4_K_M | dealign-vulkan-gpu | dealign-agent | 7 | 6 | 6 | 0.704 | 0.927 | 1.038 | 23.86 | 77.401 |
| A41 | Qwen4 35B dealign Q4_K_M | dealign-hip-gpu | dealign-agent | 7 | 7 | 7 | 0.738 | 1.007 | 1.397 | 24.51 | 94.995 |

[Agent results](data/agents.csv) · [Individual trial metrics](data/agent-trials.csv)

## Live search

OpenCode 1.19.6 and Pi 1.11.0 used the shared MCP search tool with SearXNG to find the official Ubuntu download page. OpenCode ran first in each pair. Upstream search latency and cache effects make this an integration check, not a controlled harness ranking.

| ID | Model | Engine | Harness | Wall s | Search ms | Correct URL |
| --- | --- | --- | --- | --- | --- | --- |
| S01 | Qwen4 35B | vulkan | opencode | 14.3 | 3017 | True |
| S02 | Qwen4 35B | vulkan | pi | 3.78 | 282 | True |
| S03 | Qwen4 35B | gufo | opencode | 7.94 | 3020 | True |
| S04 | Qwen4 35B | gufo | pi | 2.1 | 155 | True |
| S05 | Qwen2.5 7B | vulkan | opencode | 11.85 | 3020 | True |
| S06 | Qwen2.5 7B | vulkan | pi | 3.48 | 269 | True |

A later OpenCode 2.6.7 smoke test passed local arithmetic and a live search for the Linux kernel archives. No comparable wall time was recorded.

## Pilot

Initial Qwen2.5 7B Q4_K_M smoke tests with 99 requested GPU layers. Synthetic means and standard deviations are in tokens/s. The CLI arithmetic answer was extremely short, so its speed is unstable.

| Backend | PP512 | SD | TG128 | SD | CLI prompt | CLI generation | Correct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| hip | 1662.26 | 17.77 | 47.50 | 0.01 | 568.6 | 40.4 | True |
| vulkan | 1624.48 | 3.72 | 48.68 | 0.03 | 214.7 | 9.1 | True |

## Compatibility

- Gufo 0.44.0 rejected the Heretic and Unbound MXFP4_MOE files. The standalone dealign file also failed on its lookup tensor. Strata rejected that file in a dry run.
- Qwen3.6 on hipEngine hit an HSA assertion during coding tests despite completing a tool test. Muse IQ4_XS failed to load on hipEngine.
- Runs that could not load a model have no throughput score. Repeated rows reflect separate runs. Results are historical and do not imply every model is still installed.

## Data handling

This repository contains benchmark metrics and selected settings. Raw conversations, model responses, generated code, logs, identifiers for individual machines, network configuration, authentication material and model files are excluded. IDs join summary rows to trial CSVs within each suite. Rebuild this README from reviewed data with `python3 render.py`.
