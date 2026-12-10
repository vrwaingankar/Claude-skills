# Recording scripts: Ep 0 – Ep 8 + Bonus (Minto Pyramid format)

Every episode follows the same shape: **Hook (complication) → Intro → Situation → Question → Answer → 3–4 key points → Close**.
The answer always comes before the reasoning.

## How to record
- One recording per episode. Name it by episode (e.g. `ep00.m4a`) and send them one at a time.
- Use a quiet room with soft furnishings (a closet works well), with the phone about 20 cm from your mouth. Use the iPhone Voice Memos app.
- Leave **1 second of silence** at the start, and pause **about 1 second between numbered lines**. That's where I cut and sync the visuals.
- If you stumble, pause and re-read the whole line. I'll keep the clean take.
- Read at your natural pace, as if you're explaining to a colleague. Each episode should land at roughly 60–85 seconds.
- Say tech names your usual way: vLLM = "v-L-L-M", SGLang = "S-G-Lang", TGI = "T-G-I", CUDA = "koo-da", KV = "K-V".
- Read the text after each label (**C**, **S**, **Q**, **A**, **1**, **2**…). The labels are only there for you.

---

## Ep 0 — The life of one prompt (series intro)
1. **C (hook):** Everyone uses AI now. Almost no one knows what happens after they hit send.
2. **Intro:** Hi, I'm Vineeth, a senior AI architect and tech lead.
3. **S:** Every answer you get from a model comes from inference: the model running in production.
4. **Q:** So what actually happens between your prompt and the answer?
5. **A:** Your prompt passes through four layers: what you build, what runs it, what makes it fast, and what keeps it running at scale. This series takes you through each one.
6. **1 · What you build:** First, your app. What you're building decides the model you choose, and every choice after that.
7. **2 · What runs it:** Then the machine: tokens flow through transformer blocks on GPUs like Hopper and Blackwell, driven by software like CUDA, vLLM and SGLang.
8. **3 · What makes it fast:** Then the tricks: batching, caching, quantization, speculative decoding.
9. **4 · What keeps it running:** And production: text, vision, speech and video, served reliably, at a cost that makes sense.
10. **Close:** One prompt, four layers. Next episode, we start at chapter zero: what inference really is. Follow so you don't miss it.

## Ep 1 — Inference
1. **C (hook):** You've got the model weights. You've got a GPU. So why is it still slow?
2. **Intro:** Hi, I'm Vineeth, a senior AI architect and tech lead.
3. **S:** A model has two lives. Training learns the weights; inference serves them. For classic machine learning, serving was easy: a small model on a cheap CPU.
4. **C:** Generative AI isn't. Put the weights on a GPU, and tokens crawl while requests pile up.
5. **Q:** So what does it take to serve a model well?
6. **A:** Three layers, working together: the runtime, the infrastructure, and the tooling.
7. **1 · Runtime:** The runtime makes one model on one GPU instance as fast as it can go. It's a whole stack: CUDA, PyTorch, engines like vLLM, SGLang and TensorRT-LLM, and kernels like FlashAttention.
8. **2 · Infrastructure:** Infrastructure scales that across clusters, regions and clouds, without silos, and keeps it up.
9. **3 · Tooling:** Tooling gives engineers the right controls, balancing control with productivity.
10. **Close:** Inside the runtime, six techniques do the heavy lifting: batching, caching, quantization, speculation, parallelism and disaggregation. Each one gets its own episode, starting next time with batching. Follow so you don't miss it.

## Ep 2 — Batching
1. **C (hook):** Your GPU is probably sitting idle. Here's why.
2. **Intro:** Hi, I'm Vineeth, a senior AI architect and tech lead.
3. **S:** Last time: six techniques make the runtime fast. The first is batching: group requests, so every GPU step does more work and each token costs less.
4. **C:** But LLMs write one token at a time, and lengths vary wildly: fifty tokens here, five hundred there.
5. **Q:** So how do you batch requests that finish at different times?
6. **A:** Batch token by token, not request by request. That's continuous batching, and it keeps every slot busy.
7. **1 · Static:** Static batching starts a group together and waits for the longest. Short requests finish, and their slots sit idle. It's rarely used in production.
8. **2 · Dynamic:** Dynamic batching fills a batch as requests arrive, until it's full or a timer runs out. Better for light traffic, but requests still wait.
9. **3 · Continuous:** Continuous batching works at every token. The moment one request finishes, a waiting one takes its slot. No idle slots, no padding, much higher throughput. Engines like vLLM and TGI made it popular.
10. **Close:** So batch continuously, then tune for your clock: offline jobs want throughput and low cost; live chat wants a fast first token and short gaps between tokens. Next episode: continuous batching, in depth. Follow so you don't miss it.

## Ep 3 — Continuous batching, in depth
1. **C (hook):** Most of a naive batch is padding: work your GPU does for nothing.
2. **Intro:** Hi, I'm Vineeth, a senior AI architect and tech lead.
3. **S:** Last time: continuous batching swaps requests in, token by token.
4. **C:** But the naive way stacks prompts into a rectangle, padded to the same length. Swap a new prompt into a batch of eight, and a hundred-token prompt costs six hundred ninety-three padding tokens. And CUDA graphs force even more, padding everything to the maximum length.
5. **Q:** So how does continuous batching get rid of padding?
6. **A:** It drops the batch dimension. Prompts go end to end in one row, and three pieces keep that row full.
7. **1 · Ragged batching:** First, ragged batching. Every prompt sits in one long row, and the attention mask keeps them apart, so no prompt sees another's tokens. No padding at all.
8. **2 · Chunked prefill:** Second, chunked prefill. Each step has a budget of M tokens. Decoding prompts go first, one token each, and chunks of new prompts fill the rest.
9. **3 · Dynamic scheduling:** Third, dynamic scheduling. When a prompt finishes, it leaves at once, and the next chunk takes its place.
10. **Close:** All of it sits on the KV cache. Together, that's continuous batching: no padding, always full. Next episode: asynchronous batching. Follow so you don't miss it.

## Ep 4 — Asynchronous batching
1. **C (hook):** Your GPU spends almost a quarter of its time waiting for your CPU.
2. **Intro:** Hi, I'm Vineeth, a senior AI architect and tech lead.
3. **S:** Last time: continuous batching packs every step.
4. **C:** But the loop is synchronous. The GPU computes while the CPU waits, then the CPU preps while the GPU waits. In one profile, an eight-billion-parameter model sat idle for twenty-four percent of three hundred seconds.
5. **Q:** So how do you keep the GPU busy while the CPU builds the next batch?
6. **A:** Overlap them: build batch N plus one on the CPU while the GPU runs batch N. Four pieces make that safe.
7. **1 · Streams:** CUDA streams split the work into three queues: inputs in, compute, outputs out. Launched freely, though, the results come back instantly, and wrong.
8. **2 · Events:** CUDA events fix the order. Each stream waits for the one before it, and the CPU blocks only once per step.
9. **3 · Two slots:** Two input slots, A and B, take turns, so the CPU never overwrites what the GPU is reading. Each slot has its own CUDA graph, sharing one memory pool.
10. **4 · Carry-over:** And for tokens batch N hasn't made yet, a zero placeholder goes in, and a carry-over mask swaps in the real token on the GPU.
11. **Close:** The result: the GPU is busy ninety-nine point four percent of the time, up from seventy-six, and generation is twenty-two percent faster. It ships in Hugging Face transformers. Next episode: caching. Follow so you don't miss it.

## Ep 5 — Caching: the three layers
1. **C (hook):** Same order, made from scratch, every single time. That's how most LLM apps run.
2. **Intro:** Hi, I'm Vineeth, a senior AI architect and tech lead.
3. **S:** Last time, async batching kept the GPU busy. But much of what it computes, it has computed before: the same system prompt on every request, the same questions answered as if they were new.
4. **Q:** So how do you stop paying for the same work twice?
5. **A:** Cache it, in three layers: inside a request, across requests, and at the app.
6. **1 · KV caching:** Inside a request, KV caching keeps each token's keys and values, so new tokens skip recomputing the past. It's always on.
7. **2 · Prefix caching:** Across requests, prefix caching computes a shared prefix once, like a system prompt or a document, and reuses it for every request. For most apps, it's the biggest win.
8. **3 · Semantic caching:** At the app, semantic caching spots a question that means the same as one already answered, returns the stored answer, and never calls the model.
9. **Close:** So: every app gets KV caching. Long shared prompts, RAG and agents add prefix caching. High-volume apps with paraphrased questions add semantic caching. Layer them, and start with prefix. Next episode: KV caching, up close. Follow so you don't miss it.

## Ep 6 — KV caching
1. **C (hook):** To write token one hundred, does your model recompute the first ninety-nine?
2. **Intro:** Hi, I'm Vineeth, a senior AI architect and tech lead.
3. **S:** Last time: three layers of caching. KV caching is the bottom one.
4. **Q:** So why does a model need a cache inside a single request?
5. **A:** Because it writes one token at a time. The KV cache stores every token's keys and values once, so each new token computes only itself.
6. **1 · Attention needs the past:** Every token gets a query: what it's looking for; a key: what it offers; and a value: what it carries. Each new token compares its query with the keys of all earlier tokens, and weighs their values.
7. **2 · Without a cache, it compounds:** Without a cache, token one hundred means recomputing keys and values for tokens one to ninety-nine, and the cost grows at every step.
8. **3 · With a cache, load don't recompute:** With KV caching, those keys and values are saved in GPU memory the first time. Token one hundred loads ninety-nine and computes one.
9. **4 · Always on:** It works inside a single request, and it's automatic: every inference framework turns it on by default.
10. **Close:** Store once, load forever, inside one request. And it's the foundation for the next layer: sharing these states across requests. Next episode: prefix caching. Follow so you don't miss it.

## Ep 7 — Prefix caching
1. **C (hook):** Your system prompt is recomputed on every single request.
2. **Intro:** Hi, I'm Vineeth, a senior AI architect and tech lead.
3. **S:** Last time: the KV cache saves keys and values inside one request.
4. **Q:** So how do you compute a shared prompt only once, across every request?
5. **A:** Put your stable content first, and prefix caching computes it once for every request that shares it.
6. **1 · Reuse across requests:** Prefix caching keeps the KV states of a shared prefix: your instructions, reference documents and examples. Every later request skips straight to the user's message.
7. **2 · Exact match only:** But only on an exact, byte-for-byte match. A trailing space or a reformatted date breaks it. So put static content first and dynamic content last, and keep JSON key order stable.
8. **3 · Already in your stack:** Your stack probably supports it already. Anthropic calls it prompt caching, with cache control. OpenAI does it automatically above a thousand twenty-four tokens. Gemini calls it context caching and bills storage separately. vLLM and SGLang do it automatically.
9. **4 · Where it pays off:** It pays off wherever large context repeats: long system prompts, RAG documents, and agents. For most apps, it's the highest-leverage change you can make.
10. **Close:** Stable first, dynamic last, and you pay for your prompt once. Next episode: semantic caching. Follow so you don't miss it.

## Ep 8 — Semantic caching
1. **C (hook):** Your users ask the same question a hundred different ways, and you pay for every answer.
2. **Intro:** Hi, I'm Vineeth, a senior AI architect and tech lead.
3. **S:** Last time: prefix caching makes a shared prompt cheap, but only on an exact match.
4. **Q:** So what about questions that mean the same thing, worded differently?
5. **A:** Semantic caching matches by meaning. If a new question is close enough to one already answered, it returns the stored answer and skips the model.
6. **1 · Match by meaning:** A new query is turned into an embedding, and a vector store is searched for cached queries above a similarity threshold.
7. **2 · Hit or miss:** On a hit, the stored answer comes straight back, with no model call. On a miss, the model answers, and the query and response are stored for next time.
8. **3 · Run it in production:** In production, use a vector database like Pinecone, Weaviate or pgvector, with a time-to-live so stale answers expire.
9. **4 · When it's worth it:** It adds an embedding and a search to every request, so it only pays off at high volume with repeated questions, like FAQs and support bots.
10. **Close:** KV caching always runs, prefix caching is the first win, and semantic caching sits on top when your traffic repeats itself. Next episode: quantization. Follow so you don't miss it.

## Bonus — Why temperature zero still isn't deterministic
1. **C (hook):** Same prompt. Temperature zero. Same seed. A different answer.
2. **Intro:** Hi, I'm Vineeth, a senior AI architect and tech lead.
3. **S:** Temperature zero is supposed to make a model deterministic: it always picks the most likely next token.
4. **C:** Yet send the same prompt twice to a busy server, and the output can change.
5. **Q:** So where does the randomness come from?
6. **A:** Batching. Your result depends on which other requests it's batched with, and the fix is batch-invariant kernels.
7. **1 · Not the usual suspect:** The usual answer: floating point plus GPU parallelism, where the order of additions changes the result. True, but incomplete: a GPU can run in parallel and still add in the same order every time.
8. **2 · The real culprit:** The clue: alone on one machine, the output repeated. With many users, it didn't. A different batch shape can pick different kernels, tile sizes, or split-K strategies, and that changes the order the numbers are added.
9. **3 · Tiny difference, different token:** When two tokens score almost the same, that tiny difference can flip which one is picked, and the rest of the answer goes a different way.
10. **4 · The fix:** Make three operations batch-invariant: RMSNorm, matrix multiplication, and attention. Same order, every time, so your result doesn't depend on who shares the batch.
11. **Close:** Deterministic output is about batch invariance, not just temperature. This research is by Horace He and Thinking Machines Lab. Follow for more.

## Bonus 2 — GSQ + RCO: spend bits where they matter
Say "Das" as "dahs", ISTA letter by letter (I-S-T-A), Qwen as "kwen", Riemannian as "ree-MAH-nee-an".
1. **C (hook):** Shrink a model too hard, and it stops making sense.
2. **Intro:** Hi, I'm Vineeth, a senior AI architect and tech lead.
3. **S:** Models store each weight at sixteen bits. Quantization stores it in fewer: four, three, even two.
4. **C:** Done carelessly, tiny rounding errors compound across billions of calculations, and the model can't reason.
5. **Q:** So which weights can you squeeze, and which ones break the model?
6. **A:** Spend bits where they matter. GSQ measures each weight, and RCO spends a fixed size budget across the whole model.
7. **1 · Measure:** Step one: GSQ, Gumbel Softmax Quantization. For each weight, it tries two, three, or four bits, and learns which keeps it closest to its original value.
8. **2 · Spend:** Step two: RCO, Riemannian Constrained Optimization. It spends a fixed size budget: sensitive tensors get more bits, tolerant ones fewer, landing on an exact target, like eleven point eight gigabytes.
9. **3 · Result:** Das Lab calls the result task lossless: not identical, but about the same on real benchmarks. In one test, a quantized twenty-seven billion parameter Qwen still reasoned, wrote working code, and caught a hidden SQL bug.
10. **4 · The catch:** The catch: more compute up front. And low-resource languages came out barely coherent, though the original model struggled there too.
11. **Close:** So: spend bits where they matter. This research is from Das Lab at ISTA, the team behind GPTQ. Follow for more.
