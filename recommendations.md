## Engine and model recommendations

December 27, 2026 UTC. Choose the machine first. Context is the configured window. The 4K and 32K tests measure short requests and do not establish suitability for a 64K Hermes session. Guided scores repeat seven scenarios 20 times. First response times are medians. The run IDs in the comparison below identify the underlying measurements.

### Strix Halo

| Use | Model and engine | Evidence |
|---|---|---|
| Everyday coding and long sessions | Qwen4 35B A3B UD-Q4_K_XL · Gufo 0.45.0 DFlash2 · 256K | 200/200 coding checks at 145.55 and 158.65 tokens/s. A separate Hermes tool check succeeded with 246,928 input tokens. |
| Tool use and harder prompts | NemoChonk Nano 95B UD-Q4_K_XL · Gufo dev 696492c · resident Q8_0 MTP · 256K | 5/5 skills, 7/7 tool answers and 200/200 coding checks. Verify residency after updates. Streaming experts changes performance substantially. |
| Short tool calls with llama.cpp | Qwen4 35B A3B UD-Q4_K_XL · Vulkan b13590 · native MTP, three draft tokens · 4K | 120/140 guided answers, 0.446 s first response. ROCm scored one extra skill but was slower on the short decode test. |

### Dual RTX 5060 Ti

| Use | Model and engine | Evidence |
|---|---|---|
| Fast short tool calls on one card | Gemma 4 26B A4B it UD-IQ4_XS · llama.cpp CUDA b13590 MTP · 4K | 120/140 guided answers, 0.208 s first response (42584d98). Leaves the second GPU free. |
| Qwen4 on both cards | Qwen4 35B A3B UD-Q4_K_XL · llama.cpp CUDA b13590 layer split with MTP · 4K | 120/140 guided answers, 0.371 s first response (9e0c27fd). Tensor split with MTP took 0.505 s at the same score. |
| Longer Qwen4 sessions | Same Qwen4 · Strata CUDA 0.2.44 · two cards · 32K | 120/140 guided answers, 0.451 s first response (8f967e5f). Validate larger windows separately. |
| Larger model for coding | Nano 95B UD-Q4_K_XL · llama.cpp CUDA b13590 offload · two cards · 32K | 5/5 skills and 6/7 tool answers. Start without MTP for responsiveness (4.06 vs 4.73 s first). Each speed estimate had just one valid sample. |

For matched comparisons use the same weights, suite, repeats and context. Short repetitive decode rates can substantially exceed coding throughput. A perfect coding score covers two programs with 100 checks each.
