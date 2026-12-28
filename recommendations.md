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
