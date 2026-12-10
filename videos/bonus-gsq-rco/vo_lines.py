LINES = [
 'Shrink a model too hard, and it stops making sense.',
 "Hi, I'm [Vineeth](/vɪnˈiθ/), a senior AI architect and tech lead.",
 'Models store each weight at sixteen bits. Quantization stores it in fewer: four, three, even two.',
 "Done carelessly, tiny rounding errors compound across billions of calculations, and the model can't reason.",
 'So which weights can you squeeze, and which ones break the model?',
 'Spend bits where they matter. GSQ measures each weight, and RCO spends a fixed size budget across the whole model.',
 'Step one: GSQ, Gumbel Softmax Quantization. For each weight, it tries two, three, or four bits, and learns which keeps it closest to its original value.',
 'Step two: RCO, [Riemannian](/ɹimˈɑniən/) Constrained Optimization. It spends a fixed size budget: sensitive tensors get more bits, tolerant ones fewer, landing on an exact target, like eleven point eight gigabytes.',
 '[Das](/dˈɑs/) Lab calls the result task lossless: not identical, but about the same on real benchmarks. In one test, a quantized twenty-seven billion parameter [Qwen](/kwˈɛn/) still reasoned, wrote working code, and caught a hidden SQL bug.',
 'The catch: more compute up front. And low-resource languages came out barely coherent, though the original model struggled there too.',
 'So: spend bits where they matter. This research is from [Das](/dˈɑs/) Lab at ISTA, the team behind GPTQ. Follow for more.',
]
