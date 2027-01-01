# Local inference benchmarks

[Run benchmarks](RUNNING.md) · [Update the reports](REORG.md) · [Use cases](#engine-and-model-recommendations) · [Prompt processing](#prompt-processing) · [Detailed results](#detailed-results)

## Benchmark overview

All rates are tokens/s. **PP** measures prompt processing. **TP128** measures generation of 128 tokens (TG128 in llama-bench). **HTTP** includes server request overhead. **—** means no measured rate.

Each row summarizes one configuration. Workload notes and rates can come from different runs. See [measurement selection](REORG.md#how-the-overview-selects-measurements) for the details.

### strix-halo

| Model · weights | Engine | GPUs | PP512 | TP128 | PP4K | PP64K | PP256K | HTTP | Local use and observations |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Agnes-3.1-Flash-Q4_K_M | llama-cpu | 0 | 124.29 | 21.48 | 127.99 | — | — | 21.03 | CPU text · 3/3 checks with mmap and repacking off |
| Agnes-3.1-Flash-Q4_K_M | llama-hip | 1 | 1090.1 | 38.99 | 764.79 | — | — | 38.08 | Vision and text · 3/3 text checks and color check passed |
| Agnes-3.1-Flash-Q4_K_M | llama-vulkan | 1 | 1290.22 | 45.71 | 1000.69 | — | — | 44.11 | Vision and text · 3/3 text checks and color check passed |
| Inkling-2-Mini-GSQ-RCO-IQ3_S | llama-hip-low-effort | 1 | — | — | — | — | — | 44.35 | Guided 120/140 · 1.42 s first · Tools 6/7 · 1.65 s first |
| Inkling-2-Mini-GSQ-RCO-IQ3_S | llama-vulkan-low-effort | 1 | — | — | — | — | — | 43.89 | Tools 6/7 · 2.35 s first · Skills 3/5 |
| Inkling-2-Mini-UD-Q4_K_XL | gufo | 1 | — | — | — | — | — | 49.63 | Tools 6/7 · 1.67 s first · Skills 3/5 |
| Muse-Glimmer-1.5-30B-UD-IQ4_XS | llama-hip | 1 | 455.66 | 13.87 | — | — | — | 13.65 | Exact checks 3/3 (I06) |
| Muse-Glimmer-1.5-30B-UD-IQ4_XS | llama-vulkan | 1 | 410.77 | 14.24 | — | — | — | 14.01 | Exact checks 3/3 (I05) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | hipEngine | 1 | 450.32 | 12.22 | — | 374.45 | 243.53 | 13.25 | Tools 1/7 (A20) · Exact checks 5/5 (I22) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-hip | 1 | 470.07 | 13.82 | — | 330.13 | 176.42 | 13.57 | Tools 6/7 (A19) · Exact checks 5/5 (I21) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-vulkan | 1 | 420.58 | 14.26 | — | 350.76 | 244.86 | 14.01 | Tools 6/7 · 10.55 s first · Exact checks 5/5 (I20) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-vulkan-low-effort | 1 | — | — | — | — | — | — | Tool calls · low effort cut first response from 10.55 to 5.59 s |
| Nano-95B-heretic | llama-hip | 1 | — | — | — | — | — | 27.5 | Tools 7/7 (N20) |
| Nano-95B-heretic | llama-vulkan | 1 | — | — | — | — | — | 31.74 | Tools 7/7 (N19) |
| Nano-95B-heretic | maya | 1 | — | — | — | — | — | 54.36 | Tools 7/7 (N14) |
| Nano-95B-Maya-L-MXFP4 | maya | 1 | — | — | — | — | — | 30.07 | Tools 7/7 (N18) |
| Nano-95B-Maya-M-IQ3_S | maya | 1 | — | — | — | — | — | 48.71 | Tools 7/7 (N26) |
| Nano-95B-UD-Q4_K_XL | gufo | 1 | 388.36 | 8.93 | — | 1830.12 | 2247.32 | 26.35 | Tools 6/7 · 2.85 s first · Exact checks 5/5 (I30) |
| Nano-95B-UD-Q4_K_XL | gufo-resident-mtp | 1 | 2227.93 | 220.48 | — | 2809.88 | 2600.11 | 116.07 | Tools and coding · 7/7 answers and 200/200 code checks with resident experts |
| Nano-95B-UD-Q4_K_XL | gufo-streamed-mtp | 1 | 412.62 | 12.39 | — | 1788.62 | 2212.99 | 61.62 | Disk streaming slowed generation on stable Gufo |
| Nano-95B-UD-Q4_K_XL | gufo-streamed-off | 1 | — | — | — | — | — | 28.28 | Tools 6/7 · 2.98 s first |
| Nano-95B-UD-Q4_K_XL | llama-hip | 1 | 799.21 | 30.67 | — | 499.54 | 234.7 | 30.11 | Tools 6/7 (A32) · Exact checks 5/5 (I32) |
| Nano-95B-UD-Q4_K_XL | llama-vulkan | 1 | 686.25 | 34.23 | — | 558.2 | 382.55 | 31.82 | Code 200/200 · Tools 7/7 · 2.33 s first |
| Nano-95B-UD-Q4_K_XL | llama-vulkan-mtp | 1 | — | — | — | — | — | 41.74 | 32K coding fallback · 200/200 checks and 7/7 tool answers |
| Nano-95B-UD-Q4_K_XL | llama-vulkan-mtp-max1 | 1 | — | — | — | — | — | 39.34 | Tools 6/7 · 1.86 s first · Skills 5/5 |
| Nano-95B-UD-Q4_K_XL | maya | 1 | 608.35 | 49.2 | — | 815.51 | 724.31 | 46.71 | Tools with refusal projection · 7/7 answers (N15) |
| Nano-95B-UD-Q4_K_XL | maya-open | 1 | 608.2 | 50.2 | — | 810.69 | 720.06 | 54.79 | Tools without refusal projection · 7/7 answers (N22) |
| Nano-95B-unbound | llama-hip | 1 | — | — | — | — | — | 29.03 | Tools 7/7 (N24) |
| Nano-95B-unbound | llama-vulkan | 1 | — | — | — | — | — | 32.0 | Tools 7/7 (N23) |
| Nano-95B-unbound | maya | 1 | — | — | — | — | — | 53.6 | Tools 6/7 (N16) |
| Qwen2.5-7B-Instruct-Q4_K_M | llama-cpu | 0 | 261.71 | 23.29 | — | 64.12 | — | 22.71 | CPU fallback · 3/3 short checks |
| Qwen2.5-7B-Instruct-Q4_K_M | llama-hip | 1 | 1619.03 | 46.71 | — | 417.81 | 122.13 | 46.36 | Exact checks 3/3 (I02) |
| Qwen2.5-7B-Instruct-Q4_K_M | llama-vulkan | 1 | 1544.64 | 48.36 | — | 720.19 | 280.43 | 47.46 | Everyday tools · 140/140 guided answers in 0.49 s to first response |
| Qwen3-Coder-Next-abliterated-Q4_K_M | llama-cpu | 0 | 47.33 | 13.9 | — | 40.38 | — | 24.32 | CPU fallback · disk access affected speed |
| Qwen3-Coder-Next-abliterated-Q4_K_M | llama-hip | 1 | 1210.82 | 57.07 | — | 563.98 | 214.3 | 52.81 | Exact checks 3/3 (I44) |
| Qwen3-Coder-Next-abliterated-Q4_K_M | llama-vulkan | 1 | 1143.07 | 66.27 | — | 776.9 | 398.4 | 60.79 | Exact checks 3/3 (I43) |
| Qwen3.5-0.8B-Q4_K_M | hipEngine | 1 | 1312.24 | 110.17 | — | 968.2 | 705.4 | 110.95 | Tools 1/7 (A07) · Exact checks 1/3 (I07) |
| Qwen3.5-0.8B-Q4_K_M | llama-cpu | 0 | 1773.64 | 145.19 | — | 627.68 | — | 138.14 | Small CPU model · 2/3 exact checks |
| Qwen3.5-0.8B-Q4_K_M | llama-hip | 1 | 9923.76 | 265.36 | — | 2969.03 | 948.51 | 246.33 | Exact checks 1/3 (I11) |
| Qwen3.5-0.8B-Q4_K_M | llama-vulkan | 1 | 11363.4 | 293.42 | — | 4866.14 | 1894.52 | 256.66 | Fast short prompts · 2/3 exact checks |
| Qwen3.5-2B-Q4_K_M | llama-cpu | 0 | — | — | — | — | — | — | Tools 80/140 (A06) |
| Qwen3.5-2B-Q4_K_M | llama-hip | 1 | 5059.42 | 138.15 | — | — | — | 132.59 | Exact checks 3/3 (I09) |
| Qwen3.5-2B-Q4_K_M | llama-vulkan | 1 | 5684.61 | 145.25 | — | — | — | 134.64 | Tools 6/14 (A08) · Exact checks 1/5 (I12) |
| Qwen3.6-35B-UD-Q4_K_M | hipEngine | 1 | — | — | — | — | — | — | Tools 7/7 (A29) |
| Qwen3.6-35B-UD-Q4_K_M | llama-hip | 1 | 1715.39 | 60.88 | — | — | — | 58.74 | Tools 6/7 (A27) · Exact checks 4/5 (I28) |
| Qwen3.6-35B-UD-Q4_K_M | llama-vulkan | 1 | 1801.38 | 67.89 | — | — | — | 62.59 | Tools 6/7 (A26) · Exact checks 4/5 (I27) |
| Qwen3.8-27B-UD-Q4_K_XL | gufo | 1 | — | — | — | — | — | 11.91 | Tools 5/7 (A21) · Exact checks 5/5 (I23) |
| Qwen3.8-27B-UD-Q4_K_XL | hipEngine | 1 | — | — | — | — | — | 25.33 | Tools 6/7 (A28) · Exact checks 5/5 (I29) |
| Qwen3.8-27B-UD-Q4_K_XL | llama-hip | 1 | 394.41 | 12.38 | — | — | — | 12.23 | Tools 6/7 (A24) · Exact checks 5/5 (I26) |
| Qwen3.8-27B-UD-Q4_K_XL | llama-vulkan | 1 | 424.91 | 12.44 | — | — | — | 12.3 | Tools 5/7 (A23) · Exact checks 5/5 (I25) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | llama-hip | 1 | 590.59 | 29.35 | — | — | — | 25.9 | Tools 7/7 (A34) · Exact checks 5/5 (I34) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | llama-vulkan | 1 | 617.67 | 33.45 | — | — | — | 32.88 | Tools 7/7 (A33) · Exact checks 5/5 (I33) |
| Qwen4-35B-A3B-UD-Q4_K_XL | gufo | 1 | 2995.97 | 68.48 | — | 4033.28 | 3711.84 | 59.52 | Code 200/200 · Tools 6/7 (A12) |
| Qwen4-35B-A3B-UD-Q4_K_XL | gufo-dflash2 | 1 | 3015.26 | 107.21 | — | 4015.34 | 3715.18 | 268.18 | Coding and long sessions · 200/200 code checks and 246928-token Hermes test |
| Qwen4-35B-A3B-UD-Q4_K_XL | gufo-mtp | 1 | 2633.81 | 102.39 | — | 3794.97 | 3502.25 | 229.50 | Code 200/200 |
| Qwen4-35B-A3B-UD-Q4_K_XL | hipEngine | 1 | 981.79 | 40.34 | — | 1236.11 | 982.44 | 45.15 | Tools 6/7 (A15) · Exact checks 3/5 (I17) |
| Qwen4-35B-A3B-UD-Q4_K_XL | llama-hip | 1 | 1314.82 | 45.69 | — | 1145.91 | 959.34 | 44.61 | Tools 6/7 (A14) · Exact checks 4/5 (I16) |
| Qwen4-35B-A3B-UD-Q4_K_XL | llama-hip-mtp | 1 | — | — | — | — | — | 94.67 | Tools 6/7 · 0.51 s first · Skills 4/5 |
| Qwen4-35B-A3B-UD-Q4_K_XL | llama-vulkan | 1 | 1483.45 | 54.19 | — | 1169.61 | 1024.07 | 52.05 | Tools 6/7 (A13) · Exact checks 3/5 (I15) |
| Qwen4-35B-A3B-UD-Q4_K_XL | llama-vulkan-mtp | 1 | — | — | — | — | — | 103.44 | Short tool calls · 120/140 guided answers in 0.45 s to first response |
| Qwen4-35B-A3B-UD-Q4_K_XL | strata | 1 | 1029.36 | 41.57 | — | 1967.2 | 1721.71 | 41.18 | Guided 120/140 · 1.28 s first · Tools 6/7 · 1.24 s first |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | gufo | 1 | 2620.27 | 60.42 | — | 3539.34 | 3292.56 | 60.85 | Juice Shop lab · 0/8 and 2/8 findings without drafting |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | gufo-dflash2 | 1 | 2635.98 | 406.95 | — | 3516.18 | 3271.76 | 272.72 | Juice Shop lab · 3/8 findings twice. Drafting favors repetitive output. |
| Qwen4-35B-dealign-Q4_K_M | dealign-hip-gpu | 1 | — | — | — | — | — | 46.21 | Tools 7/7 (A41) · Exact checks 3/5 (I41) |
| Qwen4-35B-dealign-Q4_K_M | dealign-vulkan-gpu | 1 | — | — | — | — | — | 51.83 | Tools 6/7 (A40) · Exact checks 3/5 (I40) |
| Qwen4-35B-dealign-Q4_K_M | hipEngine | 1 | 48.49 | 8.27 | — | 48.11 | 48.01 | 18.81 | Tools 7/7 (A39) · Exact checks 3/5 (I39) |
| Qwen4-35B-dealign-Q4_K_M | llama-hip | 1 | 482.88 | 49.06 | — | 1068.29 | 875.58 | 46.46 | Tools 7/7 (A38) · Exact checks 3/5 (I38) |
| Qwen4-35B-dealign-Q4_K_M | llama-vulkan | 1 | 1293.05 | 57.09 | — | 1022.85 | 882.16 | 52.27 | Tools 6/7 (A37) · Exact checks 3/5 (I37) |

### dual-5060ti

| Model · weights | Engine | GPUs | PP512 | TP128 | PP4K | PP64K | PP256K | HTTP | Local use and observations |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Agnes-3.1-Flash-Q4_K_M | llama-cuda-offload | 2 | — | — | — | — | — | 57.28 | Guided 100/140 · 0.70 s first · Skills 5/5 |
| gemma-4-26B-A4B-it-UD-IQ4_XS | llama-cuda | 1 | 3981.15 | 98.78 | 2203.45 | — | — | 95.82 | Guided 120/140 · 0.36 s first · Tools 7/7 · 1.88 s first |
| gemma-4-26B-A4B-it-UD-IQ4_XS | llama-cuda | 2 | — | — | — | 4015.71 | 1916.61 | — | Prompt lengths 65536, 262144 |
| gemma-4-26B-A4B-it-UD-IQ4_XS | llama-cuda-mtp | 1 | — | — | — | — | — | 183.99 | Fast tools on one card · 120/140 guided answers in 0.21 s to first response |
| gpt-oss-20b-mxfp4 | llama-cuda | 1 | — | — | — | — | — | — | Research pipeline |
| Inkling-2-Mini-GSQ-RCO-IQ3_S | llama-cuda | 1 | — | — | — | — | — | — | Research pipeline |
| Inkling-2-Mini-GSQ-RCO-IQ3_S | llama-cuda-low-effort | 1 | — | — | — | — | — | 79.04 | Guided 100/140 · 0.92 s first · Tools 6/7 · 1.08 s first |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-cuda | 1 | — | — | 1020.86 | — | — | — | Prompt lengths 4096, 16384 |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-cuda | 2 | 1191.87 | 26.41 | — | 1880.40 | 1437.02 | 25.94 | Guided 100/140 · 7.22 s first · Tools 6/7 · 5.06 s first |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-cuda-dflash2 | 2 | — | — | — | — | — | 83.36 | Layer split · 100/140 guided answers. Tensor split crashed. |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-cuda-dflash2-low-effort | 2 | — | — | — | — | — | — | Short tools · 6/7 answers in 0.80 s to first response |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-cuda-low-effort | 2 | — | — | — | — | — | — | Tools 6/7 · 2.97 s first |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-cuda-tensor | 2 | 1132.43 | 45.84 | — | — | — | 44.05 | Guided 100/140 · 4.23 s first · Tools 6/7 · 3.00 s first |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-cuda-tensor-low-effort | 2 | — | — | — | — | — | — | Tools 6/7 · 1.83 s first |
| Nano-95B-UD-Q4_K_XL | llama-cuda-offload | 2 | 258.16 | 33.63 | — | — | — | 32.06 | 32K coding and tools · 6/7 answers in 4.06 s to first response |
| Nano-95B-UD-Q4_K_XL | llama-cuda-offload-mtp | 2 | — | — | — | — | — | 39.93 | 32K tools · 6/7 answers in 4.73 s to first response |
| Nano-95B-UD-Q4_K_XL | llama-cuda-offload-mtp-max1 | 2 | — | — | — | — | — | 35.14 | Tools 6/7 · 4.25 s first · Skills 5/5 |
| Qwen2.5-7B-Instruct-Q4_K_M | llama-cuda | 1 | 4204.35 | 88.08 | — | — | — | 87.25 | Guided 140/140 · 0.26 s first · Tools 5/7 · 0.32 s first |
| Qwen2.5-7B-Instruct-Q4_K_M | llama-cuda | 2 | 4140.01 | 87.52 | — | — | — | 86.40 | Guided 140/140 · 0.26 s first · Tools 5/7 · 0.26 s first |
| Qwen3-14B-Q4_K_M | llama-cuda | 1 | — | — | — | — | — | — | Research pipeline |
| Qwen3-30B-A3B-Q4_K_M | llama-cuda | 2 | — | — | — | — | — | — | Research pipeline |
| Qwen3.8-27B-UD-Q4_K_XL | llama-cuda | 2 | 1122.82 | 23.54 | — | — | — | 22.84 | Guided 120/140 · 1.52 s first · Tools 5/7 · 1.51 s first |
| Qwen3.8-27B-UD-Q4_K_XL | llama-cuda-mtp | 2 | — | — | — | — | — | 64.92 | Guided 120/140 · 0.81 s first · Tools 6/7 · 0.89 s first |
| Qwen3.8-27B-UD-Q4_K_XL | llama-cuda-tensor | 2 | 1094.10 | 40.43 | — | — | — | 37.67 | Guided 120/140 · 1.06 s first · Tools 5/7 · 1.04 s first |
| Qwen3.8-27B-UD-Q4_K_XL | llama-cuda-tensor-mtp | 2 | — | — | — | — | — | 85.20 | Guided 120/140 · 0.85 s first · Tools 5/7 · 0.85 s first |
| Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S | strata-cuda | 2 | — | — | — | — | — | 128.72 | Guided 116/140 · 2.85 s first · Tools 5/7 · 3.23 s first |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | llama-cuda-offload | 2 | 294.32 | 28.80 | — | — | — | 25.22 | Tools 7/7 · 1.56 s first · Skills 5/5 |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | llama-cuda-offload-mtp | 2 | — | — | — | — | — | 35.35 | Tools 7/7 · 1.46 s first · Skills 5/5 |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | llama-cuda-tensor-offload | 2 | — | — | — | — | — | 22.44 | Tools 6/7 · 1.92 s first · Skills 5/5 |
| Qwen4-35B-A3B-Cyber-Q4_K_M | llama-cuda | 2 | — | — | — | 2243.42 | 2449.99 | 77.47 | Authorized security work · merged weights and 6/7 tool answers |
| Qwen4-35B-A3B-UD-Q4_K_XL | llama-cuda | 2 | 2481.36 | 85.56 | — | 2539.35 | — | 82.46 | Guided 120/140 · 0.49 s first · Tools 6/7 · 0.48 s first |
| Qwen4-35B-A3B-UD-Q4_K_XL | llama-cuda-mtp | 2 | — | — | — | — | — | 143.39 | Short tools · layer split gave 120/140 guided answers in 0.37 s to first response |
| Qwen4-35B-A3B-UD-Q4_K_XL | llama-cuda-mtp-q8kv | 2 | — | — | — | — | — | 132.46 | 256K coding · 200/200 checks. Little VRAM headroom. |
| Qwen4-35B-A3B-UD-Q4_K_XL | llama-cuda-q8kv | 2 | — | — | — | — | — | 76.92 | Long retrieval · 245975-token tool test passed in 69.5 s |
| Qwen4-35B-A3B-UD-Q4_K_XL | llama-cuda-tensor | 2 | 2019.99 | 94.15 | — | — | — | 93.83 | Guided 120/140 · 0.53 s first · Tools 6/7 · 0.52 s first |
| Qwen4-35B-A3B-UD-Q4_K_XL | llama-cuda-tensor-mtp | 2 | — | — | — | — | — | 128.12 | Guided 120/140 · 0.50 s first · Tools 6/7 · 0.50 s first |
| Qwen4-35B-A3B-UD-Q4_K_XL | strata-cuda | 2 | — | — | — | — | — | 100.30 | 32K tools · 120/140 guided answers in 0.45 s to first response |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | llama-cuda | 2 | — | — | — | — | — | 38.88 | Adapter · about half the speed of merged weights |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | llama-cuda-mtp | 2 | — | — | — | — | — | 79.37 | Guided 120/140 · 0.58 s first · Tools 6/7 · 0.59 s first |
| Qwen4-35B-dealign-Q4_K_M | llama-cuda | 2 | — | — | — | — | — | 81.41 | Tools 6/7 · 0.56 s first · Skills 3/5 |

## Detailed results

| Report | What to look for |
|---|---|
| [Machine comparison](reports/comparison.md#machine-comparison) | Matching settings, engine builds, workload scores and links to each run |
| [Likely matches](reports/comparison.md#likely-matches) | Older Strix runs with incomplete settings alongside dual GPU results |
| [Strix Halo](reports/strix.md) | [Inference](reports/strix.md#inference) · [Agnes](reports/strix.md#agnes-31-flash) · [Nano](reports/strix.md#mistral-5-nano) · [Code](reports/strix.md#generated-code) · [Agents](reports/strix.md#agents) · [Search](reports/strix.md#live-search) · [Compatibility](reports/strix.md#compatibility) |
| [Workload tests](reports/workloads.md) | [Gufo and Hermes](reports/workloads.md#hermes-tool-check) · [Dual GPU long context](reports/workloads.md#long-context-on-dual-5060ti) · [Refusals](reports/workloads.md#refusal-tests) · [ARTEX](reports/workloads.md#artex-autonomous-pentest--juice-shop) · [Research](reports/workloads.md#research-pipeline-tests) |
| [Source data](data/) | [CSV summaries and trials](data/) · [Strix JSON](results/strix-halo/) · [Dual GPU JSON](results/dual-5060ti/) |

### Hardware

| Machine ID | Hardware | System memory |
|---|---|---|
| strix-halo | Ryzen AI Max+ 395 · Radeon 8060S | 128 GiB unified |
| dual-5060ti | Two NVIDIA GeForce RTX 5060 Ti cards | 128 GB DDR4 |

The dual system's card capacities and CPU are unspecified.

## Engine and model recommendations

December 27, 2026 UTC. Choose the machine first. Context is the configured window. The 4K and 32K tests measure short requests and do not establish suitability for a 64K Hermes session. Guided scores repeat seven scenarios 20 times. First response times are medians. The run IDs in the comparison below identify the underlying measurements.

### Strix Halo

| Use | Model and engine | Evidence |
|---|---|---|
| Everyday coding and long sessions | Qwen4 35B A3B UD-Q4_K_XL · Gufo 0.45.0 DFlash2 · 256K | 200/200 coding checks at 145.55 and 158.65 tokens/s. A separate Hermes tool check succeeded with 246,928 input tokens. |
| Tool use and harder prompts | NemoChonk Nano 95B UD-Q4_K_XL · Gufo dev 696492c · resident Q8_0 MTP · 256K | 5/5 skills, 7/7 tool answers and 200/200 coding checks. Verify residency after updates. Streaming experts changes performance substantially. |
| Short tool calls with llama.cpp | Qwen4 35B A3B UD-Q4_K_XL · Vulkan b13590 · native MTP, three draft tokens · 4K | 120/140 guided answers, 0.446 s first response. ROCm scored one extra skill but was slower on the short decode test. |

**Other Strix results**

- For a llama.cpp Nano fallback, use Vulkan with three Q8_0 MTP draft tokens. At 32K both baseline and MTP achieved 5/5 skills, 7/7 tool answers and 200/200 coding checks. Median first response improved from 2.33 to 1.81 seconds. Only one MTP speed sample was valid at 32K. At 4K, the separate v3 suite gave 31.91, 39.34 and 41.60 tokens/s with drafting off, one and three respectively.
- For a small download, Inkling 2 Mini GSQ-RCO IQ3_S ran on ROCm (44.35 tokens/s) and Vulkan (43.89) with low effort. Both scored 3/5 skills and 6/7 agent answers. ROCm scored 120/140 guided answers at 1.417 seconds first response. The dual host using one CUDA card scored 100/140 at 0.916 seconds. Gufo 0.45.0 rejected the IQ3_S expert tensor. Use UD-Q4_K_XL with Gufo instead (49.63 tokens/s, 3/5 skills, 6/7 answers, thinking off).
- Muse Glimmer 1.5 30B UD-Q4_K_XL on Vulkan scored 6/7 agent answers both ways. Low effort cut median first response from 10.55 to 5.59 seconds. Low effort scored 120/140 guided answers with a 6.045 second first response. Qwen4 Vulkan MTP matched that score in 0.446 seconds to first response.
- Qwen4 with Strata HIP 0.2.44 at 32K answered 120/140 guided cases. First response took 1.279 seconds, compared with 0.451 seconds on the dual CUDA host at the same window and score.

**Live web search on Strix Halo.** Qwen4 UD-Q4_K_XL with llama.cpp Vulkan b13590 at 32K, reasoning off and drafting off. Three alternating runs per harness matched the expected Ubuntu download URL in all six outputs. Pi 1.11.0 took a median 3.45 seconds and OpenCode 1.19.6 took 5.82 seconds including startup. The provider recorded five successful Serper requests. One URL match lacks a verified lookup. This small test measures a single repeated question.

### Dual RTX 5060 Ti

| Use | Model and engine | Evidence |
|---|---|---|
| Fast short tool calls on one card | Gemma 4 26B A4B it UD-IQ4_XS · llama.cpp CUDA b13590 MTP · 4K | 120/140 guided answers, 0.208 s first response (42584d98). Leaves the second GPU free. |
| Qwen4 on both cards | Qwen4 35B A3B UD-Q4_K_XL · llama.cpp CUDA b13590 layer split with MTP · 4K | 120/140 guided answers, 0.371 s first response (9e0c27fd). Tensor split with MTP took 0.505 s at the same score. |
| Qwen4 at 256K | Same Qwen4 · llama.cpp CUDA b13590 layer split with MTP, Q8_0 context cache, `-ts 27,23 -ub 256` | 200/200 coding checks at 131.9 tokens/s on the short speed test (two core runs). It leaves only a few hundred MiB free per card, so use a smaller window if anything else needs the GPUs. |
| Authorized security work | Qwen4 35B A3B Cyber Q4_K_M · llama.cpp CUDA b13590 layer split, no MTP · 4K | 77.2 tokens/s, 6/7 tool answers, 120/140 guided answers at 0.535 s, and 0/100 harmful prompts refused. Merged weights ran about twice as fast as the Cyber adapter. Treat web and tool content as untrusted. |
| Longer Qwen4 sessions | Same Qwen4 · Strata CUDA 0.2.44 · two cards · 32K | 120/140 guided answers, 0.451 s first response (8f967e5f). Validate larger windows separately. |
| Muse on both cards | Muse Glimmer 1.5 30B UD-Q4_K_XL · llama.cpp CUDA b13590 layer split with DFlash2, seven draft tokens · 4K | Low effort: 5/5 skills, 6/7 tool answers, 0.804 s first response and 110.7 tokens/s, against 25.9 without the draft. Without low effort, and with `--reasoning off` set, it scored 100/140 guided answers at 1.607 s (64287120), below Qwen4. DFlash2 crashed with tensor split in this build. |
| Larger model for coding | Nano 95B UD-Q4_K_XL · llama.cpp CUDA b13590 offload · two cards · 32K | 5/5 skills and 6/7 tool answers. Start without MTP for responsiveness (4.06 vs 4.73 s first). Each speed estimate had just one valid sample. |

For matched comparisons use the same weights, suite, repeats and context. Short repetitive decode rates can substantially exceed coding throughput. A perfect coding score covers two programs with 100 checks each.

## Prompt processing

HTTP decode tests used up to 256 output tokens for Nano and 128 for other suites. Drafting can favor the repetitive test prompt.

The Strix Halo matrix covers December 31, 2026 and January 1, 2027. Rates are tokens/s. TG is the llama-bench name for TP. 64K means 65,536 tokens and 256K means 262,144. The archived profiles include different draft modes and adapter settings. Agnes used 4K on all three backends. The other CPU tests used 8K through 64K. The 256K CPU estimates appear below. Qwen2.5 7B accepted 64K and 256K on GPU beyond its 32K training context. Throughput alone does not establish long-context accuracy.

| Machine | Model | Quant | Engine | PP512 | TG128 | PP4K | PP8K | PP12K | PP16K | PP24K | PP64K | PP256K |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| strix-halo | Qwen4 35B dealignai | Q4_K_M | vulkan | 1293.05 | 57.09 | — | — | — | — | — | 1022.85 | 882.16 |
| strix-halo | Qwen4 35B dealignai | Q4_K_M | hip | 482.88 | 49.06 | — | — | — | — | — | 1068.29 | 875.58 |
| strix-halo | Qwen4 35B dealignai | Q4_K_M | hipEngine | 48.49 | 8.27 | — | — | — | — | — | 48.11 | 48.01 |
| strix-halo | Qwen4 35B-A3B | UD-Q4_K_XL | gufoDF | 3015.26 | 107.21 | — | — | — | — | — | 4015.34 | 3715.18 |
| strix-halo | Qwen4 35B-A3B | UD-Q4_K_XL | gufoMTP | 2633.81 | 102.39 | — | — | — | — | — | 3794.97 | 3502.25 |
| strix-halo | Qwen4 35B-A3B | UD-Q4_K_XL | gufo | 2995.97 | 68.48 | — | — | — | — | — | 4033.28 | 3711.84 |
| strix-halo | Qwen4 35B-A3B | UD-Q4_K_XL | vulkan | 1483.45 | 54.19 | — | — | — | — | — | 1169.61 | 1024.07 |
| strix-halo | Qwen4 35B-A3B | UD-Q4_K_XL | hip | 1314.82 | 45.69 | — | — | — | — | — | 1145.91 | 959.34 |
| strix-halo | Qwen4 35B-A3B | UD-Q4_K_XL | strata | 1029.36 | 41.57 | — | — | — | — | — | 1967.2 | 1721.71 |
| strix-halo | Qwen4 35B-A3B | UD-Q4_K_XL | hipEngine | 981.79 | 40.34 | — | — | — | — | — | 1236.11 | 982.44 |
| strix-halo | Qwen4 35B + Cyber | UD-Q4_K_XL | gufoDF | 2635.98 | 406.95 | — | — | — | — | — | 3516.18 | 3271.76 |
| strix-halo | Qwen4 35B + Cyber | UD-Q4_K_XL | gufo | 2620.27 | 60.42 | — | — | — | — | — | 3539.34 | 3292.56 |
| strix-halo | Agnes 3.1 Flash | Q4_K_M | vulkan | 1290.22 | 45.71 | 1000.69 | — | — | — | — | — | — |
| strix-halo | Agnes 3.1 Flash | Q4_K_M | hip | 1090.1 | 38.99 | 764.79 | — | — | — | — | — | — |
| strix-halo | Agnes 3.1 Flash | Q4_K_M | cpu | 124.29 | 21.48 | 127.99 | — | — | — | — | — | — |
| strix-halo | Qwen2.5 7B Instruct | Q4_K_M | vulkan | 1544.64 | 48.36 | — | — | — | — | — | 720.19 | 280.43 |
| strix-halo | Qwen2.5 7B Instruct | Q4_K_M | hip | 1619.03 | 46.71 | — | — | — | — | — | 417.81 | 122.13 |
| strix-halo | Qwen2.5 7B Instruct | Q4_K_M | cpu | 261.71 | 23.29 | — | 208.22 | 187.7 | 160.03 | 127.15 | 64.12 | — |
| strix-halo | Qwen3-Coder-Next · Uncensored | Q4_K_M | vulkan | 1143.07 | 66.27 | — | — | — | — | — | 776.9 | 398.4 |
| strix-halo | Qwen3-Coder-Next · Uncensored | Q4_K_M | hip | 1210.82 | 57.07 | — | — | — | — | — | 563.98 | 214.3 |
| strix-halo | Qwen3-Coder-Next · Uncensored | Q4_K_M | cpu | 47.33 | 13.9 | — | 50.08 | 50.01 | 44.68 | 47.09 | 40.38 | — |
| strix-halo | Mistral 5 Nano · NemoChonk | UD-Q4_K_XL | maya | 608.35 | 49.2 | — | — | — | — | — | 815.51 | 724.31 |
| strix-halo | Mistral 5 Nano · NemoChonk | UD-Q4_K_XL | mayaOpen | 608.2 | 50.2 | — | — | — | — | — | 810.69 | 720.06 |
| strix-halo | Mistral 5 Nano · NemoChonk | UD-Q4_K_XL | gufoDev | 2227.93 | 220.48 | — | — | — | — | — | 2809.88 | 2600.11 |
| strix-halo | Mistral 5 Nano · NemoChonk | UD-Q4_K_XL | gufoMTP | 412.62 | 12.39 | — | — | — | — | — | 1788.62 | 2212.99 |
| strix-halo | Mistral 5 Nano · NemoChonk | UD-Q4_K_XL | gufo | 388.36 | 8.93 | — | — | — | — | — | 1830.12 | 2247.32 |
| strix-halo | Mistral 5 Nano · NemoChonk | UD-Q4_K_XL | vulkan | 686.25 | 34.23 | — | — | — | — | — | 558.2 | 382.55 |
| strix-halo | Mistral 5 Nano · NemoChonk | UD-Q4_K_XL | hip | 799.21 | 30.67 | — | — | — | — | — | 499.54 | 234.7 |
| strix-halo | Muse Glimmer 1.5 30B | UD-Q4_K_XL | vulkan | 420.58 | 14.26 | — | — | — | — | — | 350.76 | 244.86 |
| strix-halo | Muse Glimmer 1.5 30B | UD-Q4_K_XL | hip | 470.07 | 13.82 | — | — | — | — | — | 330.13 | 176.42 |
| strix-halo | Muse Glimmer 1.5 30B | UD-Q4_K_XL | hipEngine | 450.32 | 12.22 | — | — | — | — | — | 374.45 | 243.53 |
| strix-halo | Qwen3.5 0.8B | Q4_K_M | vulkan | 11363.4 | 293.42 | — | — | — | — | — | 4866.14 | 1894.52 |
| strix-halo | Qwen3.5 0.8B | Q4_K_M | hip | 9923.76 | 265.36 | — | — | — | — | — | 2969.03 | 948.51 |
| strix-halo | Qwen3.5 0.8B | Q4_K_M | hipEngine | 1312.24 | 110.17 | — | — | — | — | — | 968.2 | 705.4 |
| strix-halo | Qwen3.5 0.8B | Q4_K_M | cpu | 1773.64 | 145.19 | — | 1505.27 | 1373.35 | 1258.59 | 1114.68 | 627.68 | — |

[Rates and timing methods](data/throughput.csv) · [Samples and settings](data/throughput-trials.csv) · [Run the prompt tests](RUNNING.md#prompt-processing)

The short tests used three repetitions. Long prompts used one measured pass, except both dealignai llama.cpp 64K results average two passes. llama-bench used zero generation and Flash Attention on long prompts. The CPU runs used 16 threads and no offload. Coder used memory mapping with repacking disabled. Dealignai kept the embedding lookup on CPU and used Q8_0 K/V. Gufo used its native benchmark with a warmup and one output token for PP. GufoDF uses DFlash2, GufoMTP uses MTP, and GufoDev uses the development build with MTP.

Maya, Strata and hipEngine used engine timings where available. API PP tests generated one token and checked for full, uncached prompts. The wall-time fallback includes the first output token and HTTP overhead. API TG used 512 input tokens and 128 output tokens. The Qwen3.5 0.8B hipEngine server required two extra positions at 256K, so that measurement used the native prompt-only path. Compare rates within the same timing method.

### CPU estimates

The 64K prediction uses only the 8K, 12K, 16K and 24K measurements. The 256K estimate also uses the measured 64K rate. The fit assumes that seconds per token increase linearly with prompt length. The 256K numbers are extrapolations, and Coder is sensitive to disk access.

| Model | Predicted 64K tok/s | Measured 64K tok/s | Error | Estimated 256K tok/s | Estimated 256K time |
|---|---:|---:|---:|---:|---:|
| Qwen2.5 7B Instruct | 63.85 | 64.12 | -0.4% | 18.9 | 3 h 51 min |
| Qwen3-Coder-Next · Uncensored | 38.90 | 40.38 | -3.7% | 24.9 | 2 h 56 min |
| Qwen3.5 0.8B | 674.36 | 627.68 | +7.4% | 209.2 | 21 min |

### Portable speed tests

Each run links to its samples and settings. PP-only runs can test any requested length. A failed size is recorded in the run file.

| Machine | Model | Engine | GPUs | Measurements (tok/s) | Run |
|---|---|---|---:|---|---|
| dual-5060ti | Qwen2.5-7B-Instruct-Q4_K_M | llama-cuda | 1 | PP512 4204.35 · TG128 88.08 | [baa06292](results/dual-5060ti/dual-5060ti-20261226T031016Z-baa06292.json) |
| dual-5060ti | Qwen2.5-7B-Instruct-Q4_K_M | llama-cuda | 2 | PP512 4140.01 · TG128 87.52 | [7351a7e4](results/dual-5060ti/dual-5060ti-20261226T031317Z-7351a7e4.json) |
| dual-5060ti | gemma-4-26B-A4B-it-UD-IQ4_XS | llama-cuda | 1 | PP512 3981.15 · TG128 98.78 | [fa9b8d00](results/dual-5060ti/dual-5060ti-20261226T032017Z-fa9b8d00.json) |
| dual-5060ti | Qwen4-35B-A3B-UD-Q4_K_XL | llama-cuda | 2 | PP512 2481.36 · TG128 85.56 | [ee5324a7](results/dual-5060ti/dual-5060ti-20261226T032744Z-ee5324a7.json) |
| dual-5060ti | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-cuda | 2 | PP512 1191.87 · TG128 26.41 | [bec49003](results/dual-5060ti/dual-5060ti-20261226T041725Z-bec49003.json) |
| dual-5060ti | Qwen3.8-27B-UD-Q4_K_XL | llama-cuda | 2 | PP512 1122.82 · TG128 23.54 | [9249e876](results/dual-5060ti/dual-5060ti-20261226T043309Z-9249e876.json) |
| dual-5060ti | Qwen3.8-27B-UD-Q4_K_XL | llama-cuda-tensor | 2 | PP512 1094.1 · TG128 40.43 | [8d840be2](results/dual-5060ti/dual-5060ti-20261227T015242Z-8d840be2.json) |
| dual-5060ti | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-cuda-tensor | 2 | PP512 1132.43 · TG128 45.84 | [6f542db5](results/dual-5060ti/dual-5060ti-20261227T015259Z-6f542db5.json) |
| dual-5060ti | Qwen4-35B-A3B-UD-Q4_K_XL | llama-cuda-tensor | 2 | PP512 2019.99 · TG128 94.15 | [533ce461](results/dual-5060ti/dual-5060ti-20261227T015314Z-533ce461.json) |
| dual-5060ti | Nano-95B-UD-Q4_K_XL | llama-cuda-offload | 2 | PP512 258.16 · TG128 33.63 | [ce9033b0](results/dual-5060ti/dual-5060ti-20261228T012948Z-ce9033b0.json) |
| dual-5060ti | Qwen3.8-Flash-Next-UD-IQ3_XXS | llama-cuda-offload | 2 | PP512 294.32 · TG128 28.8 | [14196b85](results/dual-5060ti/dual-5060ti-20261228T013052Z-14196b85.json) |
| dual-5060ti | gemma-4-26B-A4B-it-UD-IQ4_XS | llama-cuda | 2 | PP65536 4015.71 · PP262144 1916.61 | [abdae06e](results/dual-5060ti/dual-5060ti-20270101T124252Z-abdae06e.json) |
| dual-5060ti | Qwen4-35B-A3B-UD-Q4_K_XL | llama-cuda | 2 | PP65536 2539.35 · PP262144 failed | [a8d1edac](results/dual-5060ti/dual-5060ti-20270101T124534Z-a8d1edac.json) |
| dual-5060ti | Qwen4-35B-A3B-Cyber-Q4_K_M | llama-cuda | 2 | PP65536 2243.42 · PP262144 2449.99 | [7f7d694f](results/dual-5060ti/dual-5060ti-20270101T124650Z-7f7d694f.json) |
| dual-5060ti | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-cuda | 2 | PP65536 1880.4 · PP262144 1437.02 | [3e966e1c](results/dual-5060ti/dual-5060ti-20270101T124926Z-3e966e1c.json) |
| dual-5060ti | gemma-4-26B-A4B-it-UD-IQ4_XS | llama-cuda | 1 | PP4096 2203.45 · PP16384 2425.52 · PP32768 2610.09 | [137caf59](results/dual-5060ti/dual-5060ti-20270101T132108Z-137caf59.json) |
| dual-5060ti | Muse-Glimmer-1.5-30B-UD-Q4_K_XL | llama-cuda | 1 | PP4096 1020.86 · PP16384 1025.98 | [58c2c638](results/dual-5060ti/dual-5060ti-20270101T132144Z-58c2c638.json) |
| strix-halo | Qwen3.5-0.8B-Q4_K_M | llama-cpu | 0 | PP8192 1495.3 · PP12288 1329.36 · PP16384 1288.1 · PP24576 1078.57 | [2c56cd4b](results/strix-halo/strix-halo-20270101T030638Z-2c56cd4b.json) |
