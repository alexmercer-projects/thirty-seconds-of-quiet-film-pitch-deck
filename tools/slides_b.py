import math
def _bars():
    seed=7; out=[]
    def rnd():
        nonlocal seed
        seed=(seed*9301+49297)%233280; return seed/233280
    for x in range(0,1400,8):
        quiet=560<=x<=880
        h=2 if quiet else 10+rnd()*(120 if x>1150 else 140)*(0.4+0.6*abs(math.sin(x/70)))
        out.append(f'<rect x="{x}" y="{90-h/2:.1f}" width="4" height="{h:.1f}" rx="2"/>')
    return "".join(out)
BARS=_bars()
SLIDES_B = []

T_GOLD = '''<svg viewBox="0 0 400 520" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="mg1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe0b8"/><stop offset=".55" stop-color="#f3a273"/><stop offset="1" stop-color="#b9566a"/></linearGradient></defs><rect width="400" height="520" fill="url(#mg1)"/><circle cx="250" cy="300" r="90" fill="#fff1d2" opacity=".9"/><path d="M0 360 C90 330 160 350 230 330 C300 310 350 330 400 320 V520 H0Z" fill="#7e4f7f" opacity=".8"/><g stroke="#2b1a36" stroke-width="5" fill="none" stroke-linecap="round"><path d="M90 520 C84 420 96 330 86 210"/><path d="M330 520 C336 440 326 360 340 280"/></g><g fill="#2b1a36"><path d="M86 210 c-30 -14 -64 -6 -86 14 c30 -8 58 -6 86 -14Z M86 210 c22 -30 58 -38 88 -30 c-30 8 -60 16 -88 30Z M86 210 c-8 -32 -36 -50 -64 -54 c22 18 42 32 64 54Z M86 210 c32 0 62 18 76 44 c-26 -18 -50 -30 -76 -44Z"/><path d="M340 280 c-26 -12 -56 -5 -76 12 c26 -7 52 -5 76 -12Z M340 280 c20 -26 52 -33 78 -26 c-26 7 -52 14 -78 26Z M340 280 c-7 -28 -32 -44 -56 -48 c19 16 37 28 56 48Z"/></g><path d="M0 470 H400 V520 H0Z" fill="#2b1a36"/></svg>'''
T_JAC = '''<svg viewBox="0 0 400 260" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="260" fill="#c9b8e6"/><g fill="#8a6cc0" opacity=".9"><circle cx="60" cy="40" r="70"/><circle cx="180" cy="20" r="80"/><circle cx="320" cy="50" r="90"/></g><g fill="#b39be0"><circle cx="110" cy="70" r="36"/><circle cx="260" cy="60" r="40"/></g><path d="M0 200 H400 V260 H0Z" fill="#e9e1d4"/><path d="M0 200 H400" stroke="#cfc3b2" stroke-width="2"/><g fill="#8a6cc0"><circle cx="40" cy="220" r="4"/><circle cx="70" cy="236" r="3"/><circle cx="120" cy="214" r="4"/><circle cx="160" cy="240" r="3.5"/><circle cx="210" cy="224" r="4"/><circle cx="250" cy="246" r="3"/><circle cx="300" cy="218" r="4"/><circle cx="350" cy="236" r="3.5"/><circle cx="380" cy="212" r="3"/><circle cx="95" cy="250" r="3"/><circle cx="330" cy="252" r="3"/></g></svg>'''
T_TAPE = '''<svg viewBox="0 0 400 260" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><radialGradient id="tung" cx="70%" cy="20%" r="80%"><stop offset="0" stop-color="#f6b46a"/><stop offset="1" stop-color="#3a2224"/></radialGradient></defs><rect width="400" height="260" fill="url(#tung)"/><g transform="translate(60 60)"><rect width="280" height="150" rx="12" fill="#2a1d22"/><circle cx="80" cy="64" r="44" fill="#e9dcc6"/><circle cx="80" cy="64" r="16" fill="#2a1d22"/><circle cx="200" cy="64" r="44" fill="#e9dcc6"/><circle cx="200" cy="64" r="16" fill="#2a1d22"/><path d="M80 108 H200" stroke="#6b3d2a" stroke-width="4"/><rect x="30" y="118" width="220" height="18" rx="4" fill="#3d2c32"/><g fill="#f3a273"><circle cx="50" cy="127" r="4"/><circle cx="70" cy="127" r="4"/></g><rect x="150" y="122" width="90" height="10" rx="2" fill="#f7efe3" opacity=".8"/></g></svg>'''
T_POOL = '''<svg viewBox="0 0 400 260" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="pl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9fe0ea"/><stop offset="1" stop-color="#2f6f86"/></linearGradient></defs><rect width="400" height="260" fill="url(#pl)"/><g fill="none" stroke="#e8fbff" stroke-width="3" stroke-linecap="round" opacity=".7"><path d="M20 50 q30 -14 60 0 t60 0 t60 0"/><path d="M160 110 q30 -14 60 0 t60 0 t60 0"/><path d="M0 170 q30 -14 60 0 t60 0"/><path d="M220 210 q30 -14 60 0 t60 0 t60 0"/></g><circle cx="300" cy="70" r="24" fill="#fff6e0" opacity=".85"/><path d="M0 0 H400 V18 H0Z" fill="#f7efe3"/></svg>'''
T_NIGHT = '''<svg viewBox="0 0 400 260" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="260" fill="#1b1626"/><g fill="#f7efe3"><circle cx="40" cy="30" r="1.6"/><circle cx="120" cy="60" r="1.2"/><circle cx="210" cy="24" r="1.4"/><circle cx="330" cy="50" r="1.6"/><circle cx="370" cy="20" r="1"/></g><path d="M0 190 C80 160 150 175 230 150 C300 130 350 150 400 140 V260 H0Z" fill="#2c2340"/><g fill="#f3a273"><rect x="40" y="200" width="4" height="4"/><rect x="70" y="214" width="4" height="4"/><rect x="120" y="196" width="4" height="4"/><rect x="180" y="222" width="4" height="4"/><rect x="240" y="190" width="4" height="4"/><rect x="300" y="210" width="4" height="4"/><rect x="350" y="200" width="4" height="4"/></g><rect x="150" y="70" width="110" height="80" rx="4" fill="#ffd98f"/><path d="M205 70 V150 M150 110 H260" stroke="#1b1626" stroke-width="4"/><g fill="#2b1a36"><circle cx="186" cy="118" r="13"/><path d="M168 150 c0 -18 10 -24 18 -24 s18 6 18 24Z"/><circle cx="226" cy="116" r="13"/><path d="M208 150 c0 -18 10 -24 18 -24 s18 6 18 24Z"/></g></svg>'''

SLIDES_B.append(("mood", "Visual tone", "s-mood", False, f'''
<p class="kick">Look and feel</p>
<h2 class="h">Golden hour, <em>always a little too late.</em></h2>
<div class="mood">
  <div class="tile big">{T_GOLD}<span class="cap">Exteriors<span class="more"> · the last forty minutes of sun</span></span></div>
  <div class="tile">{T_JAC}<span class="cap dk">Jacaranda season<span class="more"> · purple on every sidewalk</span></span></div>
  <div class="tile">{T_TAPE}<span class="cap">Tape and tungsten<span class="more"> · Dot's world</span></span></div>
  <div class="tile">{T_POOL}<span class="cap">Pool light<span class="more"> · the only cool color</span></span></div>
  <div class="tile">{T_NIGHT}<span class="cap">Night windows<span class="more"> · two people, one lamp</span></span></div>
</div>'''))

SLIDES_B.append(("sound", "Sound as story", "s-sound", True, f'''
<div>
  <p class="kick">Sound as story</p>
  <h2 class="h" style="color:#fff3e8">Silence is <em style="color:var(--apricot)">the score.</em></h2>
</div>
<svg class="wave-big" viewBox="0 0 1400 180" preserveAspectRatio="none" aria-hidden="true">
  <defs><linearGradient id="wv" x1="0" x2="1"><stop offset="0" stop-color="#8a6cc0"/><stop offset=".5" stop-color="#e2575f"/><stop offset="1" stop-color="#f3a273"/></linearGradient></defs>
  <g fill="url(#wv)">{BARS}</g>
  <g font-family="DM Mono,monospace" font-size="14" fill="#b9adc0" letter-spacing="1.5"><text x="0" y="176">00:00 THEO ARRIVES</text><text x="560" y="176">00:30 ROOM TONE</text><text x="1150" y="176">01:00 SOMEONE HUMS</text></g>
  <path d="M560 90 H880" stroke="#f3a273" stroke-width="2"/>
</svg>
<div class="rules">
  <div><span class="n">01</span><b>Every room gets its thirty seconds</b><p class="small">Twenty-three real, unscored beats of silence across the film. The audience learns to listen with Mara, and to wait for the noise that breaks it.</p></div>
  <div><span class="n">02</span><b>We hear what she hears</b><p class="small">Mara's point of view is sonic: a fridge hum, a ticking watch, Theo's breathing. When she starts hearing him differently, so do we.</p></div>
  <div><span class="n">03</span><b>Dot's tapes are the music</b><p class="small">For the first act, the only music is what's on Dot's reels. The first real score cue arrives in the pool house.</p></div>
</div>'''))

def art(bg, inner):
    return f'<svg viewBox="0 0 240 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="240" height="150" fill="{bg}"/>{inner}</svg>'

SLIDES_B.append(("setpieces", "Set pieces", "s-pieces", False, f'''
<p class="kick">Five scenes for the trailer</p>
<h2 class="h">Scenes people will <em>describe to their friends.</em></h2>
<div class="pieces">
  <div class="pc"><div class="art">{art('#f3a273','<rect x="50" y="70" width="140" height="44" rx="10" fill="#c0643f"/><rect x="60" y="54" width="120" height="26" rx="8" fill="#d97b56"/><rect x="104" y="116" width="34" height="10" fill="#2b1a36"/><g stroke="#2b1a36" stroke-width="3"><path d="M120 116 v-44"/></g><text x="120" y="38" text-anchor="middle" font-family="DM Mono,monospace" font-size="16" fill="#2b1a36">SOLD $40</text>')}</div><div class="bd"><span class="rm">Room 2 · living room</span><b>The sofa auction</b><p>Theo auctions the sofa Mara is lying under, recording, and she can't make a sound to stop him.</p></div></div>
  <div class="pc"><div class="art">{art('#c9b8e6','<g fill="#8a6cc0"><rect x="20" y="110" width="40" height="40"/><rect x="60" y="90" width="40" height="60"/><rect x="100" y="70" width="40" height="80"/><rect x="140" y="50" width="40" height="100"/><rect x="180" y="30" width="40" height="120"/></g><g fill="#231c2e" font-family="Fraunces,serif" font-size="24"><text x="34" y="104">♪</text><text x="114" y="64">♪</text><text x="194" y="24">♫</text></g>')}</div><div class="bd"><span class="rm">Room 11 · stairs</span><b>The stairs in F</b><p>Every step creaks a different note. Getting down quietly turns into a duet neither of them can stop.</p></div></div>
  <div class="pc"><div class="art">{art('#5fb0c4','<path d="M0 100 H240 V150 H0Z" fill="#2f6f86"/><g fill="none" stroke="#e8fbff" stroke-width="3" stroke-linecap="round"><path d="M30 120 q20 -8 40 0 t40 0"/><path d="M130 134 q20 -8 40 0 t40 0"/></g><circle cx="90" cy="78" r="14" fill="#2b1a36"/><circle cx="150" cy="78" r="14" fill="#2b1a36"/><text x="120" y="44" text-anchor="middle" font-family="DM Mono,monospace" font-size="16" fill="#fff3e8">00:30</text>')}</div><div class="bd"><span class="rm">Room 21 · pool house</span><b>Thirty perfect seconds</b><p>The first clean take. Thirty seconds of two faces on screen, in a theater that has gone completely still.</p></div></div>
  <div class="pc"><div class="art">{art('#2a1d22','<g transform="translate(60 30)"><circle cx="30" cy="40" r="28" fill="#e9dcc6"/><circle cx="30" cy="40" r="10" fill="#2a1d22"/><circle cx="90" cy="40" r="28" fill="#e9dcc6"/><circle cx="90" cy="40" r="10" fill="#2a1d22"/><path d="M30 68 H90" stroke="#f3a273" stroke-width="3"/></g><rect x="40" y="112" width="160" height="16" rx="3" fill="#f3a273"/><text x="120" y="124" text-anchor="middle" font-family="DM Mono,monospace" font-size="11" fill="#2a1d22">FOR WHOEVER FINDS IT</text>')}</div><div class="bd"><span class="rm">The foley closet</span><b>Dot's last tape</b><p>Behind the coconut shells: the tape that names who Dot loved. It's someone Mara has met.</p></div></div>
  <div class="pc"><div class="art">{art('#f2b8b0','<g fill="#231c2e" opacity=".85">' + ''.join(f'<circle cx="{14+i*22}" cy="{96+(i%3)*10}" r="9"/><rect x="{6+i*22}" y="{106+(i%3)*10}" width="16" height="40" rx="6"/>' for i in range(11)) + '</g><text x="120" y="50" text-anchor="middle" font-family="Fraunces,serif" font-style="italic" font-size="26" fill="#231c2e">shh.</text>')}</div><div class="bd"><span class="rm">Room 24 · the house, full</span><b>Four hundred strangers</b><p>Sale day. Theo asks a packed house for thirty seconds of quiet, and gets it, for Mara.</p></div></div>
</div>'''))

SLIDES_B.append(("whynow", "Why now", "s-why", False, '''
<div class="split">
  <div>
    <p class="kick">Why now</p>
    <h2 class="h">A love story about listening, <em>in a very loud year.</em></h2>
  </div>
  <div class="reasons">
    <div class="reason"><span class="n">i.</span><div><b>People miss romantic comedies made for grown-ups</b><p>Ones with jobs, history and real stakes, built to be watched together on a couch and then quoted for years.</p></div></div>
    <div class="reason"><span class="n">ii.</span><div><b>Below-the-line Hollywood is a fresh setting</b><p>Not stars and premieres, but the people who make movies sound right. A world audiences have never been inside, explained through a love story.</p></div></div>
    <div class="reason"><span class="n">iii.</span><div><b>Everyone is clearing out somebody's house</b><p>Estate sales, downsizing parents, a lifetime in boxes. The film turns a common, tender chore into a reason to fall in love.</p></div></div>
    <div class="reason"><span class="n">iv.</span><div><b>Silence plays as an event</b><p>A rom-com with a built-in hook for trailers and clips: the moment a whole audience goes quiet with the characters.</p></div></div>
  </div>
</div>'''))

SLIDES_B.append(("audience", "Audience", "s-aud", True, '''
<div class="split">
  <div>
    <p class="kick">Who it's for</p>
    <h2 class="h" style="color:#fff3e8">Date night, <em style="color:var(--apricot)">and the group chat after.</em></h2>
    <p class="small" style="margin-top:calc(var(--u)*1.6)">Built first for streaming, with a light theatrical window an option, not a requirement. Audience groups here are the target, not research findings.</p>
  </div>
  <div class="aud">
    <div class="box"><span class="k">Core</span><b>Rom-com regulars, 25 to 54</b><p>Mostly women, often watching with a partner or friends. They want banter, heart and an ending they can feel.</p></div>
    <div class="box"><span class="k">Next ring</span><b>Craft and film lovers</b><p>People who watch the behind-the-scenes extras. The sound world is catnip for them.</p></div>
    <div class="box"><span class="k">Also</span><b>Anyone who has emptied a parent's house</b><p>The tapes, the junk drawer, the lamp nobody wants and nobody can throw out.</p></div>
    <div class="box"><span class="k">And</span><b>Los Angeles itself</b><p>The east side, the jacarandas and the leaf blowers, told by people who live there.</p></div>
    <div class="box wide"><span class="k">The hook</span><p class="hook">"Shh. Thirty seconds." A trailer that goes silent halfway through, and a clip made for phones: two faces, no sound, then a leaf blower.</p></div>
  </div>
</div>'''))

SLIDES_B.append(("format", "Format", "s-fmt", False, '''
<p class="kick">Format and scale</p>
<h2 class="h">Built to be made <em>small and look big.</em></h2>
<div class="fmt">
  <div class="spec">
    <div><span class="k">Format</span><b>Feature film</b></div>
    <div><span class="k">Runtime</span><b>About 105 minutes</b></div>
    <div><span class="k">Main location</span><b>One house, about two thirds of pages</b></div>
    <div><span class="k">Other locations</span><b>Six, all in Los Angeles</b></div>
    <div><span class="k">Cast</span><b>Two leads, four supporting, one voice</b></div>
    <div><span class="k">Period</span><b>Present day, late spring</b></div>
    <div><span class="k">Shoot (illustrative)</span><b>About 28 days</b></div>
    <div><span class="k">Effects</span><b>None to speak of</b></div>
  </div>
  <div class="tier">
    <span class="illus">Illustrative only</span>
    <h3>Contained, lower-mid budget tier</h3>
    <div class="ladder" aria-label="Budget tier, illustrative"><span>Micro</span><span class="on">Lower-mid</span><span>Mid</span><span>Studio</span></div>
    <p class="small">One house and a short location list keep company moves and set builds down, so more of the money ends up on screen and on cast.</p>
    <div class="split-bar" aria-hidden="true"><i style="width:30%;background:var(--terra)"></i><i style="width:32%;background:var(--apricot)"></i><i style="width:14%;background:var(--jac)"></i><i style="width:12%;background:var(--pool)"></i><i style="width:12%;background:var(--sage)"></i></div>
    <div class="keys"><span><i style="background:var(--terra)"></i>Cast and creative, 30%</span><span><i style="background:var(--apricot)"></i>Shoot and crew, 32%</span><span><i style="background:var(--jac)"></i>Post and sound, 14%</span><span><i style="background:var(--pool)"></i>House and design, 12%</span><span><i style="background:var(--sage)"></i>Other and contingency, 12%</span></div>
    <p class="fine" style="color:var(--muted);padding-top:0">A sketch of how the money could be split, to show scale. Not a budget, a quote or a forecast. No revenue is projected.</p>
  </div>
</div>'''))

SLIDES_B.append(("note", "Writer's note", "s-note", False, '''
<div>
  <p class="kick">A note from the writer</p>
  <h2 class="h">Why <em>this</em> story.</h2>
  <svg viewBox="0 0 260 120" style="width:calc(var(--u)*18);margin-top:calc(var(--u)*2.4)" aria-hidden="true"><path d="M0 60 H60 l6 -22 l6 44 l6 -32 l6 18 l6 -8 H254" fill="none" stroke="#e2575f" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <p class="small" style="margin-top:calc(var(--u)*1)">Part of the fictional project. The writer, like everyone in this deck, is made up.</p>
</div>
<div class="letter">
  <p class="first">The first time I heard room tone being recorded, a whole film crew stood still for thirty seconds while somebody's grandmother's kitchen hummed. Nobody filmed anything. It was the most intimate thing I had ever seen on a set.</p>
  <p>I wanted to write a romance that lives inside that pause: two people who fill silence for a living in opposite ways, one by removing every sound, one by talking over all of it, forced to share a house full of a stranger's life.</p>
  <p>It's a comedy because grief is funny up close, and because a man narrating a teapot's backstory to a woman in headphones is funny anywhere. It's a love story because the thing they both need is the same: somebody who will be quiet with them.</p>
  <p class="sig">The writer, Thirty Seconds of Quiet</p>
</div>'''))

SLIDES_B.append(("end", "Thank you", "s-end", True, '''
<svg class="sun" viewBox="0 0 400 400" aria-hidden="true"><defs><radialGradient id="es" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f3a273" stop-opacity=".9"/><stop offset=".6" stop-color="#e2575f" stop-opacity=".35"/><stop offset="1" stop-color="#8a6cc0" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="200" r="200" fill="url(#es)"/></svg>
<p class="kick">Thank you</p>
<h2>Thank you <em>for being quiet</em><br>for thirty seconds.</h2>
<div class="ends">
  <div><span class="k">About this deck</span><p>A concept demo. Thirty Seconds of Quiet, Corbel Lane Pictures, the writer and every character, place and figure are made up. No talent, director, financier or distributor is attached. Contact for the project: development@example.com, (555) 0142.</p></div>
  <div><span class="k">Who made it</span><p>Deck written and designed by Alex Mercer, as a sample of pitch-deck work. More work at <a href="https://alexmercerprojects.com/">alexmercerprojects.com</a>, or email <a href="mailto:alexmercer.projects@gmail.com">alexmercer.projects@gmail.com</a>.</p></div>
</div>'''))
