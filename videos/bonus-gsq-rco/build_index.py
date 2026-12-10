"""Write index.html from the VO layout. usage: python build_index.py <layout.json>"""
import json, re, sys, os
P = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(sys.argv[1]))
names = ["hook", "intro", "sit", "comp", "q", "ans", "p1", "p2", "p3", "p4", "close"]
starts, total = L["scene_starts"], L["total"]
f = lambda x: (f"{x:.3f}".rstrip("0").rstrip(".") if x % 1 else f"{x:.1f}")
hosts = []
for i, n in enumerate(names):
    d = (starts[i + 1] if i + 1 < len(names) else total) - starts[i]
    hosts.append(f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{f(starts[i])}" data-duration="{f(round(d, 3))}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>')
st = dict(zip(names, starts)); sfx = []; k = [0]
def add(id_, file, t, dur, vol, extra=""):
    k[0] += 1; sfx.append(f'      <audio id="{id_}" class="clip" src="assets/sfx/{file}" data-start="{t:.2f}" data-duration="{dur}" data-track-index="{9 + k[0]}" data-volume="{vol}"{extra}></audio>')
for i, n in enumerate(["intro", "sit", "comp", "q", "ans", "p1", "p2", "p3", "p4", "close"]):
    add(f"sfx-w{i + 1}", ["whoosh.mp3", "whoosh-short.mp3"][i % 2], st[n] - 0.35, 0.57, 0.2)
add("sfx-diff", "glitch-1.mp3", st["hook"] + 2.3, 0.7, 0.16, ' data-fade-out="0.3"')
add("sfx-math", "click.mp3", st["sit"] + 3.0, 0.37, 0.28)
add("sfx-err", "glitch-1.mp3", st["comp"] + 5.9, 0.7, 0.16, ' data-fade-out="0.3"')
add("sfx-ans", "impact-bass-1.mp3", st["ans"] + 0.1, 1.4, 0.26)
for j, t in enumerate([5.9, 6.2, 6.9]): add(f"sfx-b{j + 1}", "click-soft.mp3", st["p1"] + t, 0.37, 0.25)
add("sfx-best", "ping.mp3", st["p1"] + 8.1, 0.5, 0.2, ' data-fade-out="0.2"')
for j, t in enumerate([6.9, 9.1, 10.6]): add(f"sfx-s{j + 1}", "click-soft.mp3", st["p2"] + t, 0.37, 0.25)
add("sfx-tgt", "ping.mp3", st["p2"] + 12.1, 0.5, 0.2, ' data-fade-out="0.2"')
for j, t in enumerate([11.7, 12.8, 13.9]): add(f"sfx-c{j + 1}", "click-soft.mp3", st["p3"] + t, 0.37, 0.25)
add("sfx-low", "glitch-1.mp3", st["p4"] + 3.0, 0.6, 0.16, ' data-fade-out="0.2"')
add("sfx-pop", "pop.mp3", st["close"] + 0.3, 0.72, 0.3)
idx = open(f"{P}/../ep01-inference/index.html").read()
head = idx[:idx.index('      <div id="ground"></div>') + len('      <div id="ground"></div>\n')]
head = re.sub(r'(id="root"[^>]*data-duration=")[0-9.]+', rf'\g<1>{f(total)}', head)
tail = '    </div>\n    <script>\n      window.__timelines["main"] = gsap.timeline({ paused: true });\n    </script>\n  </body>\n</html>\n'
vo = f'      <audio id="vo" class="clip" src="assets/vo.m4a" data-start="0" data-duration="{f(total)}" data-track-index="2" data-volume="1"></audio>'
open(f"{P}/index.html", "w").write(head + "\n".join(hosts) + "\n" + vo + "\n" + "\n".join(sfx) + "\n" + tail)
