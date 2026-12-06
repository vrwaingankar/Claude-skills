LINES = [
 "Same prompt. Temperature zero. Same seed. A different answer.",
 "Hi, I'm [Vineeth](/vɪnˈiθ/), a senior AI architect and tech lead.",
 "Temperature zero is supposed to make a model deterministic: it always picks the most likely next token.",
 "Yet send the same prompt twice to a busy server, and the output can change.",
 "So where does the randomness come from?",
 "Batching. Your result depends on which other requests it's batched with, and the fix is batch-invariant kernels.",
 "The usual answer: floating point plus GPU parallelism, where the order of additions changes the result. True, but incomplete: a GPU can run in parallel and still add in the same order every time.",
 "The clue: alone on one machine, the output repeated. With many users, it didn't. A different batch shape can pick different kernels, tile sizes, or split K strategies, and that changes the order the numbers are added.",
 "When two tokens score almost the same, that tiny difference can flip which one is picked, and the rest of the answer goes a different way.",
 "Make three operations batch-invariant: RMS Norm, matrix multiplication, and attention. Same order, every time, so your result doesn't depend on who shares the batch.",
 "Deterministic output is about batch invariance, not just temperature. This research is by Horace He and Thinking Machines Lab. Follow for more.",
]
