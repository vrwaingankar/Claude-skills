"""Generate the bonus episode (GSQ + RCO quantization) scenes. usage: python gen_scenes.py <project_dir>
Minto pyramid: hook(C) → intro → S → C → Q → A → 4 key points (with the pyramid map) → close.
Scene lengths come from vo_layout.json. Beat times = word time in the line's clip + ~0.15 s.
Shared look/helpers: .claude/skills/reel-series/scripts/reel_lib.py. Never give an element the id "<scene>-w"."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../.claude/skills/reel-series/scripts"))
from reel_lib import BIG, ENTER, EXIT, scene

OUT = sys.argv[1]
S = {}
NAMES = ["hook", "intro", "sit", "comp", "q", "ans", "p1", "p2", "p3", "p4", "close"]
L = json.load(open(os.path.join(HERE, "vo_layout.json")))
ST = L["scene_starts"] + [L["total"]]
DUR = {n: round(ST[i + 1] - ST[i], 3) for i, n in enumerate(NAMES)}
CLIP = lambda sel, t, d=0.45: f'tl.fromTo("{sel}", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: {d}, ease: "power3.inOut" }}, {t});'
KICK = lambda n, t=0.15: f'tl.fromTo("#{n}-kick", {{ opacity: 0 }}, {{ opacity: 0.62, duration: 0.3 }}, {t});'
POP = lambda sel, t, st=0.0: f'tl.fromTo("{sel}", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, stagger: {st}, ease: "back.out(1.8)" }}, {t});'
RED, LRED, MID, LBLU = "#D9442B", "#F6D5CE", "#576A99", "#B9C6DE"
X = lambda n: round(DUR[n] - 0.5, 2)
BB = lambda n: BIG(n).replace(">0<", ">B<")
CSS = """
.lbl { position: absolute; font: 700 34px/1.25 Inter; white-space: nowrap; }
.pnl { position: absolute; background: #F3EBDD; border: 4px solid #14213D; border-radius: 18px; box-shadow: 0 10px 0 rgba(20,33,61,.12); }
.chip { position: absolute; padding: 12px 22px; border-radius: 14px; font: 900 34px/1 Inter; white-space: nowrap; }
.eq { position: absolute; font: 900 64px/1 Inter; letter-spacing: -0.02em; white-space: nowrap; }
.nv { background: #14213D; color: #E6D8BF; }
.gr { background: #00C46A; color: #14213D; }
.rd { background: """ + LRED + """; color: #14213D; border: 4px solid """ + RED + """; }
.cell { position: absolute; border-radius: 6px; }
/* the pyramid map */
.pm-a { position: absolute; left: 90px; top: 420px; padding: 10px 20px; border-radius: 12px; background: #14213D; color: #E6D8BF; font: 900 30px/1 Inter; white-space: nowrap; }
.pm-k { position: absolute; top: 478px; width: 214px; padding: 10px 0; border-radius: 12px; border: 3px solid #14213D; background: #F3EBDD; font: 700 28px/1 Inter; text-align: center; white-space: nowrap; }
.pm-k.on { background: #00C46A; }
"""
POINTS = ["1 · Measure", "2 · Spend", "3 · Result", "4 · Catch"]
def pmap(on):
    return '<div class="pm-a">Answer: spend bits where they matter</div>' + "".join(f'<div class="pm-k{" on" if i == on else ""}" style="left:{90 + i * 229}px">{p}</div>' for i, p in enumerate(POINTS))

def bits(id_, x, y, n, w=18, g=4, h=40, color="#14213D"):
    return f'<div id="{id_}">' + "".join(f'<div class="cell" style="left:{x + i * (w + g)}px;top:{y}px;width:{w}px;height:{h}px;background:{color}"></div>' for i in range(n)) + "</div>"

# 0 hook (C): squeezed too hard, the output stops making sense ---------------------------------------
def hook_panel(id_, x, title, n_keep, out, cls):
    return f'''<div id="{id_}" class="pnl" style="left:{x}px;top:560px;width:430px;height:420px">
        <div class="lbl" style="left:26px;top:24px">{title}</div>
        <div class="lbl" style="left:26px;top:86px;opacity:.7;font-size:30px">weight bits</div>
        {bits(id_ + "-bits", 26, 140, 16)}
        <div class="lbl" style="left:26px;top:230px;font-size:30px">output:</div>
        <div id="{id_}-o" class="chip {cls}" style="left:26px;top:290px">{out}</div></div>'''
S["hook"] = scene("hook", CSS + """
#hook-l1, #hook-l2 { position: absolute; left: 84px; font: 900 104px/1 Inter; letter-spacing: -0.035em; white-space: nowrap; }
#hook-l1 { top: 230px; } #hook-l2 { top: 360px; }
""", f"""
      <div id="hook-l1">Shrink it</div>
      <div id="hook-l2">too <span class="g">hard.</span></div>
      {hook_panel("hook-a", 90, "16-bit", 16, "The answer is 4.", "nv")}
      {hook_panel("hook-b", 560, "squeezed", 2, "the the the the…", "rd")}
      <div class="lbl" style="left:90px;top:1020px;opacity:.62;font-size:30px">illustrative</div>
""", f"""
    tl.to("#hook-b-bits .cell:nth-child(n+3)", {{ opacity: 0.12, duration: 0.25, stagger: 0.04, ease: "power2.in" }}, 0.4);
    {POP("#hook-b-o", 2.3)}
    tl.to("#hook-b-o", {{ x: 8, duration: 0.05, yoyo: true, repeat: 5 }}, 2.7);
    {EXIT("hook", X("hook"))}
""")

# 1 intro --------------------------------------------------------------------------------------------
S["intro"] = scene("intro", """
#intro-ph { position: absolute; left: 90px; top: 214px; width: 600px; height: 720px; border-radius: 28px; overflow: hidden; border: 6px solid #14213D; box-shadow: 0 14px 0 rgba(20,33,61,.14); }
#intro-ph img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 20%; }
#intro-name { position: absolute; left: 80px; top: 966px; font: 900 190px/1 Inter; letter-spacing: -0.045em; }
#intro-role { position: absolute; left: 90px; top: 1166px; font: 700 52px/1 Inter; white-space: nowrap; }
#intro-rule { position: absolute; left: 90px; top: 1240px; width: 420px; height: 10px; background: #00C46A; transform-origin: 0 50%; }
#intro-ser { position: absolute; left: 90px; top: 1272px; font: 700 40px/1 Inter; opacity: .7; white-space: nowrap; }
""", """
      <div id="intro-ph"><img id="intro-img" src="assets/vinit.jpg" alt="Vinit" /></div>
      <div id="intro-name">Vinit</div>
      <div id="intro-role">Sr AI Architect · Tech Lead</div>
      <div id="intro-rule"></div>
      <div id="intro-ser">AI inference, end to end · Bonus</div>
""", f"""
    {ENTER("intro")}
    tl.fromTo("#intro-ph", {{ clipPath: "inset(100% 0 0 0)" }}, {{ clipPath: "inset(0% 0 0 0)", duration: 0.5, ease: "expo.out" }}, 0.1);
    tl.fromTo("#intro-img", {{ scale: 1.18 }}, {{ scale: 1.04, duration: 3.8, ease: "power1.out" }}, 0.1);
    {CLIP("#intro-name", 0.55)}
    tl.fromTo("#intro-role", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "expo.out" }}, 1.2);
    tl.fromTo("#intro-rule", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power3.inOut" }}, 1.4);
    {CLIP("#intro-ser", 1.4)}
    {EXIT("intro", X("intro"))}
""")

# 2 situation: 16 bits per weight, quantization uses fewer ---------------------------------------------
rows = [(16, 560, "16-bit", "#14213D"), (4, 650, "4-bit", MID), (3, 740, "3-bit", MID), (2, 830, "2-bit", MID)]
S["sit"] = scene("sit", CSS, f"""
      {BB("sit")}
      <div id="sit-kick" class="kick">The situation</div>
      <div id="sit-ttl" class="ttl" style="font-size:112px">Fewer <span class="g">bits</span></div>
      <div class="lbl" style="left:90px;top:490px;opacity:.62">bits per weight</div>
      {"".join(f'<div class="lbl" style="left:90px;top:{y + 4}px">{t}</div>' + bits(f"sit-r{n}", 300, y, n, w=38, g=8, h=48, color=c) for n, y, t, c in rows)}
      <div id="sit-math" class="lbl" style="left:90px;top:940px">27B weights × 16 bits ≈ 54 GB</div>
""", f"""
    {ENTER("sit")}
    {KICK("sit")}
    {CLIP("#sit-ttl", 0.2)}
    tl.fromTo("#sit-r16 .cell", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.2, stagger: 0.03, ease: "back.out(2)" }}, 1.8);
    {CLIP("#sit-math", 3.0, 0.5)}
    tl.fromTo("#sit-r4 .cell", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.2, stagger: 0.04 }}, 5.2);
    tl.fromTo("#sit-r3 .cell", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.2, stagger: 0.04 }}, 5.8);
    tl.fromTo("#sit-r2 .cell", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.2, stagger: 0.04 }}, 6.2);
    {EXIT("sit", X("sit"))}
""")

# 3 complication: rounding errors compound -------------------------------------------------------------
layers = "".join(f'<div class="cm-l" style="left:{90 + i * 112}px">L{i + 1}</div><div class="cm-e" style="left:{110 + i * 112}px;height:{24 + i * 26}px;background:{MID if i < 4 else RED}"></div>' for i in range(8))
S["comp"] = scene("comp", CSS + """
.cm-l { position: absolute; top: 700px; width: 96px; height: 70px; border-radius: 12px; background: #14213D; color: #E6D8BF; font: 900 30px/70px Inter; text-align: center; }
.cm-e { position: absolute; top: 790px; width: 56px; border-radius: 8px; transform-origin: 50% 0; }
""", f"""
      {BB("comp")}
      <div id="comp-kick" class="kick">The complication</div>
      <div id="comp-ttl" class="ttl" style="font-size:112px">Errors <span class="g">compound</span></div>
      <div id="comp-eq" class="eq" style="left:90px;top:540px">0.4137 → 0.5</div>
      <div id="comp-ls">{layers}</div>
      <div class="lbl" style="left:90px;top:1000px;opacity:.62">rounding error, layer by layer (illustrative)</div>
      <div id="comp-b" class="lbl" style="left:90px;top:1080px">× billions of calculations</div>
      <div id="comp-x" class="chip rd" style="left:560px;top:1160px">can’t reason</div>
""", f"""
    {ENTER("comp")}
    {KICK("comp")}
    {CLIP("#comp-ttl", 0.2)}
    {CLIP("#comp-eq", 1.5, 0.5)}
    tl.fromTo("#comp-ls .cm-l", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.2, stagger: 0.06 }}, 2.4);
    tl.fromTo("#comp-ls .cm-e", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.3, stagger: 0.15, ease: "power2.out" }}, 3.0);
    {CLIP("#comp-b", 4.0, 0.45)}
    {POP("#comp-x", 5.9)}
    {EXIT("comp", X("comp"))}
""")

# 4 question -------------------------------------------------------------------------------------------
S["q"] = scene("q", CSS + "#q-t { position: absolute; left: 84px; top: 560px; width: 920px; font: 900 112px/1.05 Inter; letter-spacing: -0.035em; }\n", f"""
      {BB("q")}
      <div id="q-kick" class="kick">The question</div>
      <div id="q-t">Which weights can you <span class="g">squeeze</span>?</div>
      <div id="q-s" class="lbl" style="left:90px;top:960px;font-size:44px">…and which ones break the model?</div>
""", f"""
    {ENTER("q")}
    {KICK("q")}
    {CLIP("#q-s", 0.6, 0.5)}
    {EXIT("q", X("q"))}
""")

# 5 answer (apex) ----------------------------------------------------------------------------------------
S["ans"] = scene("ans", CSS + """
#ans-card { position: absolute; left: 90px; top: 480px; width: 900px; padding: 40px; border-radius: 24px; background: #14213D; color: #E6D8BF; }
#ans-hd { font: 900 110px/1 Inter; letter-spacing: -0.04em; color: #00C46A; }
#ans-l1 { font: 900 72px/1.1 Inter; margin-top: 16px; }
""", f"""
      {BB("ans")}
      <div id="ans-kick" class="kick">The answer</div>
      <div id="ans-card"><div id="ans-hd">Spend bits</div><div id="ans-l1">where they matter.</div></div>
      <div id="ans-c1" class="chip gr" style="left:90px;top:860px">GSQ · measures each weight</div>
      <div id="ans-c2" class="chip gr" style="left:90px;top:950px">RCO · spends a fixed size budget</div>
""", f"""
    {ENTER("ans")}
    {KICK("ans")}
    tl.fromTo("#ans-card", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.4)" }}, 0.1);
    {CLIP("#ans-l1", 0.8, 0.5)}
    {POP("#ans-c1", 2.0)}
    {POP("#ans-c2", 4.3)}
    tl.to("#ans-hd", {{ scale: 1.06, transformOrigin: "0% 50%", duration: 0.2, yoyo: true, repeat: 1 }}, 6.1);
    {EXIT("ans", X("ans"))}
""")

# 6 point 1: GSQ measures each weight ---------------------------------------------------------------------
cand = [(2, 760, 360), (3, 840, 150), (4, 920, 50)]
grid = "".join(f'<div class="p1-g" style="left:{90 + (i % 12) * 74}px;top:{1090 + (i // 12) * 74}px;background:{["#00C46A", "#8FA2C8", "#14213D"][d - 2]};color:{"#E6D8BF" if d == 4 else "#14213D"}">{d}</div>' for i, d in enumerate([2, 3, 2, 4, 2, 2, 3, 2, 4, 2, 3, 2, 3, 2, 2, 2, 4, 3, 2, 2, 3, 4, 2, 2]))
S["p1"] = scene("p1", CSS + """
.p1-g { position: absolute; width: 64px; height: 64px; border-radius: 10px; font: 900 30px/64px Inter; text-align: center; }
.p1-bar { position: absolute; height: 44px; border-radius: 8px; background: """ + RED + """; transform-origin: 0 50%; }
""", f"""
      {BB("p1")}
      <div id="p1-kick" class="kick">Point 1 of 4</div>
      <div id="p1-ttl" class="ttl" style="font-size:104px">GSQ: <span class="g">measure</span></div>
      {pmap(0)}
      <div id="p1-nm" class="lbl" style="left:90px;top:580px">Gumbel Softmax Quantization</div>
      <div id="p1-w" class="lbl" style="left:90px;top:670px">one weight: try each bit depth</div>
      <div class="lbl" style="left:510px;top:715px;opacity:.62;font-size:28px">error</div>
      {"".join(f'<div id="p1-c{b}" class="chip nv" style="left:90px;top:{y}px">{b}-bit</div><div id="p1-e{b}" class="p1-bar" style="left:300px;top:{y + 6}px;width:{w}px"></div>' for b, y, w in cand)}
      <div id="p1-best" class="chip gr" style="left:{300 + 50 + 30}px;top:920px">closest to the original</div>
      <div id="p1-gl" class="lbl" style="left:90px;top:1020px">every weight gets its own bit depth</div>
      <div id="p1-gr" data-layout-ignore>{grid}</div>
      <div id="p1-il" class="lbl" style="left:90px;top:1250px;opacity:.62;font-size:28px">illustrative</div>
""", f"""
    {ENTER("p1")}
    {KICK("p1")}
    {CLIP("#p1-ttl", 0.3)}
    {CLIP("#p1-nm", 1.9, 0.5)}
    {CLIP("#p1-w", 4.4, 0.45)}
    {"".join(POP(f"#p1-c{b}", t) + chr(10) + f'    tl.fromTo("#p1-e{b}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.35, ease: "power2.out" }}, {t + 0.15});' + chr(10) + "    " for b, t in [(2, 5.9), (3, 6.2), (4, 6.9)])}
    {POP("#p1-best", 8.1)}
    {CLIP("#p1-gl", 8.5, 0.4)}
    tl.fromTo("#p1-gr .p1-g", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.15, stagger: 0.025, ease: "back.out(2)" }}, 8.8);
    {CLIP("#p1-il", 9.0, 0.3)}
    {EXIT("p1", X("p1"))}
""")

# 7 point 2: RCO spends a fixed size budget -----------------------------------------------------------------
segs = [(4, "sens"), (2, "tol"), (3, "mid"), (4, "sens"), (2, "tol"), (2, "tol")]
unit = 888 / sum(b for b, _ in segs)
segm, xx = [], 6
for i, (b, k) in enumerate(segs):
    w = round(b * unit) - 6
    bg, fg = {"sens": ("#14213D", "#E6D8BF"), "tol": (LBLU, "#14213D"), "mid": ("#8FA2C8", "#14213D")}[k]
    segm.append(f'<div class="p2-s p2-{k}" style="left:{xx}px;width:{w}px;background:{bg};color:{fg}">{b} bits</div>')
    xx += w + 6
S["p2"] = scene("p2", CSS + """
#p2-bud { position: absolute; left: 90px; top: 720px; width: 900px; height: 104px; border: 4px dashed #14213D; border-radius: 16px; }
.p2-s { position: absolute; top: 6px; height: 84px; border-radius: 10px; font: 900 28px/84px Inter; text-align: center; white-space: nowrap; }
""", f"""
      {BB("p2")}
      <div id="p2-kick" class="kick">Point 2 of 4</div>
      <div id="p2-ttl" class="ttl" style="font-size:104px">RCO: <span class="g">spend</span></div>
      {pmap(1)}
      <div id="p2-nm" class="lbl" style="left:90px;top:580px">Riemannian Constrained Optimization</div>
      <div id="p2-bl" class="lbl" style="left:90px;top:660px">a fixed size budget, tensor by tensor</div>
      <div id="p2-bud">{"".join(segm)}</div>
      <div id="p2-k1" class="chip nv" style="left:90px;top:870px">sensitive → more bits</div>
      <div id="p2-k2" class="chip" style="left:520px;top:870px;background:{LBLU}">tolerant → fewer</div>
      <div id="p2-t" class="chip gr" style="left:90px;top:990px">lands on an exact target: ≈ 11.8 GB</div>
      <div class="lbl" style="left:90px;top:1080px;opacity:.62;font-size:30px">tensor bit counts illustrative · 11.8 GB is the article’s example</div>
""", f"""
    {ENTER("p2")}
    {KICK("p2")}
    {CLIP("#p2-ttl", 0.3)}
    {CLIP("#p2-nm", 1.2, 0.55)}
    tl.fromTo("#p2-bud", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.6)" }}, 3.3);
    {CLIP("#p2-bl", 4.6, 0.45)}
    tl.fromTo("#p2-bud .p2-sens", {{ opacity: 0, scaleX: 0.3 }}, {{ opacity: 1, scaleX: 1, duration: 0.3, stagger: 0.25, ease: "back.out(1.6)" }}, 6.9);
    {POP("#p2-k1", 7.6)}
    tl.fromTo("#p2-bud .p2-tol", {{ opacity: 0, scaleX: 0.3 }}, {{ opacity: 1, scaleX: 1, duration: 0.3, stagger: 0.2, ease: "back.out(1.6)" }}, 9.1);
    {POP("#p2-k2", 9.9)}
    tl.fromTo("#p2-bud .p2-mid", {{ opacity: 0, scaleX: 0.3 }}, {{ opacity: 1, scaleX: 1, duration: 0.3, ease: "back.out(1.6)" }}, 10.6);
    {POP("#p2-t", 12.1)}
    {EXIT("p2", X("p2"))}
""")

# 8 point 3: task lossless + the hands-on test --------------------------------------------------------------------
S["p3"] = scene("p3", CSS + ".p3-r { position: absolute; left: 30px; font: 900 34px/1 Inter; white-space: nowrap; }\n", f"""
      {BB("p3")}
      <div id="p3-kick" class="kick">Point 3 of 4</div>
      <div id="p3-ttl" class="ttl" style="font-size:104px">Task <span class="g">lossless</span></div>
      {pmap(2)}
      <div id="p3-a" class="chip rd" style="left:90px;top:580px">not identical</div>
      <div id="p3-b" class="chip gr" style="left:400px;top:580px">≈ same on real benchmarks</div>
      <div id="p3-p" class="pnl" style="left:90px;top:700px;width:900px;height:420px">
        <div class="lbl" style="left:30px;top:26px;opacity:.62">one hands-on test</div>
        <div id="p3-m" class="lbl" style="left:30px;top:80px">Qwen3.8 27B, quantized · llama.cpp</div>
        <div id="p3-r1" class="p3-r" style="top:180px">✓ long reasoning</div>
        <div id="p3-r2" class="p3-r" style="top:250px">✓ working code</div>
        <div id="p3-r3" class="p3-r" style="top:320px">✓ hidden SQL bug caught</div></div>
""", f"""
    {ENTER("p3")}
    {KICK("p3")}
    {CLIP("#p3-ttl", 0.3)}
    {POP("#p3-a", 3.4)}
    {POP("#p3-b", 5.1)}
    tl.fromTo("#p3-p", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.4)" }}, 7.6);
    {CLIP("#p3-m", 9.2, 0.5)}
    {CLIP("#p3-r1", 11.7, 0.4)}
    {CLIP("#p3-r2", 12.8, 0.4)}
    {CLIP("#p3-r3", 13.9, 0.4)}
    {EXIT("p3", X("p3"))}
""")

# 9 point 4: the catch --------------------------------------------------------------------------------------------
S["p4"] = scene("p4", CSS, f"""
      {BB("p4")}
      <div id="p4-kick" class="kick">Point 4 of 4</div>
      <div id="p4-ttl" class="ttl" style="font-size:104px">The <span class="g">catch</span></div>
      {pmap(3)}
      <div id="p4-c1" class="chip nv" style="left:90px;top:590px">more compute up front</div>
      <div id="p4-l1" class="lbl" style="left:90px;top:670px">per-weight bit depths + a global budget</div>
      <div id="p4-c2" class="chip rd" style="left:90px;top:790px">low-resource languages: barely coherent</div>
      <div id="p4-c3" class="chip gr" style="left:90px;top:880px">major languages: solid</div>
      <div id="p4-l2" class="lbl" style="left:90px;top:970px">the original model struggled there too</div>
""", f"""
    {ENTER("p4")}
    {KICK("p4")}
    {CLIP("#p4-ttl", 0.25)}
    {POP("#p4-c1", 1.0)}
    {CLIP("#p4-l1", 1.7, 0.45)}
    {POP("#p4-c2", 3.0)}
    {POP("#p4-c3", 4.9)}
    {CLIP("#p4-l2", 6.1, 0.45)}
    {EXIT("p4", X("p4"))}
""")

# 10 close: answer restated + credit + follow -----------------------------------------------------------------------
S["close"] = scene("close", CSS + """
#close-t { position: absolute; left: 84px; top: 280px; width: 920px; font: 900 100px/1.05 Inter; letter-spacing: -0.035em; }
#close-src { position: absolute; left: 90px; top: 720px; width: 900px; }
#close-f { position: absolute; left: 90px; top: 1160px; font: 900 64px/1 Inter; letter-spacing: -0.02em; white-space: nowrap; }
""", f"""
      {BB("close")}
      <div id="close-kick" class="kick">So</div>
      <div id="close-t">Spend bits where they <span class="g">matter</span>.</div>
      <div id="close-src" class="pnl" style="height:280px"><div class="lbl" style="left:30px;top:30px;opacity:.62">research</div>
        <div id="close-lab" class="lbl" style="left:30px;top:84px">GSQ + RCO · Das Lab, ISTA</div>
        <div id="close-au" class="lbl" style="left:30px;top:144px">the team behind GPTQ</div>
        <div id="close-ex" class="lbl" style="left:30px;top:204px;opacity:.62;font-size:30px">explainer: MindStudio blog, Sept 2026</div></div>
      <div id="close-f">Follow <span id="close-h" data-var-text="handle">@vr_waingankar</span> →</div>
""", f"""
    {ENTER("close")}
    {KICK("close")}
    {CLIP("#close-t", 0.2, 0.7)}
    tl.fromTo("#close-src", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.4)" }}, 2.3);
    {CLIP("#close-lab", 3.3, 0.5)}
    {CLIP("#close-ex", 4.8, 0.45)}
    {CLIP("#close-au", 6.0, 0.45)}
    {CLIP("#close-f", 7.0, 0.45)}
""")

os.makedirs(f"{OUT}/compositions", exist_ok=True)
for k, v in S.items():
    open(f"{OUT}/compositions/{k}.html", "w").write(v)
print("wrote", list(S), DUR)
