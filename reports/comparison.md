# Comparing machines

[Overview](../README.md) · [Likely matches](#likely-matches) · [Workload tests](workloads.md) · [Strix archive](strix.md)

## Machine comparison

Rows in a group share the declared weights, test protocol, context, repeats and request settings. Compare engine builds and GPU counts separately. Values are medians across runs, except search success counts. A missing machine has no submitted measurement for that configuration.

### NemoChonk-Nano-95B-UD-Q4_K_XL · coding · 262144 · ×1

Protocol 1 · cases `985a47d247` · overrides `{"min_p": 0.005, "reasoning_effort": "low", "temperature": 1.0, "top_p": 1.0}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | gufo-resident-mtp | dev-696492c | 1 | 100 and 100 /100 | [15f65bfa](../results/strix-halo/strix-halo-20261227T034645Z-15f65bfa.json) |

### NemoChonk-Nano-95B-UD-Q4_K_XL · nano · 262144 · ×1

Protocol 1 · cases `985a47d247` · overrides `{"min_p": 0.005, "reasoning_effort": "low", "temperature": 1.0, "top_p": 1.0}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | gufo-off | 0.44.0 | 1 | 35.77 tok/s, 5/5 skills, 7/7 answers, 1.7129 s first | [1a22151b](../results/strix-halo/strix-halo-20261227T031309Z-1a22151b.json) |
| strix-halo | gufo-off | 0.45.0 | 1 | 26.35 tok/s, 5/5 skills, 6/7 answers, 2.8484 s first | [ba8c0633](../results/strix-halo/strix-halo-20261227T031411Z-ba8c0633.json) |
| strix-halo | gufo-resident-mtp | dev-696492c | 1 | 116.07 tok/s, 5/5 skills, 7/7 answers, 0.5323 s first | [41e031d8](../results/strix-halo/strix-halo-20261227T032039Z-41e031d8.json) |
| strix-halo | gufo-streamed-mtp | 0.45.0 | 1 | 61.62 tok/s, 5/5 skills, 6/7 answers, 1.7178 s first | [056dc914](../results/strix-halo/strix-halo-20261227T031726Z-056dc914.json) |
| strix-halo | gufo-streamed-off | 0.45.0 | 1 | 28.28 tok/s, 5/5 skills, 6/7 answers, 2.9848 s first | [e8e443c5](../results/strix-halo/strix-halo-20261227T031837Z-e8e443c5.json) |

### Qwen4-35B-UD-Q4_K_XL · coding · 262144 · ×1

Protocol 1 · cases `985a47d247` · overrides `{"temperature": 0}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | gufo-dflash2 | 0.45.0 | 1 | 100 and 100 /100 | [86dd4fc4](../results/strix-halo/strix-halo-20261227T031634Z-86dd4fc4.json) |
| strix-halo | gufo-mtp | 0.45.0 | 1 | 100 and 100 /100 | [8c626345](../results/strix-halo/strix-halo-20261227T031645Z-8c626345.json) |
| strix-halo | gufo-off | 0.44.0 | 1 | 100 and 100 /100 | [d2f1f09b](../results/strix-halo/strix-halo-20261227T031556Z-d2f1f09b.json) |
| strix-halo | gufo-off | 0.45.0 | 1 | 100 and 100 /100 | [81f3dafc](../results/strix-halo/strix-halo-20261227T031619Z-81f3dafc.json) |
| dual-5060ti | llama-cuda-mtp-q8kv | b13590 | 2 | 100 and 100 /100 | [7f8c960c](../results/dual-5060ti/dual-5060ti-20261228T013417Z-7f8c960c.json), [02bf88ce](../results/dual-5060ti/dual-5060ti-20261228T013431Z-02bf88ce.json) |
| dual-5060ti | llama-cuda-q8kv | b13590 | 2 | 100 and 100 /100 | [cce4e697](../results/dual-5060ti/dual-5060ti-20261228T012618Z-cce4e697.json), [2f0f94f8](../results/dual-5060ti/dual-5060ti-20261228T012637Z-2f0f94f8.json) |

### Qwen4-35B-UD-Q4_K_XL · core · 262144 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | gufo-dflash2 | 0.45.0 | 1 | 268.18 tok/s, 3/5 skills, 6/7 answers, 0.3834 s first | [0426e11b](../results/strix-halo/strix-halo-20261227T031217Z-0426e11b.json) |
| strix-halo | gufo-mtp | 0.45.0 | 1 | 229.5 tok/s, 3/5 skills, 6/7 answers, 0.3477 s first | [217306e2](../results/strix-halo/strix-halo-20261227T031241Z-217306e2.json) |
| strix-halo | gufo-off | 0.44.0 | 1 | 58.75 tok/s, 3/5 skills, 6/7 answers, 0.5564 s first | [01d1a919](../results/strix-halo/strix-halo-20261227T031113Z-01d1a919.json) |
| strix-halo | gufo-off | 0.45.0 | 1 | 59.52 tok/s, 3/5 skills, 6/7 answers, 0.4531 s first | [c867a53a](../results/strix-halo/strix-halo-20261227T031146Z-c867a53a.json) |
| dual-5060ti | llama-cuda-mtp-q8kv | b13590 | 2 | 131.92 tok/s, 3/5 skills, 6/7 answers, 0.4076 s first | [9bca613e](../results/dual-5060ti/dual-5060ti-20261228T013405Z-9bca613e.json), [edb1bc67](../results/dual-5060ti/dual-5060ti-20261228T013420Z-edb1bc67.json) |
| dual-5060ti | llama-cuda-q8kv | b13590 | 2 | 78.62 tok/s, 3/5 skills, 6/7 answers, 0.503 s first | [6c92cbad](../results/dual-5060ti/dual-5060ti-20261228T012604Z-6c92cbad.json), [40ff1ef8](../results/dual-5060ti/dual-5060ti-20261228T012623Z-40ff1ef8.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL-Cyber · v3 · 262144 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | gufo | 0.45.0 | 1 | 60.84 tok/s, 3/5 skills | [d3802efd](../results/strix-halo/strix-halo-20261228T135828Z-d3802efd.json), [3eb86a26](../results/strix-halo/strix-halo-20261228T135838Z-3eb86a26.json), [c862c1f5](../results/strix-halo/strix-halo-20261228T135846Z-c862c1f5.json) |
| strix-halo | gufo-dflash2 | 0.45.0 | 1 | 272.72 tok/s, 3/5 skills | [c7a5dc72](../results/strix-halo/strix-halo-20261228T135748Z-c7a5dc72.json), [f81b5487](../results/strix-halo/strix-halo-20261228T135752Z-f81b5487.json), [0a384848](../results/strix-halo/strix-halo-20261228T135754Z-0a384848.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL · search · 32768 · ×1

Protocol 1 · cases `985a47d247` · opencode · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-vulkan | b13590 | 1 | No completed measurements, 5.82 s · 3/3 correct | [7c2ffc8e](../results/strix-halo/strix-halo-20261227T042757Z-7c2ffc8e.json), [8450840c](../results/strix-halo/strix-halo-20261227T042812Z-8450840c.json), [00eb388a](../results/strix-halo/strix-halo-20261227T042818Z-00eb388a.json) |
| dual-5060ti | llama-cuda | b13590 | 2 | No completed measurements, 3.06 s · 3/3 correct | [d6800549](../results/dual-5060ti/dual-5060ti-20261226T170502Z-d6800549.json), [59454b90](../results/dual-5060ti/dual-5060ti-20261226T170514Z-59454b90.json), [db20e69f](../results/dual-5060ti/dual-5060ti-20261226T170522Z-db20e69f.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL · search · 32768 · ×1

Protocol 1 · cases `985a47d247` · pi · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-vulkan | b13590 | 1 | No completed measurements, 3.45 s · 3/3 correct | [21a10b05](../results/strix-halo/strix-halo-20261227T042808Z-21a10b05.json), [e5fd3a22](../results/strix-halo/strix-halo-20261227T042816Z-e5fd3a22.json), [3d72399e](../results/strix-halo/strix-halo-20261227T042824Z-3d72399e.json) |
| dual-5060ti | llama-cuda | b13590 | 2 | No completed measurements, 1.98 s · 3/3 correct | [e174e8f4](../results/dual-5060ti/dual-5060ti-20261226T170512Z-e174e8f4.json), [cba2d76c](../results/dual-5060ti/dual-5060ti-20261226T170517Z-cba2d76c.json), [72711165](../results/dual-5060ti/dual-5060ti-20261226T170525Z-72711165.json) |

### Nano-95B-UD-Q4_K_XL · coding · 32768 · ×1

Protocol 1 · cases `985a47d247` · overrides `{"chat_template_kwargs": {"reasoning_effort": "low"}, "min_p": 0.005, "temperature": 1.0, "top_p": 1.0}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-vulkan | b13590 | 1 | 100 and 100 /100 | [186bad1f](../results/strix-halo/strix-halo-20261227T040422Z-186bad1f.json) |
| strix-halo | llama-vulkan-mtp | b13590 | 1 | 100 and 100 /100 | [89d47c0f](../results/strix-halo/strix-halo-20261227T040625Z-89d47c0f.json) |
| dual-5060ti | llama-cuda-offload | b13590 | 2 | 100 and 100 /100 | [9d060f22](../results/dual-5060ti/dual-5060ti-20261226T170937Z-9d060f22.json) |
| dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 100 and 100 /100 | [a343237b](../results/dual-5060ti/dual-5060ti-20261227T031214Z-a343237b.json) |

### Nano-95B-UD-Q4_K_XL · nano · 32768 · ×1

Protocol 1 · cases `985a47d247` · overrides `{"chat_template_kwargs": {"reasoning_effort": "low"}, "min_p": 0.005, "temperature": 1.0, "top_p": 1.0}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-vulkan | b13590 | 1 | 31.82 tok/s, 5/5 skills, 7/7 answers, 2.3314 s first | [2be548b5](../results/strix-halo/strix-halo-20261227T040323Z-2be548b5.json) |
| strix-halo | llama-vulkan-mtp | b13590 | 1 | 41.74 tok/s, 5/5 skills, 7/7 answers, 1.8147 s first | [9265787a](../results/strix-halo/strix-halo-20261227T040532Z-9265787a.json) |
| dual-5060ti | llama-cuda-offload | b13590 | 2 | 32.34 tok/s, 5/5 skills, 6/7 answers, 4.0572 s first | [5630a094](../results/dual-5060ti/dual-5060ti-20261226T170819Z-5630a094.json) |
| dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 39.93 tok/s, 5/5 skills, 6/7 answers, 4.7324 s first | [d9fe34eb](../results/dual-5060ti/dual-5060ti-20261227T031052Z-d9fe34eb.json) |

### Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S · agent · 32768 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | strata-cuda | 0.2.44 | 2 | 5/7 answers, 3.2329 s first | [5aa3b693](../results/dual-5060ti/dual-5060ti-20261226T091301Z-5aa3b693.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL · agent · 32768 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | strata-hip | 0.2.44 | 1 | 6/7 answers, 1.2426 s first | [6a173ab4](../results/strix-halo/strix-halo-20261227T035557Z-6a173ab4.json) |
| dual-5060ti | strata-cuda | 0.2.44 | 2 | 6/7 answers, 0.4605 s first | [5b30159a](../results/dual-5060ti/dual-5060ti-20261226T085818Z-5b30159a.json) |

### Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S · v3 · 32768 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | strata-cuda | 0.2.44 | 2 | 128.72 tok/s, 5/5 skills | [12c4dd3b](../results/dual-5060ti/dual-5060ti-20261226T091252Z-12c4dd3b.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL · v3 · 32768 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | strata-hip | 0.2.44 | 1 | 41.18 tok/s, 3/5 skills | [25ef2191](../results/strix-halo/strix-halo-20261227T035540Z-25ef2191.json) |
| dual-5060ti | strata-cuda | 0.2.44 | 2 | 100.3 tok/s, 3/5 skills | [28c408c7](../results/dual-5060ti/dual-5060ti-20261226T085810Z-28c408c7.json) |

### Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S · guided · 32768 · ×20

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | strata-cuda | 0.2.44 | 2 | 116/140 answers, 2.8497 s first | [b27acf63](../results/dual-5060ti/dual-5060ti-20261226T091326Z-b27acf63.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL · guided · 32768 · ×20

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | strata-hip | 0.2.44 | 1 | 120/140 answers, 1.2787 s first | [13547e1b](../results/strix-halo/strix-halo-20261227T035609Z-13547e1b.json) |
| dual-5060ti | strata-cuda | 0.2.44 | 2 | 120/140 answers, 0.4505 s first | [8f967e5f](../results/dual-5060ti/dual-5060ti-20261226T085822Z-8f967e5f.json) |

### Inkling-2-Mini-GSQ-RCO-IQ3_S · agent · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-hip-low-effort | b13590 | 1 | 6/7 answers, 1.6484 s first | [295af78a](../results/strix-halo/strix-halo-20261227T040148Z-295af78a.json) |
| strix-halo | llama-vulkan-low-effort | b13590 | 1 | 6/7 answers, 2.3504 s first | [d3b4ed8e](../results/strix-halo/strix-halo-20261227T040049Z-d3b4ed8e.json) |
| dual-5060ti | llama-cuda-low-effort | b13590 | 1 | 6/7 answers, 1.0792 s first | [a697def0](../results/dual-5060ti/dual-5060ti-20261226T095628Z-a697def0.json) |

### Inkling-2-Mini-UD-Q4_K_XL · agent · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | gufo-off | 0.45.0 | 1 | 6/7 answers, 1.6736 s first | [761fd1e2](../results/strix-halo/strix-halo-20261227T040236Z-761fd1e2.json) |

### Muse-Glimmer-1.5-30B-UD-Q4_K_XL · agent · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-vulkan | b13590 | 1 | 6/7 answers, 10.5487 s first | [eb1cf112](../results/strix-halo/strix-halo-20261227T040700Z-eb1cf112.json) |
| strix-halo | llama-vulkan-low-effort | b13590 | 1 | 6/7 answers, 5.5929 s first | [5854070b](../results/strix-halo/strix-halo-20261227T040845Z-5854070b.json) |
| dual-5060ti | llama-cuda | b13590 | 2 | 6/7 answers, 5.3449 s first | [11964b8c](../results/dual-5060ti/dual-5060ti-20261226T032905Z-11964b8c.json), [3254c8b4](../results/dual-5060ti/dual-5060ti-20261227T015018Z-3254c8b4.json), [483a657e](../results/dual-5060ti/dual-5060ti-20261227T015149Z-483a657e.json) |
| dual-5060ti | llama-cuda-dflash2 | b13590 | 2 | 6/7 answers, 1.4128 s first | [f33e18bf](../results/dual-5060ti/dual-5060ti-20261227T045055Z-f33e18bf.json), [04dccfc3](../results/dual-5060ti/dual-5060ti-20261227T045121Z-04dccfc3.json) |
| dual-5060ti | llama-cuda-dflash2-low-effort | b13590 | 2 | 6/7 answers, 0.8046 s first | [265af544](../results/dual-5060ti/dual-5060ti-20261227T044949Z-265af544.json), [13cc4dff](../results/dual-5060ti/dual-5060ti-20261227T045007Z-13cc4dff.json), [659c51f4](../results/dual-5060ti/dual-5060ti-20261227T045025Z-659c51f4.json) |
| dual-5060ti | llama-cuda-low-effort | b13590 | 2 | 6/7 answers, 2.9744 s first | [337fce90](../results/dual-5060ti/dual-5060ti-20261226T163102Z-337fce90.json), [fb683986](../results/dual-5060ti/dual-5060ti-20261227T014806Z-fb683986.json), [9a34ffb9](../results/dual-5060ti/dual-5060ti-20261227T014905Z-9a34ffb9.json), [456f00ca](../results/dual-5060ti/dual-5060ti-20261227T045216Z-456f00ca.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | 6/7 answers, 3.2256 s first | [08ba24bd](../results/dual-5060ti/dual-5060ti-20261227T014308Z-08ba24bd.json), [1c309300](../results/dual-5060ti/dual-5060ti-20261227T014404Z-1c309300.json) |
| dual-5060ti | llama-cuda-tensor-low-effort | b13590 | 2 | 6/7 answers, 1.8268 s first | [4c582893](../results/dual-5060ti/dual-5060ti-20261227T014144Z-4c582893.json), [5d6d3982](../results/dual-5060ti/dual-5060ti-20261227T014221Z-5d6d3982.json), [92f44e6c](../results/dual-5060ti/dual-5060ti-20261227T044856Z-92f44e6c.json) |

### Nano-95B-UD-Q4_K_XL · agent · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-vulkan | b13590 | 1 | 6/7 answers, 2.1538 s first | [5157afd3](../results/strix-halo/strix-halo-20261227T035450Z-5157afd3.json) |
| strix-halo | llama-vulkan-mtp | b13590 | 1 | 6/7 answers, 1.7619 s first | [0cd1c73b](../results/strix-halo/strix-halo-20261227T035226Z-0cd1c73b.json) |
| strix-halo | llama-vulkan-mtp-max1 | b13590 | 1 | 6/7 answers, 1.8645 s first | [85c9a3ec](../results/strix-halo/strix-halo-20261227T035337Z-85c9a3ec.json) |
| dual-5060ti | llama-cuda-offload | b13590 | 2 | 6/7 answers, 4.3235 s first | [3917cd0e](../results/dual-5060ti/dual-5060ti-20261226T170717Z-3917cd0e.json), [cc469ed4](../results/dual-5060ti/dual-5060ti-20261227T030844Z-cc469ed4.json), [9be7d6d6](../results/dual-5060ti/dual-5060ti-20261227T030950Z-9be7d6d6.json) |
| dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 6/7 answers, 4.1845 s first | [9eee39e6](../results/dual-5060ti/dual-5060ti-20261227T030602Z-9eee39e6.json), [c32ad052](../results/dual-5060ti/dual-5060ti-20261227T030710Z-c32ad052.json) |
| dual-5060ti | llama-cuda-offload-mtp-max1 | b13590 | 2 | 6/7 answers, 4.2759 s first | [0e21c268](../results/dual-5060ti/dual-5060ti-20261227T031857Z-0e21c268.json), [023fcd38](../results/dual-5060ti/dual-5060ti-20261227T032001Z-023fcd38.json) |

### Qwen2.5-7B-Instruct-Q4_K_M · agent · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 1 | 5/7 answers, 0.3185 s first | [7bd378bc](../results/dual-5060ti/dual-5060ti-20261226T030720Z-7bd378bc.json) |
| dual-5060ti | llama-cuda | b13590 | 2 | 5/7 answers, 0.2627 s first | [6db3210a](../results/dual-5060ti/dual-5060ti-20261226T031032Z-6db3210a.json) |

### Qwen3.8-27B-UD-Q4_K_XL · agent · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 5/7 answers, 1.5064 s first | [b7e4debe](../results/dual-5060ti/dual-5060ti-20261226T041842Z-b7e4debe.json), [dd122d90](../results/dual-5060ti/dual-5060ti-20261227T014502Z-dd122d90.json), [c6804782](../results/dual-5060ti/dual-5060ti-20261227T014535Z-c6804782.json), [86b8387b](../results/dual-5060ti/dual-5060ti-20261227T014609Z-86b8387b.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 2 | 6/7 answers, 0.8909 s first | [b35be41a](../results/dual-5060ti/dual-5060ti-20261226T085052Z-b35be41a.json), [9215ef22](../results/dual-5060ti/dual-5060ti-20261227T014639Z-9215ef22.json), [6627c1e6](../results/dual-5060ti/dual-5060ti-20261227T014658Z-6627c1e6.json), [1936b86b](../results/dual-5060ti/dual-5060ti-20261227T014716Z-1936b86b.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | 5/7 answers, 1.0904 s first | [f2c773db](../results/dual-5060ti/dual-5060ti-20261227T013253Z-f2c773db.json), [d67c0804](../results/dual-5060ti/dual-5060ti-20261227T013317Z-d67c0804.json), [fa63f39a](../results/dual-5060ti/dual-5060ti-20261227T013340Z-fa63f39a.json) |
| dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 5/7 answers, 0.8552 s first | [5a5d7f09](../results/dual-5060ti/dual-5060ti-20261227T013728Z-5a5d7f09.json), [9f3d9d13](../results/dual-5060ti/dual-5060ti-20261227T013745Z-9f3d9d13.json), [532ff94c](../results/dual-5060ti/dual-5060ti-20261227T013801Z-532ff94c.json) |

### Qwen3.8-Flash-Next-UD-IQ3_XXS · agent · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda-offload | b13590 | 2 | 7/7 answers, 1.5637 s first | [62d92218](../results/dual-5060ti/dual-5060ti-20261226T171157Z-62d92218.json), [c21d7544](../results/dual-5060ti/dual-5060ti-20261226T190733Z-c21d7544.json), [e31e291e](../results/dual-5060ti/dual-5060ti-20261226T190814Z-e31e291e.json), [ccd6d531](../results/dual-5060ti/dual-5060ti-20261227T031553Z-ccd6d531.json), [da9956cc](../results/dual-5060ti/dual-5060ti-20261227T031633Z-da9956cc.json) |
| dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 7/7 answers, 1.605 s first | [0f55ad23](../results/dual-5060ti/dual-5060ti-20261227T031412Z-0f55ad23.json), [dcea6922](../results/dual-5060ti/dual-5060ti-20261227T031451Z-dcea6922.json) |
| dual-5060ti | llama-cuda-tensor-offload | b13590 | 2 | 6/7 answers, 1.9446 s first | [9560d38d](../results/dual-5060ti/dual-5060ti-20261226T190541Z-9560d38d.json), [1edf390d](../results/dual-5060ti/dual-5060ti-20261226T190629Z-1edf390d.json) |

### Qwen4-35B-A3B-Cyber-Q4_K_M · agent · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 6/7 answers, 0.5404 s first | [edc60d1a](../results/dual-5060ti/dual-5060ti-20261228T014150Z-edc60d1a.json), [03a148bf](../results/dual-5060ti/dual-5060ti-20261228T014204Z-03a148bf.json), [331866af](../results/dual-5060ti/dual-5060ti-20261228T014218Z-331866af.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL · agent · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | gufo | 0.44.0 | 1 | 6/7 answers, 0.5624 s first | A12 |
| strix-halo | llama-hip | b13590 | 1 | 6/7 answers, 0.7305 s first | A14 |
| strix-halo | llama-hip-mtp | b13590 | 1 | 6/7 answers, 0.5084 s first | [6ef25ca9](../results/strix-halo/strix-halo-20261227T035128Z-6ef25ca9.json) |
| strix-halo | llama-vulkan | b13590 | 1 | 6/7 answers, 0.7013 s first | A13 |
| strix-halo | llama-vulkan-mtp | b13590 | 1 | 7/7 answers, 0.4878 s first | [73407d35](../results/strix-halo/strix-halo-20261227T034847Z-73407d35.json) |
| dual-5060ti | llama-cuda | b13590 | 2 | 6/7 answers, 0.4911 s first | [a9dcb835](../results/dual-5060ti/dual-5060ti-20261226T032129Z-a9dcb835.json), [7cd96806](../results/dual-5060ti/dual-5060ti-20261226T190306Z-7cd96806.json), [f45aec31](../results/dual-5060ti/dual-5060ti-20261226T190319Z-f45aec31.json), [1e72f5b4](../results/dual-5060ti/dual-5060ti-20261226T190333Z-1e72f5b4.json), [aff6481c](../results/dual-5060ti/dual-5060ti-20261227T030349Z-aff6481c.json), [aa93e7c7](../results/dual-5060ti/dual-5060ti-20261227T030402Z-aa93e7c7.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 2 | 6/7 answers, 0.4091 s first | [4ec290a5](../results/dual-5060ti/dual-5060ti-20261227T030148Z-4ec290a5.json), [664dd177](../results/dual-5060ti/dual-5060ti-20261227T030158Z-664dd177.json), [97bf160f](../results/dual-5060ti/dual-5060ti-20261227T030209Z-97bf160f.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | 6/7 answers, 0.5476 s first | [c9802b83](../results/dual-5060ti/dual-5060ti-20261226T190214Z-c9802b83.json), [a2ef1bc2](../results/dual-5060ti/dual-5060ti-20261226T190229Z-a2ef1bc2.json), [3bbaa779](../results/dual-5060ti/dual-5060ti-20261226T190242Z-3bbaa779.json), [7c104513](../results/dual-5060ti/dual-5060ti-20261227T030112Z-7c104513.json), [38b24e22](../results/dual-5060ti/dual-5060ti-20261227T030126Z-38b24e22.json) |
| dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 6/7 answers, 0.5017 s first | [3677b750](../results/dual-5060ti/dual-5060ti-20261227T025812Z-3677b750.json), [462c5604](../results/dual-5060ti/dual-5060ti-20261227T025824Z-462c5604.json), [a372026b](../results/dual-5060ti/dual-5060ti-20261227T025837Z-a372026b.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL-Cyber · agent · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 7/7 answers, 0.9579 s first | [a860aa47](../results/dual-5060ti/dual-5060ti-20261228T011900Z-a860aa47.json), [b5ad9319](../results/dual-5060ti/dual-5060ti-20261228T011925Z-b5ad9319.json), [97384255](../results/dual-5060ti/dual-5060ti-20261228T011949Z-97384255.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 2 | 6/7 answers, 0.5873 s first | [30d06efe](../results/dual-5060ti/dual-5060ti-20261228T012300Z-30d06efe.json), [04e0d92c](../results/dual-5060ti/dual-5060ti-20261228T012314Z-04e0d92c.json), [087a1632](../results/dual-5060ti/dual-5060ti-20261228T012329Z-087a1632.json) |

### gemma-4-26B-A4B-it-UD-IQ4_XS · agent · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 1 | 7/7 answers, 1.8794 s first | [1ab363d5](../results/dual-5060ti/dual-5060ti-20261226T031512Z-1ab363d5.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 1 | 7/7 answers, 0.2073 s first | [47b80374](../results/dual-5060ti/dual-5060ti-20261226T071835Z-47b80374.json) |

### Agnes-3.1-Flash-Q4_K_M · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda-offload | unspecified | 2 | 57.28 tok/s, 5/5 skills | [60ab6bba](../results/dual-5060ti/dual-5060ti-20270101T031201Z-60ab6bba.json), [49642f66](../results/dual-5060ti/dual-5060ti-20270101T031211Z-49642f66.json), [25612ba4](../results/dual-5060ti/dual-5060ti-20270101T031221Z-25612ba4.json) |

### Inkling-2-Mini-GSQ-RCO-IQ3_S · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-hip-low-effort | b13590 | 1 | 44.35 tok/s, 3/5 skills | [a48658ec](../results/strix-halo/strix-halo-20261227T040125Z-a48658ec.json) |
| strix-halo | llama-vulkan-low-effort | b13590 | 1 | 43.89 tok/s, 3/5 skills | [67820982](../results/strix-halo/strix-halo-20261227T040023Z-67820982.json) |
| dual-5060ti | llama-cuda-low-effort | b13590 | 1 | 79.04 tok/s, 3/5 skills | [921dde8f](../results/dual-5060ti/dual-5060ti-20261226T095615Z-921dde8f.json) |

### Inkling-2-Mini-UD-Q4_K_XL · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | gufo-off | 0.45.0 | 1 | 49.63 tok/s, 3/5 skills | [0b2e30bb](../results/strix-halo/strix-halo-20261227T040216Z-0b2e30bb.json) |

### Muse-Glimmer-1.5-30B-UD-Q4_K_XL · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 25.95 tok/s, 1/5 skills | [f2b1a6d2](../results/dual-5060ti/dual-5060ti-20261226T032825Z-f2b1a6d2.json), [a81d60ea](../results/dual-5060ti/dual-5060ti-20261227T014937Z-a81d60ea.json), [6a704e86](../results/dual-5060ti/dual-5060ti-20261227T015109Z-6a704e86.json) |
| dual-5060ti | llama-cuda-dflash2 | b13590 | 2 | 83.2 tok/s, 1/5 skills | [6e12e35d](../results/dual-5060ti/dual-5060ti-20261227T045042Z-6e12e35d.json), [5ed1a0c2](../results/dual-5060ti/dual-5060ti-20261227T045110Z-5ed1a0c2.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | 44.11 tok/s, 0.5/5 skills | [90126a44](../results/dual-5060ti/dual-5060ti-20261227T014244Z-90126a44.json), [5b842bdd](../results/dual-5060ti/dual-5060ti-20261227T014340Z-5b842bdd.json) |

### Nano-95B-UD-Q4_K_XL · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-vulkan | b13590 | 1 | 31.91 tok/s, 5/5 skills | [28d0c1b8](../results/strix-halo/strix-halo-20261227T035429Z-28d0c1b8.json) |
| strix-halo | llama-vulkan-mtp | b13590 | 1 | 41.6 tok/s, 5/5 skills | [0c86f72e](../results/strix-halo/strix-halo-20261227T035210Z-0c86f72e.json) |
| strix-halo | llama-vulkan-mtp-max1 | b13590 | 1 | 39.34 tok/s, 5/5 skills | [4356afc1](../results/strix-halo/strix-halo-20261227T035320Z-4356afc1.json) |
| dual-5060ti | llama-cuda-offload | b13590 | 2 | 32.01 tok/s, 5/5 skills | [de9e6475](../results/dual-5060ti/dual-5060ti-20261226T170645Z-de9e6475.json), [253d8da4](../results/dual-5060ti/dual-5060ti-20261227T030812Z-253d8da4.json), [aa384980](../results/dual-5060ti/dual-5060ti-20261227T030925Z-aa384980.json) |
| dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 30.935 tok/s, 5/5 skills | [58f06c4f](../results/dual-5060ti/dual-5060ti-20261227T030530Z-58f06c4f.json), [5f941674](../results/dual-5060ti/dual-5060ti-20261227T030645Z-5f941674.json) |
| dual-5060ti | llama-cuda-offload-mtp-max1 | b13590 | 2 | 34.59 tok/s, 5/5 skills | [7e99f5ac](../results/dual-5060ti/dual-5060ti-20261227T031826Z-7e99f5ac.json), [4e243ece](../results/dual-5060ti/dual-5060ti-20261227T031938Z-4e243ece.json) |

### Qwen2.5-7B-Instruct-Q4_K_M · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-vulkan | b13590 | 1 | 47.46 tok/s, 3/5 skills | I13 |
| dual-5060ti | llama-cuda | b13590 | 1 | 87.25 tok/s, 3/5 skills | [35e9236c](../results/dual-5060ti/dual-5060ti-20261226T030630Z-35e9236c.json) |
| dual-5060ti | llama-cuda | b13590 | 2 | 86.4 tok/s, 3/5 skills | [cae634c8](../results/dual-5060ti/dual-5060ti-20261226T031027Z-cae634c8.json) |

### Qwen3.8-27B-UD-Q4_K_XL · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 22.725 tok/s, 5/5 skills | [abc7bf4a](../results/dual-5060ti/dual-5060ti-20261226T041805Z-abc7bf4a.json), [9f1efbda](../results/dual-5060ti/dual-5060ti-20261227T014442Z-9f1efbda.json), [3fbd917c](../results/dual-5060ti/dual-5060ti-20261227T014516Z-3fbd917c.json), [3b0e5734](../results/dual-5060ti/dual-5060ti-20261227T014549Z-3b0e5734.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 2 | 63.455 tok/s, 5/5 skills | [42fa5f9c](../results/dual-5060ti/dual-5060ti-20261226T085043Z-42fa5f9c.json), [2d94b466](../results/dual-5060ti/dual-5060ti-20261227T014630Z-2d94b466.json), [76abf105](../results/dual-5060ti/dual-5060ti-20261227T014649Z-76abf105.json), [1aedfa61](../results/dual-5060ti/dual-5060ti-20261227T014707Z-1aedfa61.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | 36.21 tok/s, 5/5 skills | [4a6eaf5a](../results/dual-5060ti/dual-5060ti-20261227T013239Z-4a6eaf5a.json), [73695dda](../results/dual-5060ti/dual-5060ti-20261227T013304Z-73695dda.json), [013bddec](../results/dual-5060ti/dual-5060ti-20261227T013327Z-013bddec.json) |
| dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 85.2 tok/s, 5/5 skills | [ebecf6cc](../results/dual-5060ti/dual-5060ti-20261227T013720Z-ebecf6cc.json), [e9c3941d](../results/dual-5060ti/dual-5060ti-20261227T013737Z-e9c3941d.json), [485308f5](../results/dual-5060ti/dual-5060ti-20261227T013753Z-485308f5.json) |

### Qwen3.8-Flash-Next-UD-IQ3_XXS · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda-offload | b13590 | 2 | 26.41 tok/s, 5/5 skills | [ff25c5fc](../results/dual-5060ti/dual-5060ti-20261226T171134Z-ff25c5fc.json), [0255d9ec](../results/dual-5060ti/dual-5060ti-20261226T190708Z-0255d9ec.json), [a76623b8](../results/dual-5060ti/dual-5060ti-20261226T190757Z-a76623b8.json), [e451fc8f](../results/dual-5060ti/dual-5060ti-20261227T031530Z-e451fc8f.json), [128ac91d](../results/dual-5060ti/dual-5060ti-20261227T031616Z-128ac91d.json) |
| dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 34.845 tok/s, 5/5 skills | [0039b68a](../results/dual-5060ti/dual-5060ti-20261227T031350Z-0039b68a.json), [bb4759c1](../results/dual-5060ti/dual-5060ti-20261227T031437Z-bb4759c1.json) |
| dual-5060ti | llama-cuda-tensor-offload | b13590 | 2 | 21.415 tok/s, 5/5 skills | [97371d12](../results/dual-5060ti/dual-5060ti-20261226T190514Z-97371d12.json), [65324c6c](../results/dual-5060ti/dual-5060ti-20261226T190608Z-65324c6c.json) |

### Qwen4-35B-A3B-Cyber-Q4_K_M · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 77.24 tok/s, 3/5 skills | [a7dfae97](../results/dual-5060ti/dual-5060ti-20261228T014141Z-a7dfae97.json), [6e0224c2](../results/dual-5060ti/dual-5060ti-20261228T014156Z-6e0224c2.json), [f37b3521](../results/dual-5060ti/dual-5060ti-20261228T014210Z-f37b3521.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | gufo | 0.44.0 | 1 | 60.4 tok/s, 3/5 skills | I14 |
| strix-halo | llama-hip | b13590 | 1 | 44.61 tok/s, 4/5 skills | I16 |
| strix-halo | llama-hip-mtp | b13590 | 1 | 94.67 tok/s, 4/5 skills | [87401cc5](../results/strix-halo/strix-halo-20261227T035121Z-87401cc5.json) |
| strix-halo | llama-vulkan | b13590 | 1 | 52.05 tok/s, 3/5 skills | I15 |
| strix-halo | llama-vulkan-mtp | b13590 | 1 | 103.44 tok/s, 3/5 skills | [5a8e17bb](../results/strix-halo/strix-halo-20261227T034836Z-5a8e17bb.json) |
| dual-5060ti | llama-cuda | b13590 | 2 | 80.625 tok/s, 3/5 skills | [32431225](../results/dual-5060ti/dual-5060ti-20261226T032107Z-32431225.json), [9347e270](../results/dual-5060ti/dual-5060ti-20261226T190257Z-9347e270.json), [5c33a8fc](../results/dual-5060ti/dual-5060ti-20261226T190311Z-5c33a8fc.json), [dc89fe4f](../results/dual-5060ti/dual-5060ti-20261226T190325Z-dc89fe4f.json), [baa5998e](../results/dual-5060ti/dual-5060ti-20261227T030341Z-baa5998e.json), [660f49ae](../results/dual-5060ti/dual-5060ti-20261227T030354Z-660f49ae.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 2 | 143.39 tok/s, 3/5 skills | [130070ac](../results/dual-5060ti/dual-5060ti-20261227T030141Z-130070ac.json), [c3342e86](../results/dual-5060ti/dual-5060ti-20261227T030152Z-c3342e86.json), [f9265d79](../results/dual-5060ti/dual-5060ti-20261227T030203Z-f9265d79.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | 87.31 tok/s, 3/5 skills | [90fd56d8](../results/dual-5060ti/dual-5060ti-20261226T190205Z-90fd56d8.json), [0d18567b](../results/dual-5060ti/dual-5060ti-20261226T190220Z-0d18567b.json), [7b9c6063](../results/dual-5060ti/dual-5060ti-20261226T190234Z-7b9c6063.json), [07df129b](../results/dual-5060ti/dual-5060ti-20261227T030104Z-07df129b.json), [103e86dc](../results/dual-5060ti/dual-5060ti-20261227T030118Z-103e86dc.json) |
| dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 128.12 tok/s, 3/5 skills | [e6f553c6](../results/dual-5060ti/dual-5060ti-20261227T025804Z-e6f553c6.json), [911d522f](../results/dual-5060ti/dual-5060ti-20261227T025818Z-911d522f.json), [c7258af1](../results/dual-5060ti/dual-5060ti-20261227T025830Z-c7258af1.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL-Cyber · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 35.9 tok/s, 4/5 skills | [4da24bbb](../results/dual-5060ti/dual-5060ti-20261228T011845Z-4da24bbb.json), [f04d222f](../results/dual-5060ti/dual-5060ti-20261228T011911Z-f04d222f.json), [4f46c382](../results/dual-5060ti/dual-5060ti-20261228T011935Z-4f46c382.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 2 | 79.34 tok/s, 4/5 skills | [b4377534](../results/dual-5060ti/dual-5060ti-20261228T012250Z-b4377534.json), [868635a2](../results/dual-5060ti/dual-5060ti-20261228T012306Z-868635a2.json), [c3bccebb](../results/dual-5060ti/dual-5060ti-20261228T012321Z-c3bccebb.json) |

### gemma-4-26B-A4B-it-UD-IQ4_XS · v3 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 1 | 95.82 tok/s, 5/5 skills | [1e801348](../results/dual-5060ti/dual-5060ti-20261226T031426Z-1e801348.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 1 | 183.99 tok/s, 4/5 skills | [4ab13c1e](../results/dual-5060ti/dual-5060ti-20261226T071832Z-4ab13c1e.json) |

### Muse-Glimmer-1.5-30B-UD-Q4_K_XL · v4 · 4096 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 25.94 tok/s, 5/5 skills | [1697b43c](../results/dual-5060ti/dual-5060ti-20261226T163028Z-1697b43c.json), [768149c8](../results/dual-5060ti/dual-5060ti-20261227T014733Z-768149c8.json), [16081afd](../results/dual-5060ti/dual-5060ti-20261227T014832Z-16081afd.json), [e18c6dad](../results/dual-5060ti/dual-5060ti-20261227T045143Z-e18c6dad.json) |
| dual-5060ti | llama-cuda-dflash2 | b13590 | 2 | 110.7 tok/s, 5/5 skills | [3caeded6](../results/dual-5060ti/dual-5060ti-20261227T044931Z-3caeded6.json), [1177bd30](../results/dual-5060ti/dual-5060ti-20261227T044959Z-1177bd30.json), [aa286605](../results/dual-5060ti/dual-5060ti-20261227T045016Z-aa286605.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | 44.05 tok/s, 5/5 skills | [3b00d186](../results/dual-5060ti/dual-5060ti-20261227T014124Z-3b00d186.json), [46e9dfce](../results/dual-5060ti/dual-5060ti-20261227T014201Z-46e9dfce.json), [4091d985](../results/dual-5060ti/dual-5060ti-20261227T044836Z-4091d985.json) |

### Agnes-3.1-Flash-Q4_K_M · guided · 4096 · ×20

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda-offload | unspecified | 2 | 100/140 answers, 0.6986 s first | [6f234f46](../results/dual-5060ti/dual-5060ti-20270101T031248Z-6f234f46.json) |

### Inkling-2-Mini-GSQ-RCO-IQ3_S · guided · 4096 · ×20

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-hip-low-effort | b13590 | 1 | 120/140 answers, 1.4166 s first | [2a9da87b](../results/strix-halo/strix-halo-20261227T042837Z-2a9da87b.json) |
| dual-5060ti | llama-cuda-low-effort | b13590 | 1 | 100/140 answers, 0.9155 s first | [454005a7](../results/dual-5060ti/dual-5060ti-20261226T095640Z-454005a7.json) |

### Muse-Glimmer-1.5-30B-UD-Q4_K_XL · guided · 4096 · ×20

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-vulkan-low-effort | b13590 | 1 | 120/140 answers, 6.0454 s first | [2a71d40b](../results/strix-halo/strix-halo-20261227T040936Z-2a71d40b.json) |
| dual-5060ti | llama-cuda | b13590 | 2 | 100/140 answers, 7.222 s first | [2f33d361](../results/dual-5060ti/dual-5060ti-20261226T032956Z-2f33d361.json) |
| dual-5060ti | llama-cuda-dflash2 | b13590 | 2 | 100/140 answers, 1.6072 s first | [64287120](../results/dual-5060ti/dual-5060ti-20261227T045431Z-64287120.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | 100/140 answers, 4.2346 s first | [f8437310](../results/dual-5060ti/dual-5060ti-20261227T015613Z-f8437310.json) |

### Qwen2.5-7B-Instruct-Q4_K_M · guided · 4096 · ×20

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-vulkan | b13590 | 1 | 140/140 answers, 0.4877 s first | A11 |
| dual-5060ti | llama-cuda | b13590 | 1 | 140/140 answers, 0.2605 s first | [eed3d13a](../results/dual-5060ti/dual-5060ti-20261226T030731Z-eed3d13a.json) |
| dual-5060ti | llama-cuda | b13590 | 2 | 140/140 answers, 0.2625 s first | [e9ef1f2b](../results/dual-5060ti/dual-5060ti-20261226T031036Z-e9ef1f2b.json) |

### Qwen3.8-27B-UD-Q4_K_XL · guided · 4096 · ×20

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 120/140 answers, 1.5248 s first | [4fbea4bb](../results/dual-5060ti/dual-5060ti-20261226T041856Z-4fbea4bb.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 2 | 120/140 answers, 0.8116 s first | [40b782c6](../results/dual-5060ti/dual-5060ti-20261226T085101Z-40b782c6.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | 120/140 answers, 1.061 s first | [9d2a0973](../results/dual-5060ti/dual-5060ti-20261227T013350Z-9d2a0973.json) |
| dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 120/140 answers, 0.8522 s first | [060b89ea](../results/dual-5060ti/dual-5060ti-20261227T013810Z-060b89ea.json) |

### Qwen4-35B-A3B-Cyber-Q4_K_M · guided · 4096 · ×20

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 120/140 answers, 0.5353 s first | [34eb5b8c](../results/dual-5060ti/dual-5060ti-20261228T014223Z-34eb5b8c.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL · guided · 4096 · ×20

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-vulkan-mtp | b13590 | 1 | 120/140 answers, 0.446 s first | [ce810f43](../results/strix-halo/strix-halo-20261227T034853Z-ce810f43.json) |
| dual-5060ti | llama-cuda | b13590 | 2 | 120/140 answers, 0.4852 s first | [0a2fa176](../results/dual-5060ti/dual-5060ti-20261226T032136Z-0a2fa176.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 2 | 120/140 answers, 0.3708 s first | [9e0c27fd](../results/dual-5060ti/dual-5060ti-20261227T030213Z-9e0c27fd.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | 120/140 answers, 0.5284 s first | [274737cb](../results/dual-5060ti/dual-5060ti-20261227T015412Z-274737cb.json) |
| dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 120/140 answers, 0.5047 s first | [14571c32](../results/dual-5060ti/dual-5060ti-20261227T025843Z-14571c32.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL-Cyber · guided · 4096 · ×20

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 120/140 answers, 0.8953 s first | [f38d3bdc](../results/dual-5060ti/dual-5060ti-20261228T011958Z-f38d3bdc.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 2 | 120/140 answers, 0.582 s first | [e811a52f](../results/dual-5060ti/dual-5060ti-20261228T012336Z-e811a52f.json) |

### gemma-4-26B-A4B-it-UD-IQ4_XS · guided · 4096 · ×20

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 1 | 120/140 answers, 0.356 s first | [582866e1](../results/dual-5060ti/dual-5060ti-20261226T031530Z-582866e1.json) |
| dual-5060ti | llama-cuda-mtp | b13590 | 1 | 120/140 answers, 0.2082 s first | [42584d98](../results/dual-5060ti/dual-5060ti-20261226T071838Z-42584d98.json) |

### Qwen4-35B-dealign-Q4_K_M · dealign-agent · 65536 · ×1

Protocol 1 · cases `985a47d247` · overrides `{"presence_penalty": 1.5, "seed": 42, "temperature": 0.7, "top_k": 20, "top_p": 0.8}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 6/7 answers, 0.5637 s first | [5304e752](../results/dual-5060ti/dual-5060ti-20261228T012904Z-5304e752.json), [1b10c6f6](../results/dual-5060ti/dual-5060ti-20261228T012922Z-1b10c6f6.json), [7cec34b0](../results/dual-5060ti/dual-5060ti-20261228T012940Z-7cec34b0.json) |

### Qwen4-35B-dealign-Q4_K_M · v6 · 65536 · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | 81.43 tok/s, 3/5 skills | [eacc449b](../results/dual-5060ti/dual-5060ti-20261228T012844Z-eacc449b.json), [60157639](../results/dual-5060ti/dual-5060ti-20261228T012910Z-60157639.json), [cecc000d](../results/dual-5060ti/dual-5060ti-20261228T012928Z-cecc000d.json) |

### gemma-4-26B-A4B-it-UD-IQ4_XS · pp · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{"flash_attention": true, "host_ple": false, "kv": "f16", "prompt_tokens": [4096, 16384, 32768], "repack": true, "repetitions": 1, "warmup": false}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 1 | PP4096 2203.45 tok/s, PP16384 2425.52 tok/s, PP32768 2610.09 tok/s | [137caf59](../results/dual-5060ti/dual-5060ti-20270101T132108Z-137caf59.json) |

### Muse-Glimmer-1.5-30B-UD-Q4_K_XL · pp · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{"flash_attention": true, "host_ple": false, "kv": "f16", "prompt_tokens": [4096, 16384], "repack": true, "repetitions": 1, "warmup": false}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 1 | PP4096 1020.86 tok/s, PP16384 1025.98 tok/s | [58c2c638](../results/dual-5060ti/dual-5060ti-20270101T132144Z-58c2c638.json) |

### Muse-Glimmer-1.5-30B-UD-Q4_K_XL · pp · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{"flash_attention": true, "host_ple": false, "kv": "f16", "prompt_tokens": [65536, 262144], "repack": true, "repetitions": 1, "warmup": false}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | PP65536 1880.4 tok/s, PP262144 1437.02 tok/s | [3e966e1c](../results/dual-5060ti/dual-5060ti-20270101T124926Z-3e966e1c.json) |

### Qwen4-35B-A3B-Cyber-Q4_K_M · pp · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{"flash_attention": true, "host_ple": false, "kv": "f16", "prompt_tokens": [65536, 262144], "repack": true, "repetitions": 1, "warmup": false}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | PP65536 2243.42 tok/s, PP262144 2449.99 tok/s | [7f7d694f](../results/dual-5060ti/dual-5060ti-20270101T124650Z-7f7d694f.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL · pp · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{"flash_attention": true, "host_ple": false, "kv": "f16", "prompt_tokens": [65536, 262144], "repack": true, "repetitions": 1, "warmup": false}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | PP65536 2539.35 tok/s | [a8d1edac](../results/dual-5060ti/dual-5060ti-20270101T124534Z-a8d1edac.json) |

### gemma-4-26B-A4B-it-UD-IQ4_XS · pp · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{"flash_attention": true, "host_ple": false, "kv": "f16", "prompt_tokens": [65536, 262144], "repack": true, "repetitions": 1, "warmup": false}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | PP65536 4015.71 tok/s, PP262144 1916.61 tok/s | [abdae06e](../results/dual-5060ti/dual-5060ti-20270101T124252Z-abdae06e.json) |

### Qwen3.5-0.8B-Q4_K_M · pp · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{"flash_attention": true, "host_ple": false, "kv": "f16", "prompt_tokens": [8192, 12288, 16384, 24576], "repack": true, "repetitions": 1, "warmup": false}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| strix-halo | llama-cpu | b13590 | 0 | PP8192 1495.3 tok/s, PP12288 1329.36 tok/s, PP16384 1288.1 tok/s, PP24576 1078.57 tok/s | [2c56cd4b](../results/strix-halo/strix-halo-20270101T030638Z-2c56cd4b.json) |

### Muse-Glimmer-1.5-30B-UD-Q4_K_XL · synthetic · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | PP 1191.87 · TG 26.41 tok/s | [bec49003](../results/dual-5060ti/dual-5060ti-20261226T041725Z-bec49003.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | PP 1132.43 · TG 45.84 tok/s | [6f542db5](../results/dual-5060ti/dual-5060ti-20261227T015259Z-6f542db5.json) |

### Nano-95B-UD-Q4_K_XL · synthetic · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda-offload | b13590 | 2 | PP 258.16 · TG 33.63 tok/s | [ce9033b0](../results/dual-5060ti/dual-5060ti-20261228T012948Z-ce9033b0.json) |

### Qwen2.5-7B-Instruct-Q4_K_M · synthetic · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 1 | PP 4204.35 · TG 88.08 tok/s | [baa06292](../results/dual-5060ti/dual-5060ti-20261226T031016Z-baa06292.json) |
| dual-5060ti | llama-cuda | b13590 | 2 | PP 4140.01 · TG 87.52 tok/s | [7351a7e4](../results/dual-5060ti/dual-5060ti-20261226T031317Z-7351a7e4.json) |

### Qwen3.8-27B-UD-Q4_K_XL · synthetic · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | PP 1122.82 · TG 23.54 tok/s | [9249e876](../results/dual-5060ti/dual-5060ti-20261226T043309Z-9249e876.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | PP 1094.1 · TG 40.43 tok/s | [8d840be2](../results/dual-5060ti/dual-5060ti-20261227T015242Z-8d840be2.json) |

### Qwen3.8-Flash-Next-UD-IQ3_XXS · synthetic · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda-offload | b13590 | 2 | PP 294.32 · TG 28.8 tok/s | [14196b85](../results/dual-5060ti/dual-5060ti-20261228T013052Z-14196b85.json) |

### Qwen4-35B-A3B-UD-Q4_K_XL · synthetic · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 2 | PP 2481.36 · TG 85.56 tok/s | [ee5324a7](../results/dual-5060ti/dual-5060ti-20261226T032744Z-ee5324a7.json) |
| dual-5060ti | llama-cuda-tensor | b13590 | 2 | PP 2019.99 · TG 94.15 tok/s | [533ce461](../results/dual-5060ti/dual-5060ti-20261227T015314Z-533ce461.json) |

### gemma-4-26B-A4B-it-UD-IQ4_XS · synthetic · native · ×1

Protocol 1 · cases `985a47d247` · overrides `{}`

| Machine | Engine | Build | GPUs used | Results | Runs |
|---|---|---|---:|---|---|
| dual-5060ti | llama-cuda | b13590 | 1 | PP 3981.15 · TG 98.78 tok/s | [fa9b8d00](../results/dual-5060ti/dual-5060ti-20261226T032017Z-fa9b8d00.json) |

## Likely matches

These rows use the same weights and suite, but the Strix archive did not record their context size, build or every reasoning setting. Most Strix runs of that period used 4,096 tokens. The dual-5060ti rows used 4,096, except dealign, which used 65,536 on both machines. Treat differences as indicative only.

Labels containing `-mtp` used Multi-Token Prediction (MTP), a form of speculative decoding, with up to three drafted tokens. `-mtp-max1` drafted one. Qwen4 35B used the MTP layer built into its GGUF. The other models used a separate MTP file. Labels containing `-dflash2` used a separate DFlash2 draft model with up to seven drafted tokens. The number-list speed test is easy to predict and favors both kinds of drafting, so compare tool latency too. Labels ending in `-offload` kept part of the model in system RAM because it does not fit in 32 GB of GPU memory. Dual-GPU llama.cpp runs used `--split-mode layer` unless the label contains `-tensor`, which means `--split-mode tensor`. Qwen2.5 7B was not measured in tensor mode, and Nano 95B does not support it in this build. Labels ending in `-low-effort` set low reasoning effort on the server. Muse v4 runs used low effort. The first Muse `llama-cuda` agent run (11964b8c) used the model's default effort. Later Muse agent runs without the low-effort label, and the tensor and DFlash2 guided runs, passed `--reasoning off`. In layer mode without drafting that gave similar first response times (5.06 and 5.34 seconds against 5.44).

The dual-5060ti Cyber rows load the [Cyber adapter](https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF) (`--lora`, scale 1) on the same UD-Q4_K_XL file. The Strix archive does not name its adapter file, so this match is likely, not confirmed. The adapter edits the expert layers, and llama.cpp b13590 has no fast CUDA path for adapters this narrow, which roughly halves its speed there. `Qwen4-35B-A3B-Cyber-Q4_K_M` is the same author's file with the edit merged in. It avoids that cost but uses a different quantization and has no MTP layer.

| Model | Suite | Machine | Engine | Build | GPUs used | Results | Run |
|---|---|---|---|---|---:|---|---|
| Qwen3.8-27B-UD-Q4_K_XL | v3 | strix-halo | gufo | — | 1 | 11.91 tok/s, 5/5 skills | I23 |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | strix-halo | hipEngine | — | 1 | 21.46 tok/s, 0/5 skills | I24 |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | strix-halo | llama-vulkan | — | 1 | 12.3 tok/s, 5/5 skills | I25 |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | strix-halo | llama-hip | — | 1 | 12.23 tok/s, 5/5 skills | I26 |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | strix-halo | hipEngine | — | 1 | 25.33 tok/s, 5/5 skills | I29 |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda | b13590 | 2 | 22.61 tok/s, 5/5 skills | [abc7bf4a](../results/dual-5060ti/dual-5060ti-20261226T041805Z-abc7bf4a.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 63.11 tok/s, 5/5 skills | [42fa5f9c](../results/dual-5060ti/dual-5060ti-20261226T085043Z-42fa5f9c.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-tensor | b13590 | 2 | 35.31 tok/s, 5/5 skills | [4a6eaf5a](../results/dual-5060ti/dual-5060ti-20261227T013239Z-4a6eaf5a.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-tensor | b13590 | 2 | 36.21 tok/s, 5/5 skills | [73695dda](../results/dual-5060ti/dual-5060ti-20261227T013304Z-73695dda.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-tensor | b13590 | 2 | 37.67 tok/s, 5/5 skills | [013bddec](../results/dual-5060ti/dual-5060ti-20261227T013327Z-013bddec.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 77.53 tok/s, 5/5 skills | [ebecf6cc](../results/dual-5060ti/dual-5060ti-20261227T013720Z-ebecf6cc.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 85.26 tok/s, 5/5 skills | [e9c3941d](../results/dual-5060ti/dual-5060ti-20261227T013737Z-e9c3941d.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 85.2 tok/s, 5/5 skills | [485308f5](../results/dual-5060ti/dual-5060ti-20261227T013753Z-485308f5.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda | b13590 | 2 | 22.51 tok/s, 5/5 skills | [9f1efbda](../results/dual-5060ti/dual-5060ti-20261227T014442Z-9f1efbda.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda | b13590 | 2 | 22.84 tok/s, 5/5 skills | [3fbd917c](../results/dual-5060ti/dual-5060ti-20261227T014516Z-3fbd917c.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda | b13590 | 2 | 22.84 tok/s, 5/5 skills | [3b0e5734](../results/dual-5060ti/dual-5060ti-20261227T014549Z-3b0e5734.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 62.06 tok/s, 5/5 skills | [2d94b466](../results/dual-5060ti/dual-5060ti-20261227T014630Z-2d94b466.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 63.8 tok/s, 5/5 skills | [76abf105](../results/dual-5060ti/dual-5060ti-20261227T014649Z-76abf105.json) |
| Qwen3.8-27B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 64.92 tok/s, 5/5 skills | [1aedfa61](../results/dual-5060ti/dual-5060ti-20261227T014707Z-1aedfa61.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | strix-halo | gufo | — | 1 | 5/7 answers, 3.6777 s first | A21 |
| Qwen3.8-27B-UD-Q4_K_XL | agent | strix-halo | hipEngine | — | 1 | 6/7 answers, 4.1505 s first | A22 |
| Qwen3.8-27B-UD-Q4_K_XL | agent | strix-halo | llama-vulkan | — | 1 | 5/7 answers, 2.5178 s first | A23 |
| Qwen3.8-27B-UD-Q4_K_XL | agent | strix-halo | llama-hip | — | 1 | 6/7 answers, 2.4707 s first | A24 |
| Qwen3.8-27B-UD-Q4_K_XL | agent | strix-halo | hipEngine | — | 1 | 6/7 answers, 1.9964 s first | A28 |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda | b13590 | 2 | 5/7 answers, 1.4987 s first | [b7e4debe](../results/dual-5060ti/dual-5060ti-20261226T041842Z-b7e4debe.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 6/7 answers, 0.8092 s first | [b35be41a](../results/dual-5060ti/dual-5060ti-20261226T085052Z-b35be41a.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-tensor | b13590 | 2 | 5/7 answers, 1.0904 s first | [f2c773db](../results/dual-5060ti/dual-5060ti-20261227T013253Z-f2c773db.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-tensor | b13590 | 2 | 5/7 answers, 1.0986 s first | [d67c0804](../results/dual-5060ti/dual-5060ti-20261227T013317Z-d67c0804.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-tensor | b13590 | 2 | 5/7 answers, 1.0422 s first | [fa63f39a](../results/dual-5060ti/dual-5060ti-20261227T013340Z-fa63f39a.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 5/7 answers, 0.8552 s first | [5a5d7f09](../results/dual-5060ti/dual-5060ti-20261227T013728Z-5a5d7f09.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 5/7 answers, 0.8589 s first | [9f3d9d13](../results/dual-5060ti/dual-5060ti-20261227T013745Z-9f3d9d13.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-tensor-mtp | b13590 | 2 | 5/7 answers, 0.8518 s first | [532ff94c](../results/dual-5060ti/dual-5060ti-20261227T013801Z-532ff94c.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda | b13590 | 2 | 5/7 answers, 1.5091 s first | [dd122d90](../results/dual-5060ti/dual-5060ti-20261227T014502Z-dd122d90.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda | b13590 | 2 | 5/7 answers, 1.5057 s first | [c6804782](../results/dual-5060ti/dual-5060ti-20261227T014535Z-c6804782.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda | b13590 | 2 | 5/7 answers, 1.5071 s first | [86b8387b](../results/dual-5060ti/dual-5060ti-20261227T014609Z-86b8387b.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 6/7 answers, 0.8903 s first | [9215ef22](../results/dual-5060ti/dual-5060ti-20261227T014639Z-9215ef22.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 6/7 answers, 0.9039 s first | [6627c1e6](../results/dual-5060ti/dual-5060ti-20261227T014658Z-6627c1e6.json) |
| Qwen3.8-27B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 6/7 answers, 0.8916 s first | [1936b86b](../results/dual-5060ti/dual-5060ti-20261227T014716Z-1936b86b.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | strix-halo | llama-vulkan | — | 1 | 14.01 tok/s, 5/5 skills | I20 |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | strix-halo | llama-hip | — | 1 | 13.57 tok/s, 5/5 skills | I21 |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | dual-5060ti | llama-cuda | b13590 | 2 | 24.78 tok/s, 5/5 skills | [1697b43c](../results/dual-5060ti/dual-5060ti-20261226T163028Z-1697b43c.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | dual-5060ti | llama-cuda-tensor | b13590 | 2 | 44.16 tok/s, 5/5 skills | [3b00d186](../results/dual-5060ti/dual-5060ti-20261227T014124Z-3b00d186.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | dual-5060ti | llama-cuda-tensor | b13590 | 2 | 43.97 tok/s, 5/5 skills | [46e9dfce](../results/dual-5060ti/dual-5060ti-20261227T014201Z-46e9dfce.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | dual-5060ti | llama-cuda | b13590 | 2 | 25.95 tok/s, 5/5 skills | [768149c8](../results/dual-5060ti/dual-5060ti-20261227T014733Z-768149c8.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | dual-5060ti | llama-cuda | b13590 | 2 | 25.94 tok/s, 5/5 skills | [16081afd](../results/dual-5060ti/dual-5060ti-20261227T014832Z-16081afd.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | dual-5060ti | llama-cuda-tensor | b13590 | 2 | 44.05 tok/s, 5/5 skills | [4091d985](../results/dual-5060ti/dual-5060ti-20261227T044836Z-4091d985.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | dual-5060ti | llama-cuda-dflash2 | b13590 | 2 | 110.83 tok/s, 5/5 skills | [3caeded6](../results/dual-5060ti/dual-5060ti-20261227T044931Z-3caeded6.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | dual-5060ti | llama-cuda-dflash2 | b13590 | 2 | 110.7 tok/s, 5/5 skills | [1177bd30](../results/dual-5060ti/dual-5060ti-20261227T044959Z-1177bd30.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | dual-5060ti | llama-cuda-dflash2 | b13590 | 2 | 110.62 tok/s, 5/5 skills | [aa286605](../results/dual-5060ti/dual-5060ti-20261227T045016Z-aa286605.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | v4 | dual-5060ti | llama-cuda | b13590 | 2 | 25.94 tok/s, 5/5 skills | [e18c6dad](../results/dual-5060ti/dual-5060ti-20261227T045143Z-e18c6dad.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | strix-halo | hipEngine | — | 1 | 1/7 answers, 11.3936 s first | A17 |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | strix-halo | llama-vulkan | — | 1 | 6/7 answers, 5.4399 s first | A18 |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | strix-halo | llama-hip | — | 1 | 6/7 answers, 5.5257 s first | A19 |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | strix-halo | hipEngine | — | 1 | 1/7 answers, 9.7631 s first | A20 |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda | b13590 | 2 | 6/7 answers, 5.4414 s first | [11964b8c](../results/dual-5060ti/dual-5060ti-20261226T032905Z-11964b8c.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-low-effort | b13590 | 2 | 6/7 answers, 3.0994 s first | [337fce90](../results/dual-5060ti/dual-5060ti-20261226T163102Z-337fce90.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-tensor-low-effort | b13590 | 2 | 6/7 answers, 1.8268 s first | [4c582893](../results/dual-5060ti/dual-5060ti-20261227T014144Z-4c582893.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-tensor-low-effort | b13590 | 2 | 6/7 answers, 1.7892 s first | [5d6d3982](../results/dual-5060ti/dual-5060ti-20261227T014221Z-5d6d3982.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-tensor | b13590 | 2 | 6/7 answers, 3.4484 s first | [08ba24bd](../results/dual-5060ti/dual-5060ti-20261227T014308Z-08ba24bd.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-tensor | b13590 | 2 | 6/7 answers, 3.0029 s first | [1c309300](../results/dual-5060ti/dual-5060ti-20261227T014404Z-1c309300.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-low-effort | b13590 | 2 | 6/7 answers, 2.978 s first | [fb683986](../results/dual-5060ti/dual-5060ti-20261227T014806Z-fb683986.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-low-effort | b13590 | 2 | 6/7 answers, 2.9457 s first | [9a34ffb9](../results/dual-5060ti/dual-5060ti-20261227T014905Z-9a34ffb9.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda | b13590 | 2 | 6/7 answers, 5.3449 s first | [3254c8b4](../results/dual-5060ti/dual-5060ti-20261227T015018Z-3254c8b4.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda | b13590 | 2 | 6/7 answers, 5.0566 s first | [483a657e](../results/dual-5060ti/dual-5060ti-20261227T015149Z-483a657e.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-tensor-low-effort | b13590 | 2 | 6/7 answers, 1.8298 s first | [92f44e6c](../results/dual-5060ti/dual-5060ti-20261227T044856Z-92f44e6c.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-dflash2-low-effort | b13590 | 2 | 6/7 answers, 0.8046 s first | [265af544](../results/dual-5060ti/dual-5060ti-20261227T044949Z-265af544.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-dflash2-low-effort | b13590 | 2 | 6/7 answers, 0.8037 s first | [13cc4dff](../results/dual-5060ti/dual-5060ti-20261227T045007Z-13cc4dff.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-dflash2-low-effort | b13590 | 2 | 6/7 answers, 0.8085 s first | [659c51f4](../results/dual-5060ti/dual-5060ti-20261227T045025Z-659c51f4.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-dflash2 | b13590 | 2 | 6/7 answers, 1.5576 s first | [f33e18bf](../results/dual-5060ti/dual-5060ti-20261227T045055Z-f33e18bf.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-dflash2 | b13590 | 2 | 6/7 answers, 1.268 s first | [04dccfc3](../results/dual-5060ti/dual-5060ti-20261227T045121Z-04dccfc3.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-low-effort | b13590 | 2 | 6/7 answers, 2.9707 s first | [456f00ca](../results/dual-5060ti/dual-5060ti-20261227T045216Z-456f00ca.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | strix-halo | llama-vulkan | b13590 | 1 | 6/7 answers, 10.5487 s first | [eb1cf112](../results/strix-halo/strix-halo-20261227T040700Z-eb1cf112.json) |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | agent | strix-halo | llama-vulkan-low-effort | b13590 | 1 | 6/7 answers, 5.5929 s first | [5854070b](../results/strix-halo/strix-halo-20261227T040845Z-5854070b.json) |
| Nano-95B-UD-Q4_K_XL | v3 | strix-halo | gufo | — | 1 | 38.14 tok/s, 5/5 skills | I30 |
| Nano-95B-UD-Q4_K_XL | v3 | strix-halo | llama-vulkan | — | 1 | 32.89 tok/s, 5/5 skills | I31 |
| Nano-95B-UD-Q4_K_XL | v3 | strix-halo | llama-hip | — | 1 | 30.11 tok/s, 5/5 skills | I32 |
| Nano-95B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-offload | b13590 | 2 | 32.01 tok/s, 5/5 skills | [de9e6475](../results/dual-5060ti/dual-5060ti-20261226T170645Z-de9e6475.json) |
| Nano-95B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 30.82 tok/s, 5/5 skills | [58f06c4f](../results/dual-5060ti/dual-5060ti-20261227T030530Z-58f06c4f.json) |
| Nano-95B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 31.05 tok/s, 5/5 skills | [5f941674](../results/dual-5060ti/dual-5060ti-20261227T030645Z-5f941674.json) |
| Nano-95B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-offload | b13590 | 2 | 31.89 tok/s, 5/5 skills | [253d8da4](../results/dual-5060ti/dual-5060ti-20261227T030812Z-253d8da4.json) |
| Nano-95B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-offload | b13590 | 2 | 32.06 tok/s, 5/5 skills | [aa384980](../results/dual-5060ti/dual-5060ti-20261227T030925Z-aa384980.json) |
| Nano-95B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-offload-mtp-max1 | b13590 | 2 | 34.04 tok/s, 5/5 skills | [7e99f5ac](../results/dual-5060ti/dual-5060ti-20261227T031826Z-7e99f5ac.json) |
| Nano-95B-UD-Q4_K_XL | v3 | dual-5060ti | llama-cuda-offload-mtp-max1 | b13590 | 2 | 35.14 tok/s, 5/5 skills | [4e243ece](../results/dual-5060ti/dual-5060ti-20261227T031938Z-4e243ece.json) |
| Nano-95B-UD-Q4_K_XL | v3 | strix-halo | llama-vulkan-mtp | b13590 | 1 | 41.6 tok/s, 5/5 skills | [0c86f72e](../results/strix-halo/strix-halo-20261227T035210Z-0c86f72e.json) |
| Nano-95B-UD-Q4_K_XL | v3 | strix-halo | llama-vulkan-mtp-max1 | b13590 | 1 | 39.34 tok/s, 5/5 skills | [4356afc1](../results/strix-halo/strix-halo-20261227T035320Z-4356afc1.json) |
| Nano-95B-UD-Q4_K_XL | v3 | strix-halo | llama-vulkan | b13590 | 1 | 31.91 tok/s, 5/5 skills | [28d0c1b8](../results/strix-halo/strix-halo-20261227T035429Z-28d0c1b8.json) |
| Nano-95B-UD-Q4_K_XL | agent | strix-halo | gufo | — | 1 | 6/7 answers, 1.3483 s first | A30 |
| Nano-95B-UD-Q4_K_XL | agent | strix-halo | llama-vulkan | — | 1 | 6/7 answers, 2.9026 s first | A31 |
| Nano-95B-UD-Q4_K_XL | agent | strix-halo | llama-hip | — | 1 | 6/7 answers, 2.3907 s first | A32 |
| Nano-95B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-offload | b13590 | 2 | 6/7 answers, 4.3235 s first | [3917cd0e](../results/dual-5060ti/dual-5060ti-20261226T170717Z-3917cd0e.json) |
| Nano-95B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 6/7 answers, 4.1789 s first | [9eee39e6](../results/dual-5060ti/dual-5060ti-20261227T030602Z-9eee39e6.json) |
| Nano-95B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 6/7 answers, 4.1902 s first | [c32ad052](../results/dual-5060ti/dual-5060ti-20261227T030710Z-c32ad052.json) |
| Nano-95B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-offload | b13590 | 2 | 6/7 answers, 4.2946 s first | [cc469ed4](../results/dual-5060ti/dual-5060ti-20261227T030844Z-cc469ed4.json) |
| Nano-95B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-offload | b13590 | 2 | 6/7 answers, 4.3311 s first | [9be7d6d6](../results/dual-5060ti/dual-5060ti-20261227T030950Z-9be7d6d6.json) |
| Nano-95B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-offload-mtp-max1 | b13590 | 2 | 6/7 answers, 4.3065 s first | [0e21c268](../results/dual-5060ti/dual-5060ti-20261227T031857Z-0e21c268.json) |
| Nano-95B-UD-Q4_K_XL | agent | dual-5060ti | llama-cuda-offload-mtp-max1 | b13590 | 2 | 6/7 answers, 4.2453 s first | [023fcd38](../results/dual-5060ti/dual-5060ti-20261227T032001Z-023fcd38.json) |
| Nano-95B-UD-Q4_K_XL | agent | strix-halo | llama-vulkan-mtp | b13590 | 1 | 6/7 answers, 1.7619 s first | [0cd1c73b](../results/strix-halo/strix-halo-20261227T035226Z-0cd1c73b.json) |
| Nano-95B-UD-Q4_K_XL | agent | strix-halo | llama-vulkan-mtp-max1 | b13590 | 1 | 6/7 answers, 1.8645 s first | [85c9a3ec](../results/strix-halo/strix-halo-20261227T035337Z-85c9a3ec.json) |
| Nano-95B-UD-Q4_K_XL | agent | strix-halo | llama-vulkan | b13590 | 1 | 6/7 answers, 2.1538 s first | [5157afd3](../results/strix-halo/strix-halo-20261227T035450Z-5157afd3.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | v3 | strix-halo | llama-vulkan | — | 1 | 32.88 tok/s, 5/5 skills | I33 |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | v3 | strix-halo | llama-hip | — | 1 | 25.9 tok/s, 5/5 skills | I34 |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | v3 | dual-5060ti | llama-cuda-offload | b13590 | 2 | 27.96 tok/s, 5/5 skills | [ff25c5fc](../results/dual-5060ti/dual-5060ti-20261226T171134Z-ff25c5fc.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | v3 | dual-5060ti | llama-cuda-tensor-offload | b13590 | 2 | 20.39 tok/s, 5/5 skills | [97371d12](../results/dual-5060ti/dual-5060ti-20261226T190514Z-97371d12.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | v3 | dual-5060ti | llama-cuda-tensor-offload | b13590 | 2 | 22.44 tok/s, 5/5 skills | [65324c6c](../results/dual-5060ti/dual-5060ti-20261226T190608Z-65324c6c.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | v3 | dual-5060ti | llama-cuda-offload | b13590 | 2 | 25.76 tok/s, 5/5 skills | [0255d9ec](../results/dual-5060ti/dual-5060ti-20261226T190708Z-0255d9ec.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | v3 | dual-5060ti | llama-cuda-offload | b13590 | 2 | 26.41 tok/s, 5/5 skills | [a76623b8](../results/dual-5060ti/dual-5060ti-20261226T190757Z-a76623b8.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | v3 | dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 34.34 tok/s, 5/5 skills | [0039b68a](../results/dual-5060ti/dual-5060ti-20261227T031350Z-0039b68a.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | v3 | dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 35.35 tok/s, 5/5 skills | [bb4759c1](../results/dual-5060ti/dual-5060ti-20261227T031437Z-bb4759c1.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | v3 | dual-5060ti | llama-cuda-offload | b13590 | 2 | 28.06 tok/s, 5/5 skills | [e451fc8f](../results/dual-5060ti/dual-5060ti-20261227T031530Z-e451fc8f.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | v3 | dual-5060ti | llama-cuda-offload | b13590 | 2 | 25.22 tok/s, 5/5 skills | [128ac91d](../results/dual-5060ti/dual-5060ti-20261227T031616Z-128ac91d.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | agent | strix-halo | llama-vulkan | — | 1 | 7/7 answers, 1.3089 s first | A33 |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | agent | strix-halo | llama-hip | — | 1 | 7/7 answers, 1.1897 s first | A34 |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | agent | dual-5060ti | llama-cuda-offload | b13590 | 2 | 7/7 answers, 1.5637 s first | [62d92218](../results/dual-5060ti/dual-5060ti-20261226T171157Z-62d92218.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | agent | dual-5060ti | llama-cuda-tensor-offload | b13590 | 2 | 6/7 answers, 1.9673 s first | [9560d38d](../results/dual-5060ti/dual-5060ti-20261226T190541Z-9560d38d.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | agent | dual-5060ti | llama-cuda-tensor-offload | b13590 | 2 | 6/7 answers, 1.9218 s first | [1edf390d](../results/dual-5060ti/dual-5060ti-20261226T190629Z-1edf390d.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | agent | dual-5060ti | llama-cuda-offload | b13590 | 2 | 7/7 answers, 1.6631 s first | [c21d7544](../results/dual-5060ti/dual-5060ti-20261226T190733Z-c21d7544.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | agent | dual-5060ti | llama-cuda-offload | b13590 | 2 | 7/7 answers, 1.6204 s first | [e31e291e](../results/dual-5060ti/dual-5060ti-20261226T190814Z-e31e291e.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | agent | dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 7/7 answers, 1.7468 s first | [0f55ad23](../results/dual-5060ti/dual-5060ti-20261227T031412Z-0f55ad23.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | agent | dual-5060ti | llama-cuda-offload-mtp | b13590 | 2 | 7/7 answers, 1.4632 s first | [dcea6922](../results/dual-5060ti/dual-5060ti-20261227T031451Z-dcea6922.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | agent | dual-5060ti | llama-cuda-offload | b13590 | 2 | 7/7 answers, 1.5628 s first | [ccd6d531](../results/dual-5060ti/dual-5060ti-20261227T031553Z-ccd6d531.json) |
| Qwen3.8-Flash-Next-UD-IQ3_XXS | agent | dual-5060ti | llama-cuda-offload | b13590 | 2 | 7/7 answers, 1.5617 s first | [da9956cc](../results/dual-5060ti/dual-5060ti-20261227T031633Z-da9956cc.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | v3 | strix-halo | gufo | — | 1 | 58.72 tok/s, 3/5 skills | I35 |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | v3 | strix-halo | gufo | — | 1 | 58.73 tok/s, 3/5 skills | I36 |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | v3 | dual-5060ti | llama-cuda | b13590 | 2 | 35.55 tok/s, 4/5 skills | [4da24bbb](../results/dual-5060ti/dual-5060ti-20261228T011845Z-4da24bbb.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | v3 | dual-5060ti | llama-cuda | b13590 | 2 | 35.9 tok/s, 4/5 skills | [f04d222f](../results/dual-5060ti/dual-5060ti-20261228T011911Z-f04d222f.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | v3 | dual-5060ti | llama-cuda | b13590 | 2 | 38.88 tok/s, 4/5 skills | [4f46c382](../results/dual-5060ti/dual-5060ti-20261228T011935Z-4f46c382.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | v3 | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 78.57 tok/s, 4/5 skills | [b4377534](../results/dual-5060ti/dual-5060ti-20261228T012250Z-b4377534.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | v3 | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 79.34 tok/s, 4/5 skills | [868635a2](../results/dual-5060ti/dual-5060ti-20261228T012306Z-868635a2.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | v3 | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 79.37 tok/s, 4/5 skills | [c3bccebb](../results/dual-5060ti/dual-5060ti-20261228T012321Z-c3bccebb.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | agent | strix-halo | gufo | — | 1 | 7/7 answers, 0.4025 s first | A35 |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | agent | strix-halo | gufo | — | 1 | 7/7 answers, 0.4027 s first | A36 |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | agent | dual-5060ti | llama-cuda | b13590 | 2 | 7/7 answers, 0.966 s first | [a860aa47](../results/dual-5060ti/dual-5060ti-20261228T011900Z-a860aa47.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | agent | dual-5060ti | llama-cuda | b13590 | 2 | 7/7 answers, 0.9579 s first | [b5ad9319](../results/dual-5060ti/dual-5060ti-20261228T011925Z-b5ad9319.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | agent | dual-5060ti | llama-cuda | b13590 | 2 | 7/7 answers, 0.8962 s first | [97384255](../results/dual-5060ti/dual-5060ti-20261228T011949Z-97384255.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | agent | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 6/7 answers, 0.597 s first | [30d06efe](../results/dual-5060ti/dual-5060ti-20261228T012300Z-30d06efe.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | agent | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 6/7 answers, 0.5873 s first | [04e0d92c](../results/dual-5060ti/dual-5060ti-20261228T012314Z-04e0d92c.json) |
| Qwen4-35B-A3B-UD-Q4_K_XL-Cyber | agent | dual-5060ti | llama-cuda-mtp | b13590 | 2 | 6/7 answers, 0.5863 s first | [087a1632](../results/dual-5060ti/dual-5060ti-20261228T012329Z-087a1632.json) |
| Qwen4-35B-dealign-Q4_K_M | v6 | strix-halo | dealign-vulkan-cpu | — | 1 | 52.27 tok/s, 3/5 skills | I37 |
| Qwen4-35B-dealign-Q4_K_M | v6 | strix-halo | dealign-hip-cpu | — | 1 | 46.46 tok/s, 3/5 skills | I38 |
| Qwen4-35B-dealign-Q4_K_M | v6 | strix-halo | dealign-hipEngine | — | 1 | 18.81 tok/s, 3/5 skills | I39 |
| Qwen4-35B-dealign-Q4_K_M | v6 | strix-halo | dealign-vulkan-gpu | — | 1 | 51.83 tok/s, 3/5 skills | I40 |
| Qwen4-35B-dealign-Q4_K_M | v6 | strix-halo | dealign-hip-gpu | — | 1 | 46.21 tok/s, 3/5 skills | I41 |
| Qwen4-35B-dealign-Q4_K_M | v6 | dual-5060ti | llama-cuda | b13590 | 2 | 81.64 tok/s, 3/5 skills | [eacc449b](../results/dual-5060ti/dual-5060ti-20261228T012844Z-eacc449b.json) |
| Qwen4-35B-dealign-Q4_K_M | v6 | dual-5060ti | llama-cuda | b13590 | 2 | 81.43 tok/s, 3/5 skills | [60157639](../results/dual-5060ti/dual-5060ti-20261228T012910Z-60157639.json) |
| Qwen4-35B-dealign-Q4_K_M | v6 | dual-5060ti | llama-cuda | b13590 | 2 | 81.41 tok/s, 3/5 skills | [cecc000d](../results/dual-5060ti/dual-5060ti-20261228T012928Z-cecc000d.json) |
| Qwen4-35B-dealign-Q4_K_M | dealign-agent | strix-halo | dealign-vulkan-cpu | — | 1 | 6/7 answers, 0.6903 s first | A37 |
| Qwen4-35B-dealign-Q4_K_M | dealign-agent | strix-halo | dealign-hip-cpu | — | 1 | 7/7 answers, 0.733 s first | A38 |
| Qwen4-35B-dealign-Q4_K_M | dealign-agent | strix-halo | dealign-hipEngine | — | 1 | 7/7 answers, 9.3717 s first | A39 |
| Qwen4-35B-dealign-Q4_K_M | dealign-agent | strix-halo | dealign-vulkan-gpu | — | 1 | 6/7 answers, 0.7042 s first | A40 |
| Qwen4-35B-dealign-Q4_K_M | dealign-agent | strix-halo | dealign-hip-gpu | — | 1 | 7/7 answers, 0.7382 s first | A41 |
| Qwen4-35B-dealign-Q4_K_M | dealign-agent | dual-5060ti | llama-cuda | b13590 | 2 | 6/7 answers, 0.5652 s first | [5304e752](../results/dual-5060ti/dual-5060ti-20261228T012904Z-5304e752.json) |
| Qwen4-35B-dealign-Q4_K_M | dealign-agent | dual-5060ti | llama-cuda | b13590 | 2 | 6/7 answers, 0.5634 s first | [1b10c6f6](../results/dual-5060ti/dual-5060ti-20261228T012922Z-1b10c6f6.json) |
| Qwen4-35B-dealign-Q4_K_M | dealign-agent | dual-5060ti | llama-cuda | b13590 | 2 | 6/7 answers, 0.5637 s first | [7cec34b0](../results/dual-5060ti/dual-5060ti-20261228T012940Z-7cec34b0.json) |

Nano's own suite, the coding test and live search on dual-5060ti are listed under [Machine comparison](comparison.md#machine-comparison). Compare them with the Strix [Nano](strix.md#mistral-5-nano), [generated code](strix.md#generated-code) and [live search](strix.md#live-search) tables. The dual-5060ti Nano runs used llama.cpp at low effort with recommended sampling, and MTP only where the label says so. Its search runs used the same OpenCode and Pi versions with a separate MCP search tool backed by SearXNG.
