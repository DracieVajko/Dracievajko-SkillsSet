---
name: local-llm-optimization
description: "Use when running or tuning local LLMs (LM Studio, Ollama, llama.cpp): VRAM/KV cache, quantization, GPU offload, speed, or better answers without a bigger model."
version: 1.0.0
author: DracieVajko
authorship: original
tags: [local-llm, llama-cpp, ollama, lm-studio, quantization, kv-cache, gpu-offload, prompting]
category: local-ai-infra
---

# Local LLM Optimization

Make a local model fit, run faster and answer better. Order of operations:
measure -> fit the model in memory -> stop wasting context -> tune the engine ->
improve the prompt -> and only then consider a bigger model.

## When to Use

- slow tokens/s, long time-to-first-token, OOM, or the model spilling to CPU
- choosing a quantization or context length
- GPU-offload tuning on a laptop GPU
- "the local model gives bad answers" before downloading a bigger one
- NOT for: training or fine-tuning (use the `fine-tuning-expert` skill), RAG
  architecture, or cloud APIs.

## Prerequisites

- LM Studio, Ollama or llama.cpp installed
- `nvidia-smi` (NVIDIA), `rocm-smi` (AMD), or Task Manager / Activity Monitor
- A fixed eval set: 3-10 real prompts and a way to time them

## Procedure

### Step 1 - Baseline

Record: model file size, quantization, context length, GPU layers, VRAM used
before/after load, tokens/s, time-to-first-token, and answer quality on the fixed
prompts. Use the same prompts for every comparison.

### Step 2 - Fit the model in memory

VRAM must hold: weights + KV cache + compute buffers + driver/display overhead.

- Weights: parameters x bytes per weight (a Q4_K_M file is roughly 4.5-4.8 bits
  per weight including scales).
- KV cache: `2 * layers * kv_heads * head_dim * context * bytes_per_element`
  (K and V), where `kv_heads` reflects grouped-query attention.
  Example: 32 layers, 8 KV heads, 128 head_dim, 8192 context, FP16 =
  2 * 32 * 8 * 128 * 8192 * 2 bytes ~ 2.1 GB.
- Leave 1-2 GB VRAM headroom on a laptop with a display attached.
- If it does not fit: lower context, use a smaller quantization, or offload
  fewer layers (partial offload still helps).

### Step 3 - Choose quantization

Prefer Q4_K_M or Q5_K_M for chat, Q6/Q8 when memory allows, Q3 only as a last
resort. Prefer imatrix quants when available. Verify quality on the fixed
prompts - a smaller quant of a bigger model can still lose to a smaller model.
The full table is in `references/inference-tuning.md`.

### Step 4 - Tune the engine

- llama.cpp: `-ngl` (GPU layers), `-c` (context), `-t` (threads = physical cores),
  `-fa` (flash attention), `-ctk`/`-ctv` (KV cache types, e.g. q8_0), `-b`/`-ub`
  (batch), `--no-mmap` only when loading is slow and RAM is sufficient.
- Ollama: `num_ctx`, `num_gpu`, `OLLAMA_FLASH_ATTENTION`, `OLLAMA_KV_CACHE_TYPE`,
  `OLLAMA_NUM_PARALLEL`.
- LM Studio: GPU offload slider, context length, flash attention, KV cache
  quantization, keep-in-memory.

Change one flag at a time and re-measure.

### Step 5 - Stop wasting work

- Set context to what the task needs, not the model maximum.
- Trim the prompt: remove boilerplate, summarize long history, keep a system prompt.
- Enable prefix caching for a repeated system prompt.
- Use speculative decoding only when a suitable draft model exists.
- Batch only when serving multiple requests at once.

### Step 6 - Improve answers before upgrading the model

Apply the five prompts in `templates/system-prompt.md`: state the environment,
answer first, allow up to three clarifying questions, admit uncertainty, and say
when a task exceeds the model's capability. They are cheap and often fix the
real problem. Their source article is opinion-based and not benchmarked - test
them on your own prompts.

### Step 7 - Verify

Same prompt set, same settings: tokens/s, TTFT, VRAM, quality notes. Report what
changed and what did not.

## Rules & Constraints

- Never download multi-GB models without asking; disk and bandwidth are real costs.
- Do not set context to the maximum "just in case" - it costs KV cache.
- Do not compare quantizations by vibes; use fixed prompts.
- Do not tune the prompt to hide a context-truncation bug.
- Do not claim a speedup you did not measure.

## Anti-Patterns

- Blaming the model when the context was silently truncated.
- Running a 70B model on a 6 GB GPU and calling it slow.
- Changing five flags at once.
- Trusting a quant table over your own quality check.
- Chasing tokens/s while answers get worse.

## Verification

A before/after table: quant, context, GPU layers, VRAM, tokens/s, TTFT, quality notes.

## Related Skills

- `fine-tuning-expert` - when you need to adapt the model, not configure it
- `lenswright` - local AI server on this machine
- `low-memory-app-architecture` - building the UI around a local engine
- `pc-hardware-tuning` - GPU power and thermal limits

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-12-07 | Initial release |
