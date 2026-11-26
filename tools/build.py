"""Assemble index.html from the slide sources. Run: python3 tools/build.py"""
import pathlib, sys
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from slides_a import SLIDES_A
from slides_b import SLIDES_B
root = here.parent
slides = SLIDES_A + SLIDES_B
total = len(slides)
out = [(here / "head.html").read_text()]
for i, (sid, name, cls, dark, body) in enumerate(slides, 1):
    n = f"{i:02d}"
    out.append(f'''<figure class="frame" id="{sid}" data-name="{name}">
<section class="slide {cls}{' dark' if dark else ''}" aria-label="Slide {i} of {total}: {name}"><div class="in">{body}
<div class="chrome"><span><span class="ct">Thirty Seconds of Quiet · </span>{n}</span><span class="lbl">Concept demo · Fictional project</span></div>
</div></section>
<figcaption><span>{n} · {name}</span><span>{n} / {total}</span></figcaption>
</figure>''')
out.append((here / "tail.html").read_text())
(root / "index.html").write_text("\n".join(out))
print(f"index.html: {total} slides")
