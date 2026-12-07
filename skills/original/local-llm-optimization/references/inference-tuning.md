# Local inference tuning reference

## KV cache math

```
KV bytes = 2 (K and V) * layers * kv_heads * head_dim * context_tokens * bytes_per_element
```

`kv_heads` is the number of key/value heads after grouped-query attention (GQA),
not the number of query heads. `head_dim` is the per-head dimension.

Examples (FP16 = 2 bytes per element):

| Model shape | Context | KV cache |
|---|---|---|
| 32 layers, 32 KV heads, 128 dim | 4k | ~2.1 GB |
| 32 layers, 8 KV heads, 128 dim | 4k | ~0.5 GB |
| 32 layers, 8 KV heads, 128 dim | 8k | ~1.0 GB |
| 32 layers, 8 KV heads, 128 dim | 32k | ~4.3 GB |

Q8 KV cache halves this; Q4 quarters it, at some quality cost. Always re-check
answer quality after quantizing the cache.

## Quantization ladder

| Quant | Bits/weight (approx.) | Use when | Quality note |
|---|---|---|---|
| Q8_0 | 8.5 | Small model, lots of VRAM | Near lossless |
| Q6_K | 6.6 | Good VRAM | Very close to FP16 |
| Q5_K_M | 5.7 | Balanced | Good default for larger models |
| Q4_K_M | 4.8 | Tight VRAM | Best size/quality trade-off for chat |
| Q3_K_M | 3.9 | Last resort | Noticeable degradation |
| Q2_K | 3.0 | Almost never | Usually not worth it |

Prefer an imatrix quant when one exists. A larger model at Q4 often beats a
smaller model at Q8 for the same memory - but not always; test.

## Engine flags

### llama.cpp

```
-ngl N        layers offloaded to GPU
-c N          context size
-t N          threads (physical cores, not logical)
-fa           flash attention
-ctk q8_0     K cache type
-ctv q8_0     V cache type
-b N          prompt batch
-ub N         micro-batch
--no-mmap     load fully into RAM (Windows, enough RAM)
```

### Ollama environment

```
OLLAMA_FLASH_ATTENTION=1
OLLAMA_KV_CACHE_TYPE=q8_0
OLLAMA_NUM_PARALLEL=1
```

Per-model parameters live in a Modelfile (`PARAMETER num_ctx 8192`,
`PARAMETER num_gpu 20`).

### LM Studio

GPU offload slider (layers), context length, flash attention toggle, KV cache
quantization, and "keep model in memory". Change one at a time.

## Measurement

```powershell
# VRAM during load and generation
nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu,temperature.gpu --format=csv -l 1

# disk space for models
Get-ChildItem "$env:USERPROFILE\.cache\lm-studio\models" -Recurse -File |
    Sort-Object Length -Descending | Select-Object -First 10 FullName, Length
```

Time the same prompts with the same context and the same output length. Report
tokens/s and time-to-first-token separately - they move independently.

## Fixed eval prompt set

Keep 3-10 prompts that represent your real work: a code question, a long-context
question, a summarization, a reasoning task, and one where you know the answer.
Score each answer 0-2 (wrong / partly right / right) and record the table.
