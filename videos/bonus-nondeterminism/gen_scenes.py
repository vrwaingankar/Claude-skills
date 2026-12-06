"""Generate the bonus episode (LLM nondeterminism / batch invariance) scenes. usage: python gen_scenes.py <project_dir>
Minto pyramid: hook(C) → intro → S → C → Q → A → 4 key points (with the pyramid map) → close.
Shared look/helpers: .claude/skills/reel-series/scripts/reel_lib.py. Never give an element the id "<scene>-w"."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.claude/skills/reel-series/scripts"))
from reel_lib import BASE, BIG, ENTER, EXIT, gauge, gpu, scene

OUT = sys.argv[1]
S = {}
CLIP = lambda sel, t, d=0.45: f'tl.fromTo("{sel}", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: {d}, ease: "power3.inOut" }}, {t});'
KICK = lambda n, t=0.15: f'tl.fromTo("#{n}-kick", {{ opacity: 0 }}, {{ opacity: 0.62, duration: 0.3 }}, {t});'
POP = lambda sel, t, st=0.0: f'tl.fromTo("{sel}", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, stagger: {st}, ease: "back.out(1.8)" }}, {t});'
RED, LRED = "#D9442B", "#F6D5CE"
DUR = dict(hook=4.133, intro=3.967, sit=7.067, comp=5.033, q=2.4, ans=7.5, p1=14.9, p2=14.833, p3=8.567, p4=12.3, close=10.7)
X = lambda n: round(DUR[n] - 0.5, 2)
BB = lambda n: BIG(n).replace(">0<", ">B<")
CSS = """
.lbl { position: absolute; font: 700 34px/1.25 Inter; white-space: nowrap; }
.pnl { position: absolute; background: #F3EBDD; border: 4px solid #14213D; border-radius: 18px; box-shadow: 0 10px 0 rgba(20,33,61,.12); }
.chip { position: absolute; padding: 12px 22px; border-radius: 14px; font: 900 34px/1 Inter; white-space: nowrap; }
.eq { position: absolute; font: 900 64px/1 Inter; letter-spacing: -0.02em; white-space: nowrap; }
.bar { position: absolute; height: 64px; border-radius: 12px; transform-origin: 0 50%; }
.red { color: """ + RED + """; }
/* the pyramid map */
.pm-a { position: absolute; left: 90px; top: 420px; padding: 10px 20px; border-radius: 12px; background: #14213D; color: #E6D8BF; font: 900 30px/1 Inter; white-space: nowrap; }
.pm-k { position: absolute; top: 478px; width: 214px; padding: 10px 0; border-radius: 12px; border: 3px solid #14213D; background: #F3EBDD; font: 700 28px/1 Inter; text-align: center; white-space: nowrap; }
.pm-k.on { background: #00C46A; }
"""
POINTS = ["1 · Myth", "2 · Culprit", "3 · Flip", "4 · Fix"]
def pmap(n, on):
    return f'<div class="pm-a">Answer: batch invariance</div>' + "".join(f'<div class="pm-k{" on" if i == on else ""}" style="left:{90 + i * 229}px">{p}</div>' for i, p in enumerate(POINTS))

def run_panel(id_, x, title, out_word, color="#14213D"):
    return f'''<div id="{id_}" class="pnl" style="left:{x}px;top:560px;width:430px;height:420px">
        <div class="lbl" style="left:26px;top:24px">{title}</div>
        <div class="lbl" style="left:26px;top:90px;opacity:.7;font-size:30px">same prompt</div>
        <div class="lbl" style="left:26px;top:150px;opacity:.7;font-size:28px">temp 0 · same seed</div>
        <div class="lbl" style="left:26px;top:250px;font-size:30px">output:</div>
        <div id="{id_}-o" class="chip" style="left:26px;top:300px;background:{color};color:#F3EBDD">The {out_word} of…</div></div>'''

# 0 hook (C) ---------------------------------------------------------------------------------
S["hook"] = scene("hook", CSS + """
#hook-l1, #hook-l2 { position: absolute; left: 84px; font: 900 104px/1 Inter; letter-spacing: -0.035em; white-space: nowrap; }
#hook-l1 { top: 230px; } #hook-l2 { top: 360px; }
""", f"""
      <div id="hook-l1">Same prompt.</div>
      <div id="hook-l2">New <span class="g">answer.</span></div>
      {run_panel("hook-a", 90, "Run 1", "story")}
      {run_panel("hook-b", 560, "Run 2", "genesis")}
      <div class="lbl" style="left:90px;top:1020px;opacity:.62;font-size:30px">example: paper figure, DeepSeek V3.1 at temperature 0</div>
""", f"""
    tl.fromTo("#hook-b-o", {{ backgroundColor: "#14213D" }}, {{ backgroundColor: "{RED}", duration: 0.25 }}, 2.95);
    tl.to("#hook-b-o", {{ scale: 1.1, duration: 0.18, yoyo: true, repeat: 1 }}, 3.0);
    {EXIT("hook", X("hook"))}
""")

# 1 intro --------------------------------------------------------------------------------------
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

# 2 situation: temperature 0 picks the top token -----------------------------------------------
S["sit"] = scene("sit", CSS, f"""
      {BB("sit")}
      <div id="sit-kick" class="kick">The situation</div>
      <div id="sit-ttl" class="ttl" style="font-size:112px">Temperature <span class="g">0</span></div>
      <div class="lbl" style="left:90px;top:520px;opacity:.62">next token after “The”</div>
      <div id="sit-b1" class="bar" style="left:330px;top:600px;width:520px;background:#14213D"></div><div class="lbl" style="left:90px;top:612px">story</div><div class="lbl" style="left:870px;top:612px">72%</div>
      <div id="sit-b2" class="bar" style="left:330px;top:700px;width:202px;background:#576A99"></div><div class="lbl" style="left:90px;top:712px">genesis</div><div class="lbl" style="left:552px;top:712px">28%</div>
      <div id="sit-pick" class="chip" style="left:90px;top:820px;background:#00C46A">always picks the top token</div>
      <div class="lbl" style="left:90px;top:920px;opacity:.62">figures: Thinking Machines’ example, DeepSeek V3.1</div>
""", f"""
    {ENTER("sit")}
    {KICK("sit")}
    {CLIP("#sit-ttl", 0.2)}
    tl.fromTo("#sit-b1, #sit-b2", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, stagger: 0.2, ease: "power2.out" }}, 1.2);
    {POP("#sit-pick", 4.5)}
    {EXIT("sit", X("sit"))}
""")

# 3 complication: a busy server changes the output ----------------------------------------------
reqs = "".join(f'<div class="cm-r" style="left:{110 + (i % 8) * 108}px;top:{560 + (i // 8) * 70}px"></div>' for i in range(16))
S["comp"] = scene("comp", CSS + ".cm-r { position: absolute; width: 92px; height: 52px; border-radius: 10px; background: #576A99; }\n", f"""
      {BB("comp")}
      <div id="comp-kick" class="kick">The complication</div>
      <div id="comp-ttl" class="ttl" style="font-size:112px">A busy <span class="g">server</span></div>
      <div class="lbl" style="left:90px;top:500px;opacity:.62">other users’ requests</div>
      <div id="comp-reqs">{reqs}</div>
      <div class="lbl" style="left:90px;top:740px">your prompt, sent twice:</div>
      <div id="comp-o1" class="chip" style="left:90px;top:800px;background:#14213D;color:#F3EBDD">The story of…</div>
      <div id="comp-o2" class="chip" style="left:520px;top:800px;background:{RED};color:#fff">The genesis of…</div>
""", f"""
    {ENTER("comp")}
    {KICK("comp")}
    {CLIP("#comp-ttl", 0.2)}
    tl.fromTo("#comp-reqs .cm-r", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.15, stagger: 0.06, ease: "back.out(2)" }}, 0.9);
    {POP("#comp-o1", 1.6)}
    {POP("#comp-o2", 3.5)}
    {EXIT("comp", X("comp"))}
""")

# 4 question -------------------------------------------------------------------------------------
S["q"] = scene("q", CSS + "#q-t { position: absolute; left: 84px; top: 600px; width: 920px; font: 900 112px/1.05 Inter; letter-spacing: -0.035em; }\n", f"""
      {BB("q")}
      <div id="q-kick" class="kick">The question</div>
      <div id="q-t">Where does the <span class="g">randomness</span> come from?</div>
""", f"""
    {ENTER("q")}
    {KICK("q")}
    {EXIT("q", X("q"))}
""")

# 5 answer (apex) ---------------------------------------------------------------------------------
S["ans"] = scene("ans", CSS + """
#ans-card { position: absolute; left: 90px; top: 480px; width: 900px; padding: 40px; border-radius: 24px; background: #14213D; color: #E6D8BF; }
#ans-big { font: 900 120px/1 Inter; letter-spacing: -0.04em; color: #00C46A; }
#ans-l1 { font: 700 44px/1.3 Inter; margin-top: 24px; }
#ans-fix { position: absolute; left: 90px; top: 960px; padding: 18px 30px; border-radius: 16px; background: #00C46A; font: 900 52px/1 Inter; }
""", f"""
      {BB("ans")}
      <div id="ans-kick" class="kick">The answer</div>
      <div id="ans-card"><div id="ans-big">Batching.</div><div id="ans-l1">Your result depends on which other requests it’s batched with.</div></div>
      <div id="ans-fix">Fix: batch-invariant kernels</div>
""", f"""
    {ENTER("ans")}
    {KICK("ans")}
    tl.fromTo("#ans-card", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.4)" }}, 0.1);
    {CLIP("#ans-l1", 1.0, 0.6)}
    tl.to("#ans-big", {{ scale: 1.06, transformOrigin: "0% 50%", duration: 0.2, yoyo: true, repeat: 1 }}, 3.0);
    {POP("#ans-fix", 4.9)}
    {EXIT("ans", X("ans"))}
""")

# 6 point 1: the usual explanation is incomplete -------------------------------------------------
tree = "".join(f'<div class="p1-n" style="left:{120 + i * 100}px;top:860px">{v}</div>' for i, v in enumerate(["a", "b", "c", "d"]))
S["p1"] = scene("p1", CSS + """
.p1-n { position: absolute; width: 80px; height: 80px; border-radius: 50%; background: #3E5280; color: #F3EBDD; font: 900 36px/80px Inter; text-align: center; }
#p1-inc { position: absolute; left: 640px; top: 690px; padding: 12px 24px; border: 6px solid """ + RED + """; border-radius: 14px; color: """ + RED + """; font: 900 52px/1 Inter; transform: rotate(-6deg); }
""", f"""
      {BB("p1")}
      <div id="p1-kick" class="kick">Point 1 of 4</div>
      <div id="p1-ttl" class="ttl" style="font-size:104px">Not just <span class="g">floats</span></div>
      {pmap("p1", 0)}
      <div id="p1-eq" class="eq" style="left:90px;top:580px">(a + b) + c ≠ a + (b + c)</div>
      <div id="p1-l1" class="lbl" style="left:90px;top:690px">order of additions changes the result</div>
      <div id="p1-incw"><div id="p1-inc">incomplete</div></div>
      {tree}
      <div id="p1-l2" class="lbl" style="left:560px;top:870px">fixed order, every run</div>
      <div id="p1-ok" class="chip" style="left:560px;top:950px;background:#00C46A">run 1 = run 2</div>
""", f"""
    {ENTER("p1")}
    {KICK("p1")}
    {CLIP("#p1-ttl", 0.3)}
    {CLIP("#p1-eq", 1.7, 0.6)}
    {CLIP("#p1-l1", 4.6, 0.45)}
    tl.to("#p1-eq", {{ color: "{RED}", duration: 0.25, yoyo: true, repeat: 1, repeatDelay: 0.5 }}, 6.6);
    {POP("#p1-incw", 8.6)}
    tl.fromTo(".p1-n", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.25, stagger: 0.12, ease: "back.out(1.6)" }}, 10.0);
    {CLIP("#p1-l2", 10.4, 0.4)}
    {POP("#p1-ok", 12.6)}
    {EXIT("p1", X("p1"))}
""")

# 7 point 2: batch shape changes the kernel and the order -----------------------------------------
def bgrid(id_, x, rows):
    return f'<div id="{id_}">' + "".join(f'<div class="p2-c" style="left:{x + (i % 4) * 46}px;top:{760 + (i // 4) * 46}px"></div>' for i in range(rows * 4)) + "</div>"
S["p2"] = scene("p2", CSS + ".p2-c { position: absolute; width: 38px; height: 38px; border-radius: 6px; background: #576A99; }\n", f"""
      {BB("p2")}
      <div id="p2-kick" class="kick">Point 2 of 4</div>
      <div id="p2-ttl" class="ttl" style="font-size:104px">Batch <span class="g">shape</span></div>
      {pmap("p2", 1)}
      <div id="p2-a" class="chip" style="left:90px;top:580px;background:#00C46A">alone: output repeats</div>
      <div id="p2-b" class="chip" style="left:560px;top:580px;background:{LRED};color:#14213D;border:4px solid {RED}">many users: it doesn’t</div>
      <div class="lbl" style="left:90px;top:700px">batch of 1</div>{bgrid("p2-g1", 90, 1)}
      <div class="lbl" style="left:560px;top:700px">batch of 8</div>{bgrid("p2-g8", 560, 8)}
      <div id="p2-k1" class="chip" style="left:300px;top:760px;background:#14213D;color:#E6D8BF">kernel</div>
      <div id="p2-k2" class="chip" style="left:300px;top:830px;background:#14213D;color:#E6D8BF">tile size</div>
      <div id="p2-k3" class="chip" style="left:300px;top:900px;background:#14213D;color:#E6D8BF">split-K</div>
      <div id="p2-eq" class="eq" style="left:90px;top:1160px;font-size:56px">(a + b) + c  →  a + (b + c)</div>
""", f"""
    {ENTER("p2")}
    {KICK("p2")}
    {CLIP("#p2-ttl", 0.3)}
    {POP("#p2-a", 0.9)}
    {POP("#p2-b", 4.0)}
    tl.fromTo("#p2-g1 .p2-c, #p2-g8 .p2-c", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.12, stagger: 0.02, ease: "back.out(2)" }}, 6.0);
    {POP("#p2-k1", 8.1)}
    {POP("#p2-k2", 8.8)}
    {POP("#p2-k3", 10.0)}
    {CLIP("#p2-eq", 12.3, 0.6)}
    {EXIT("p2", X("p2"))}
""")

# 8 point 3: a near tie flips the token ---------------------------------------------------------------
S["p3"] = scene("p3", CSS, f"""
      {BB("p3")}
      <div id="p3-kick" class="kick">Point 3 of 4</div>
      <div id="p3-ttl" class="ttl" style="font-size:104px">Tiny diff, new <span class="g">token</span></div>
      {pmap("p3", 2)}
      <div class="lbl" style="left:90px;top:580px">token A</div><div id="p3-a" class="bar" style="left:300px;top:570px;width:520px;background:#14213D"></div>
      <div class="lbl" style="left:90px;top:670px">token B</div><div id="p3-b" class="bar" style="left:300px;top:660px;width:514px;background:#576A99"></div>
      <div id="p3-l0" class="lbl" style="left:90px;top:760px;opacity:.62">almost the same score (illustrative)</div>
      <div id="p3-r1" class="chip" style="left:90px;top:880px;background:#14213D;color:#F3EBDD">…not in a garage, but…</div>
      <div id="p3-r2" class="chip" style="left:90px;top:960px;background:{RED};color:#fff">…not in a boardroom…</div>
      <div class="lbl" style="left:90px;top:1050px;opacity:.62">one flipped token, a different rest of the answer</div>
""", f"""
    {ENTER("p3")}
    {KICK("p3")}
    {CLIP("#p3-ttl", 0.3)}
    tl.fromTo("#p3-a, #p3-b", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, stagger: 0.15, ease: "power2.out" }}, 0.6);
    {CLIP("#p3-l0", 2.4, 0.4)}
    tl.to("#p3-b", {{ scaleX: 1.03, duration: 0.25, ease: "power2.inOut" }}, 4.2);
    {POP("#p3-r1", 5.8)}
    {POP("#p3-r2", 6.3)}
    {EXIT("p3", X("p3"))}
""")

# 9 point 4: batch-invariant kernels ---------------------------------------------------------------------
sizes = "".join(f'<div class="p4-b" style="top:{820 + i * 80}px"><span class="lbl" style="position:static">batch of {b}</span><span class="p4-r">same result</span></div>' for i, b in enumerate([1, 4, 8]))
S["p4"] = scene("p4", CSS + """
.p4-b { position: absolute; left: 90px; width: 900px; height: 64px; display: flex; align-items: center; gap: 40px; }
.p4-r { padding: 10px 20px; border-radius: 12px; background: #00C46A; font: 900 30px/1 Inter; }
""", f"""
      {BB("p4")}
      <div id="p4-kick" class="kick">Point 4 of 4</div>
      <div id="p4-ttl" class="ttl" style="font-size:104px">Batch-<span class="g">invariant</span></div>
      {pmap("p4", 3)}
      <div id="p4-c1" class="chip" style="left:90px;top:580px;background:#14213D;color:#E6D8BF">RMSNorm</div>
      <div id="p4-c2" class="chip" style="left:330px;top:580px;background:#14213D;color:#E6D8BF">matrix multiply</div>
      <div id="p4-c3" class="chip" style="left:690px;top:580px;background:#14213D;color:#E6D8BF">attention</div>
      <div id="p4-l1" class="lbl" style="left:90px;top:700px">same summation order, every time</div>
      <div id="p4-bs">{sizes}</div>
""", f"""
    {ENTER("p4")}
    {KICK("p4")}
    {CLIP("#p4-ttl", 1.5)}
    {POP("#p4-c1", 3.1)}
    {POP("#p4-c2", 4.3)}
    {POP("#p4-c3", 6.1)}
    {CLIP("#p4-l1", 7.1, 0.45)}
    tl.fromTo("#p4-bs .p4-b", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.3, stagger: 0.3, ease: "expo.out" }}, 9.2);
    {EXIT("p4", X("p4"))}
""")

# 10 close: answer restated + credit + follow ---------------------------------------------------------------
S["close"] = scene("close", CSS + """
#close-t { position: absolute; left: 84px; top: 280px; width: 920px; font: 900 92px/1.05 Inter; letter-spacing: -0.035em; }
#close-src { position: absolute; left: 90px; top: 800px; width: 900px; }
#close-f { position: absolute; left: 90px; top: 1160px; font: 900 64px/1 Inter; letter-spacing: -0.02em; white-space: nowrap; }
""", f"""
      {BB("close")}
      <div id="close-kick" class="kick">So</div>
      <div id="close-t">Determinism is about <span class="g">batch invariance</span>, not just temperature.</div>
      <div id="close-src" class="pnl" style="height:220px"><div class="lbl" style="left:30px;top:30px;opacity:.62">research</div>
        <div class="lbl" style="left:30px;top:80px;font-size:34px">“Defeating Nondeterminism in LLM Inference”</div>
        <div id="close-au" class="lbl" style="left:30px;top:140px">Horace He · Thinking Machines Lab</div></div>
      <div id="close-f">Follow <span id="close-h" data-var-text="handle">@vr_waingankar</span> →</div>
""", f"""
    {ENTER("close")}
    {KICK("close")}
    {CLIP("#close-t", 0.2, 0.7)}
    tl.fromTo("#close-src", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.4)" }}, 3.6);
    {CLIP("#close-au", 5.9, 0.45)}
    {CLIP("#close-f", 8.6, 0.45)}
""")

os.makedirs(f"{OUT}/compositions", exist_ok=True)
for k, v in S.items():
    open(f"{OUT}/compositions/{k}.html", "w").write(v)
print("wrote", list(S))
