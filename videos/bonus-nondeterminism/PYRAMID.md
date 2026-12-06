# Bonus — Why temperature 0 still isn't deterministic: pyramid

Source: a LinkedIn post (screenshots Vinit shared, 2026-12-06) summarising "Defeating Nondeterminism in LLM Inference",
Horace He in collaboration with others at Thinking Machines Lab. Paraphrased; the screenshots are not committed.

## SCQA
- **Situation:** temperature 0 + the same seed should always pick the most likely next token, so the output should repeat.
- **Complication (hook):** same prompt, temperature 0, same seed, and still a different answer.
- **Question:** where does the randomness come from?
- **Answer:** batching. A request's result depends on what it is batched with; the fix is batch-invariant kernels.

## Key points (ordered by logic: myth → cause → effect → fix)
1. **The usual explanation is incomplete.** "Concurrency + floating point": (a+b)+c ≠ a+(b+c). But a GPU can run in parallel deterministically, putting the brackets in the same place every time.
2. **The real culprit is a lack of batch invariance.** Isolated machine → reproducible; many concurrent users → not. Servers batch requests; a different batch shape can choose different kernels, tile sizes or Split-K strategies, which moves the brackets and changes the floating-point summation order.
3. **A tiny difference flips a token.** When two tokens have almost identical scores, a tiny numerical difference changes which one is selected. (Figure in the paper: DeepSeek V3.1 at temperature 0, e.g. "story" 72% vs "genesis" 28%.)
4. **The fix: batch-invariant kernels.** Make RMSNorm, matrix multiplication and attention batch-invariant: always sum in a consistent order, so a request gets identical results regardless of how many others are processed with it.

## Close
- Restated answer: determinism is about batch invariance, not just temperature.
- Credit: Horace He and Thinking Machines Lab.
