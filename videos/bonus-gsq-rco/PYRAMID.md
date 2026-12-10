# Bonus 2 — GSQ + RCO quantization: pyramid

Source: MindStudio blog, "What Are GSQ and RCO? Das Lab's New LLM Quantization Method" (Sept 8, 2026),
https://www.mindstudio.ai/blog/what-is-gsq-rco-quantization. Paraphrased; only its facts and numbers are used.
The research is Das Lab's (ISTA, the group behind GPTQ). The ads in the post were ignored.

## SCQA
- **Situation:** weights are stored at 16 bits; quantization stores them in 4, 3 or 2 bits.
- **Complication (hook):** done carelessly, small rounding errors compound across billions of calculations and the model stops reasoning.
- **Question:** which weights can you squeeze, and which ones break the model?
- **Answer:** spend bits where they matter: GSQ measures each weight, RCO spends a fixed size budget across the model.

## Key points (ordered by time: the two steps, then what came out and what it costs)
1. **Measure (GSQ, Gumbel Softmax Quantization).** Per weight, tries 2/3/4 bits and learns which keeps it closest to its original value, instead of one bit depth per tensor or model.
2. **Spend (RCO, Riemannian Constrained Optimization).** Distributes a fixed total size budget across tensors: sensitive tensors get more bits, tolerant ones fewer; lands on an exact target (article's example ≈ 11.8 GB).
3. **Result: "task lossless".** Not mathematically identical, but about the same on real benchmarks. Hands-on test of a quantized Qwen3.8 27B via llama.cpp: long reasoning, working code, a hidden SQL bug (desc swapped for asc) caught; builds as small as ~8–12 GB.
4. **The catch.** More compute up front than uniform quantization; low-resource languages barely coherent (major languages solid), a weakness the original model also had.

## Close
- Restated answer: spend bits where they matter.
- Credit: Das Lab at ISTA, the team behind GPTQ; explainer: MindStudio blog.

## On-screen numbers that are not from the article
- "27B weights × 16 bits ≈ 54 GB" is arithmetic (27e9 × 2 bytes).
- The hook outputs, 0.4137 → 0.5, the per-layer error bars, the per-weight bit grid and the tensor bit counts are illustrative and labelled so.
