# Slide bodies, part A (1-8). Each entry: (id, short name, css class, dark?, inner html)
TITLE_SCENE = r'''
<svg class="scene" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs>
    <radialGradient id="sunGlow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff4d6"/><stop offset=".45" stop-color="#ffd9a0" stop-opacity=".9"/><stop offset="1" stop-color="#ffb98a" stop-opacity="0"/></radialGradient>
    <linearGradient id="hillA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a7678f"/><stop offset="1" stop-color="#6e4a87"/></linearGradient>
    <linearGradient id="hillB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4f86"/><stop offset="1" stop-color="#3d2b55"/></linearGradient>
    <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1df"/><stop offset="1" stop-color="#f2c9a9"/></linearGradient>
    <linearGradient id="pool" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd3df"/><stop offset="1" stop-color="#3f8ea6"/></linearGradient>
    <linearGradient id="glow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe7a6"/><stop offset="1" stop-color="#f6a85f"/></linearGradient>
  </defs>
  <circle cx="1120" cy="470" r="300" fill="url(#sunGlow)"/>
  <circle cx="1120" cy="470" r="118" fill="#fff0cf" opacity=".95"/>
  <path d="M0 560 C180 500 300 520 420 470 C560 410 700 470 830 430 C980 385 1080 450 1210 420 C1360 385 1480 430 1600 400 V900 H0Z" fill="url(#hillA)" opacity=".75"/>
  <path d="M0 640 C220 600 340 620 520 580 C700 540 820 600 1000 575 C1180 550 1350 590 1600 560 V900 H0Z" fill="url(#hillB)"/>
  <!-- palms -->
  <g fill="none" stroke="#2b1a36" stroke-linecap="round">
    <path d="M1470 760 C1462 600 1478 430 1462 250" stroke-width="7"/>
    <path d="M1532 760 C1540 620 1520 480 1548 340" stroke-width="6"/>
    <path d="M760 700 C752 600 764 520 750 420" stroke-width="5"/>
  </g>
  <g fill="#2b1a36">
    <path d="M1462 250 c-40 -20 -90 -10 -120 20 c40 -10 80 -8 120 -20Z M1462 250 c30 -40 80 -50 120 -40 c-40 10 -80 22 -120 40Z M1462 250 c-10 -45 -50 -70 -90 -75 c30 25 60 45 90 75Z M1462 250 c20 -40 10 -80 -10 -105 c0 35 5 70 10 105Z M1462 250 c45 0 85 25 105 60 c-35 -25 -70 -40 -105 -60Z M1462 250 c-30 15 -60 50 -65 90 c20 -35 40 -65 65 -90Z"/>
    <path d="M1548 340 c-35 -18 -78 -8 -104 18 c35 -9 70 -7 104 -18Z M1548 340 c26 -34 70 -44 104 -34 c-35 9 -70 19 -104 34Z M1548 340 c-9 -40 -43 -60 -78 -64 c26 22 52 39 78 64Z M1548 340 c38 0 74 22 90 52 c-30 -22 -60 -34 -90 -52Z M1548 340 c-26 13 -52 43 -56 78 c17 -30 34 -56 56 -78Z"/>
    <path d="M750 420 c-30 -15 -66 -7 -88 15 c30 -8 60 -6 88 -15Z M750 420 c22 -29 59 -37 88 -29 c-29 7 -59 16 -88 29Z M750 420 c-8 -34 -36 -51 -66 -55 c22 19 44 33 66 55Z M750 420 c32 0 62 18 76 44 c-25 -18 -51 -29 -76 -44Z"/>
  </g>
  <!-- jacaranda -->
  <g>
    <path d="M905 760 C910 690 900 650 880 610 M905 700 C930 660 960 640 990 630 M890 640 C860 620 840 600 830 575" stroke="#3a2340" stroke-width="9" fill="none" stroke-linecap="round"/>
    <g fill="#9b7bd1"><circle cx="840" cy="560" r="62"/><circle cx="905" cy="530" r="70"/><circle cx="985" cy="560" r="64"/><circle cx="950" cy="605" r="52"/><circle cx="870" cy="612" r="46"/></g>
    <g fill="#bba3ea" opacity=".8"><circle cx="880" cy="520" r="30"/><circle cx="960" cy="540" r="26"/><circle cx="835" cy="560" r="20"/><circle cx="1000" cy="585" r="18"/></g>
    <g fill="#c9b6ef"><circle cx="820" cy="770" r="5"/><circle cx="860" cy="790" r="4"/><circle cx="960" cy="785" r="5"/><circle cx="1010" cy="772" r="3.5"/><circle cx="905" cy="800" r="4"/></g>
  </g>
  <!-- house -->
  <g>
    <path d="M1040 520 h330 v260 h-330Z" fill="url(#wall)"/>
    <path d="M1020 525 l185 -95 l185 95Z" fill="#c2603d"/>
    <path d="M1020 525 l185 -95 l185 95" fill="none" stroke="#8f3f2a" stroke-width="5"/>
    <path d="M1180 445 h50 v-60 h-50Z" fill="#f2c9a9"/><path d="M1172 388 h66 v-12 h-66Z" fill="#c2603d"/>
    <path d="M1075 640 v-50 a32 32 0 0 1 64 0 v50Z" fill="url(#glow)"/>
    <path d="M1271 640 v-50 a32 32 0 0 1 64 0 v50Z" fill="url(#glow)"/>
    <path d="M1172 780 v-95 a33 33 0 0 1 66 0 v95Z" fill="#5a3442"/>
    <path d="M1195 470 a10 10 0 0 1 20 0 v14 h-20Z" fill="#ffe7a6"/>
    <g stroke="#8f3f2a" stroke-width="3"><path d="M1107 590 v50 M1303 590 v50 M1075 615 h64 M1271 615 h64"/></g>
    <path d="M1060 780 h290" stroke="#d8a587" stroke-width="6"/>
    <path d="M1300 700 h120 v80 h-120Z" fill="#f6d6bd"/><path d="M1290 702 h140 l-10 -18 h-120Z" fill="#c2603d"/>
  </g>
  <!-- pool -->
  <path d="M960 815 h470 l40 45 h-560Z" fill="url(#pool)"/>
  <g stroke="#e6fbff" stroke-width="3" stroke-linecap="round" opacity=".75" fill="none"><path d="M1010 835 q20 -6 40 0 t40 0"/><path d="M1200 846 q20 -6 40 0 t40 0"/><path d="M1320 830 q15 -5 30 0"/></g>
  <!-- ground -->
  <path d="M0 790 H1600 V900 H0Z" fill="#2b1a36"/>
  <!-- the flat line -->
  <g transform="translate(0 818)">
    <path d="M80 0 H700 l6 -2 l5 3 l5 -1 H1520" stroke="#f3a273" stroke-width="2.5" fill="none" stroke-linecap="round"/>
    <circle cx="80" cy="0" r="5" fill="#e2575f"/>
  </g>
</svg>'''

SLIDES_A = []

SLIDES_A.append(("title", "Title", "s-title", False, f'''
{TITLE_SCENE}
<div class="copy">
  <p class="presents">Corbel Lane Pictures presents</p>
  <h2 id="t-title">Thirty Seconds <em>of Quiet</em></h2>
  <p class="tag">A romantic comedy in twenty-three rooms.</p>
</div>'''))

SLIDES_A.append(("logline", "Logline", "s-log", False, '''
<svg class="wave" viewBox="0 0 220 50" aria-hidden="true"><path d="M0 25 h20 l4 -14 l4 26 l4 -20 l4 12 l4 -6 h26 l3 -3 l3 5 h148" fill="none" stroke="#e2575f" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="214" cy="25" r="4" fill="#231c2e"/></svg>
<p class="kick">Logline</p>
<blockquote>A sound editor who has spent her career erasing noise has twelve days to record thirty seconds of silence in every room of her late mentor's house, <mark>and the estate-sale man emptying it will not stop talking.</mark></blockquote>
<div class="facts">
  <div><span class="k">Genre</span><span class="v">Romantic comedy</span></div>
  <div><span class="k">Length</span><span class="v">Feature, about 105 min</span></div>
  <div><span class="k">Rating target</span><span class="v">PG-13</span></div>
  <div><span class="k">Setting</span><span class="v">Los Feliz, Los Angeles, now</span></div>
  <div><span class="k">Stage</span><span class="v">Script in development</span></div>
</div>'''))

SLIDES_A.append(("rule", "The premise", "s-rule", False, '''
<div>
  <p class="kick">The premise</p>
  <h2 class="h">One house. One rule. <em>Two people</em> who are bad at it.</h2>
  <div class="card-note" style="margin-top:calc(var(--u)*3)">Before anything leaves the house, record every room the way it is. Thirty seconds each. Nobody talks.<span class="sig">Dot, in pencil, taped inside the fuse box</span></div>
</div>
<div class="three">
  <div class="row"><span class="n">23</span><div><b>Rooms to record</b><p class="small">Each needs thirty clean seconds of "room tone", the sound of a space when nobody is in it. Mara has to do it before a single lamp is sold.</p></div></div>
  <div class="row"><span class="n">12</span><div><b>Days until the sale</b><p class="small">Theo has already booked the estate sale. Every day the house stays full costs him money and the family who hired him patience.</p></div></div>
  <div class="row"><span class="n">0</span><div><b>Takes he hasn't ruined</b><p class="small">He hums. He narrates. He tells a teapot's life story to a buyer on speakerphone. The rule is simple and he can't follow it, and she can't stop listening.</p></div></div>
</div>'''))

SLIDES_A.append(("tone", "Tone", "s-tone", True, '''
<div style="display:flex;flex-direction:column">
  <p class="kick">Tone</p>
  <h2 class="h" style="color:#fff3e8">Fast mouths, <em style="color:var(--apricot)">slow hearts.</em></h2>
  <div class="comps">
    <div class="comp"><span class="ic" style="background:var(--apricot)">A</span><div><b>The rhythm of a classic screwball two-hander</b><p class="small">Overlapping dialogue, a ticking clock and two people who are sharpest when they disagree.</p></div></div>
    <div class="comp"><span class="ic" style="background:var(--jac-soft)">B</span><div><b>The warmth of a grounded indie romance</b><p class="small">Nobody is a type. The jokes come from who they are, and the sad parts are allowed to be sad.</p></div></div>
    <div class="comp"><span class="ic" style="background:var(--pool)">C</span><div><b>A workplace comedy where the job is the plot</b><p class="small">Real craft, done right on screen: how room tone is recorded, how an estate sale is priced.</p></div></div>
  </div>
  <p class="fine">Comparisons describe tone only. No talent, director or distributor is attached.</p>
</div>
<div class="dials" role="list" aria-label="Tone settings">
  <div class="dial" role="listitem"><span class="lo">Quiet</span><span class="track"><i style="width:82%"></i><b style="left:82%"></b></span><span class="hi">Banter</span></div>
  <div class="dial" role="listitem"><span class="lo">Cool</span><span class="track"><i style="width:90%"></i><b style="left:90%"></b></span><span class="hi">Heart</span></div>
  <div class="dial" role="listitem"><span class="lo">Grounded</span><span class="track"><i style="width:30%"></i><b style="left:30%"></b></span><span class="hi">Heightened</span></div>
  <div class="dial" role="listitem"><span class="lo">Sweet</span><span class="track"><i style="width:22%"></i><b style="left:22%"></b></span><span class="hi">Raunchy</span></div>
  <div class="dial" role="listitem"><span class="lo">Dry eyes</span><span class="track"><i style="width:58%"></i><b style="left:58%"></b></span><span class="hi">Tears</span></div>
  <div class="dial" role="listitem"><span class="lo">Anywhere</span><span class="track"><i style="width:94%"></i><b style="left:94%"></b></span><span class="hi">Only LA</span></div>
</div>'''))

SLIDES_A.append(("synopsis", "Synopsis", "s-syn", False, '''
<p class="kick">Synopsis</p>
<h2 class="h">Twelve days, twenty-three rooms, <em>one very loud man.</em></h2>
<div class="acts">
  <div class="act" style="--c:var(--terra)"><span class="an">Act one</span><h3>The will</h3><p>Mara Lindqvist can scrub a car alarm out of a confession scene without touching a word. When her mentor Dot Halloran, a legend of Hollywood sound, dies at 81, she leaves Mara a job instead of money: record the room tone of all 23 rooms in her Los Feliz house before it's sold.</p><p>The family has already hired Theo Abara to run the estate sale. He sells things by telling their stories, loudly, to anyone. They are stuck with each other.</p></div>
  <div class="act" style="--c:var(--jac)"><span class="an">Act two</span><h3>The tapes</h3><p>She tapes QUIET signs to doors. He lets buyers preview the den. Every failed take turns into a conversation. In each room Mara finds one of Dot's old reel tapes, hidden where only a sound person would look, and on them, a love story Dot never told anyone.</p><p>Theo, who can read a life from a junk drawer, helps her decode them. In the pool house they finally get a perfect thirty seconds and realize they were both holding their breath for the wrong reason.</p></div>
  <div class="act" style="--c:var(--pool-deep)"><span class="an">Act three</span><h3>The last room</h3><p>Mara's ex, now a podcast producer, offers real money for Dot's tapes. She says yes to keep the house, and Theo feels like one more thing she priced. Then she notices Dot's list has 24 entries. The last one isn't a room. It reads "the house, full".</p><p>On sale day, with four hundred strangers inside, Mara pulls the tapes, and Theo gets the whole crowd to go quiet for thirty seconds. They don't make it to thirty.</p></div>
</div>'''))

def portrait(bg1,bg2,fig,acc,kind):
    if kind=="mara":
        props='''<g transform="translate(560 40)"><rect x="0" y="40" width="150" height="90" rx="10" fill="#2b1a36"/><circle cx="45" cy="85" r="26" fill="#f7efe3"/><circle cx="45" cy="85" r="10" fill="#2b1a36"/><circle cx="110" cy="85" r="26" fill="#f7efe3"/><circle cx="110" cy="85" r="10" fill="#2b1a36"/><path d="M45 59 C70 40 90 40 110 59" fill="none" stroke="#2b1a36" stroke-width="5"/></g>
        <path d="M0 210 h180 l6 -10 l6 16 l6 -8 h460" stroke="#fff3e8" stroke-width="3" fill="none" opacity=".6"/>'''
        person='''<g transform="translate(250 40)"><path d="M40 260 C40 170 80 150 120 150 C160 150 200 170 200 260Z" fill="#2b1a36"/><circle cx="120" cy="100" r="46" fill="#c78d6d"/><path d="M70 104 C62 40 120 30 150 44 C178 56 182 90 172 112 C168 84 152 70 126 70 C100 70 84 84 70 104Z" fill="#2b1a36"/><path d="M58 96 a62 62 0 0 1 124 0" fill="none" stroke="#e2575f" stroke-width="10" stroke-linecap="round"/><path d="M100 104 q8 6 16 0 M128 104 q8 6 16 0" fill="none" stroke="#2b1a36" stroke-width="3.5" stroke-linecap="round"/><path d="M110 124 q10 5 20 0" fill="none" stroke="#2b1a36" stroke-width="3" stroke-linecap="round"/><rect x="48" y="88" width="22" height="34" rx="9" fill="#e2575f"/><rect x="170" y="88" width="22" height="34" rx="9" fill="#e2575f"/></g>'''
    else:
        props='''<g transform="translate(70 60)"><path d="M0 150 h120 v-8 h-120Z" fill="#2b1a36"/><path d="M20 142 l15 -60 h50 l15 60Z" fill="#f3a273"/><path d="M60 82 v-30" stroke="#2b1a36" stroke-width="5"/><path d="M30 52 h60 l-10 -30 h-40Z" fill="#fff3e8"/></g>
        <g transform="translate(560 70)"><rect width="110" height="70" rx="6" fill="#fff3e8" transform="rotate(-8)"/><text x="18" y="44" font-family="DM Mono,monospace" font-size="26" fill="#2b1a36" transform="rotate(-8)">$12</text></g>'''
        person='''<g transform="translate(250 40)"><path d="M30 260 C30 172 78 150 120 150 C162 150 210 172 210 260Z" fill="#f3a273"/><path d="M96 150 l24 40 l24 -40" fill="#fff3e8"/><circle cx="120" cy="100" r="46" fill="#7a4a35"/><path d="M74 92 C76 52 104 44 124 46 C150 48 168 62 166 94 C156 76 136 70 120 72 C102 74 86 80 74 92Z" fill="#1d1420"/><circle cx="104" cy="100" r="4" fill="#1d1420"/><circle cx="136" cy="100" r="4" fill="#1d1420"/><path d="M98 120 q22 16 44 0" fill="none" stroke="#1d1420" stroke-width="4" stroke-linecap="round"/></g>'''
    return f'''<svg viewBox="0 0 740 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="pg-{kind}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient></defs><rect width="740" height="300" fill="url(#pg-{kind})"/><circle cx="600" cy="230" r="150" fill="{acc}" opacity=".35"/>{props}{person}<rect y="200" width="740" height="100" fill="url(#fade-{kind})"/><linearGradient id="fade-{kind}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1626" stop-opacity="0"/><stop offset="1" stop-color="#1b1626" stop-opacity=".55"/></linearGradient></svg>'''

SLIDES_A.append(("leads", "The leads", "s-leads", False, f'''
<div class="lead-card">
  <div class="portrait">{portrait("#5fb0c4","#2f6f86","","#9b7bd1","mara")}<div class="nm"><b>Mara Lindqvist</b><span>34 · dialogue editor</span></div></div>
  <div>
    <p class="q">"I can take a helicopter out of a wedding. I can't get one man to stop saying 'okay, okay, okay'."</p>
    <dl>
      <dt>Who</dt><dd>The best dialogue editor nobody has heard of. Lives in headphones. Hears a lie under a leaf blower.</dd>
      <dt>Wants</dt><dd>To finish Dot's list perfectly and keep the house that taught her everything.</dd>
      <dt>Needs</dt><dd>To stop cleaning up her own life like it's a bad take.</dd>
    </dl>
  </div>
</div>
<div class="lead-card">
  <div class="portrait">{portrait("#f3a273","#c0643f","","#e2575f","theo")}<div class="nm"><b>Theo Abara</b><span>37 · estate-sale man</span></div></div>
  <div>
    <p class="q">"Nobody buys a lamp. They buy the night somebody read under it. You just have to tell them which night."</p>
    <dl>
      <dt>Who</dt><dd>Runs Second Act Estate Sales with his teenage niece. Can price a room in four minutes and talk for forty.</dd>
      <dt>Wants</dt><dd>One clean, fast sale, so he can finally pay back his sister.</dd>
      <dt>Needs</dt><dd>To be quiet long enough to hear what he actually wants.</dd>
    </dl>
  </div>
</div>'''))

def av(c1,c2):
    return f'background:radial-gradient(circle at 35% 30%,{c1},{c2})'

SLIDES_A.append(("ensemble", "Around them", "s-ens", False, f'''
<p class="kick">Around them</p>
<h2 class="h">A small cast, <em>a big house.</em></h2>
<div class="ensemble">
  <div class="ens"><span class="av" style="{av('#d9c7f2','#8a6cc0')}"></span><span class="r">Heard, never seen</span><b>Dot Halloran</b><p>81, gone before page one. Her voice on the hidden tapes is the film's third lead: funny, bossy, and in love with someone she never named.</p></div>
  <div class="ens"><span class="av" style="{av('#ffd0b5','#e2575f')}"></span><span class="r">The cash box</span><b>Ruthie Abara</b><p>16, Theo's niece. Runs the money, the Instagram and her uncle. Ruthless at haggling, secretly rooting for Mara.</p></div>
  <div class="ens"><span class="av" style="{av('#cfeaf0','#2f6f86')}"></span><span class="r">The ex</span><b>Graham Pell</b><p>Mara's ex, now a podcast producer. Not a villain. Just a man who hears a story and thinks "six episodes".</p></div>
  <div class="ens"><span class="av" style="{av('#e5ecd6','#93a37a')}"></span><span class="r">Next door</span><b>Inés Ochoa</b><p>Dot's neighbor of forty years, owner of the loudest leaf blower in Los Feliz, and the only one who knows who the tapes are about.</p></div>
</div>
<p class="gag"><b>Running gag</b>Every time a take is nearly perfect, something in Los Angeles makes a noise. By act three the audience is holding its breath with them.</p>'''))

PLAN_SVG = r'''
<svg class="plan" viewBox="0 0 860 560" role="img" aria-labelledby="plan-t">
  <title id="plan-t">Floor plan of Dot's house with 23 numbered rooms across two floors, a pool house, a garage and a foley closet, with four marked set pieces</title>
  <defs><pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0v8" stroke="#c0643f" stroke-opacity=".25" stroke-width="3"/></pattern></defs>
  <g font-size="11" fill="#6f6272" letter-spacing="1.5"><text x="20" y="22">GROUND FLOOR</text><text x="470" y="22">UPSTAIRS</text></g>
  <g fill="#fffaf2" stroke="#231c2e" stroke-width="2.4">
    <rect x="20" y="34" width="420" height="330" rx="4"/>
    <rect x="470" y="34" width="370" height="330" rx="4"/>
    <rect x="20" y="400" width="210" height="140" rx="4"/>
    <rect x="250" y="400" width="190" height="140" rx="4"/>
  </g>
  <rect x="470" y="400" width="370" height="140" rx="70" fill="#8fd3df" stroke="#2f6f86" stroke-width="2.4"/>
  <g stroke="#231c2e" stroke-width="1.4" fill="none">
    <path d="M160 34v120 M300 34v120 M20 154h420 M120 154v210 M260 154v100 M260 254h180 M340 254v110 M120 264h140 M200 264v100"/>
    <path d="M590 34v110 M720 34v110 M470 144h370 M560 144v220 M660 144v90 M560 234h280 M760 234v130 M660 300h100"/>
    <path d="M120 400v140 M20 470h100 M330 400v140"/>
  </g>
  <rect x="380" y="270" width="50" height="84" fill="url(#hatch)" stroke="none"/>
  <g fill="#231c2e">
    <text x="34" y="62"><tspan font-size="17" font-weight="500" fill="#c0643f">1</tspan><tspan x="34" dy="15" font-size="10">entry</tspan></text><text x="174" y="62"><tspan font-size="17" font-weight="500" fill="#c0643f">2</tspan><tspan x="174" dy="15" font-size="10">living room</tspan></text><text x="314" y="62"><tspan font-size="17" font-weight="500" fill="#c0643f">3</tspan><tspan x="314" dy="15" font-size="10">dining</tspan></text>
    <text x="34" y="182"><tspan font-size="17" font-weight="500" fill="#c0643f">4</tspan><tspan x="34" dy="15" font-size="10">den</tspan></text><text x="134" y="182"><tspan font-size="17" font-weight="500" fill="#c0643f">5</tspan><tspan x="134" dy="15" font-size="10">piano room</tspan></text><text x="274" y="182"><tspan font-size="17" font-weight="500" fill="#c0643f">6</tspan><tspan x="274" dy="15" font-size="10">kitchen</tspan></text>
    <text x="134" y="292"><tspan font-size="17" font-weight="500" fill="#c0643f">7</tspan><tspan x="134" dy="15" font-size="10">bath</tspan></text><text x="214" y="292"><tspan font-size="17" font-weight="500" fill="#c0643f">8</tspan><tspan x="214" dy="15" font-size="10">laundry</tspan></text><text x="34" y="292"><tspan font-size="17" font-weight="500" fill="#c0643f">9</tspan><tspan x="34" dy="15" font-size="10">study</tspan></text>
    <text x="274" y="282"><tspan font-size="17" font-weight="500" fill="#c0643f">10</tspan><tspan x="274" dy="15" font-size="10">pantry</tspan></text><text x="354" y="282"><tspan font-size="17" font-weight="500" fill="#c0643f">11</tspan><tspan x="354" dy="15" font-size="10">stairs</tspan></text>
    <text x="484" y="62"><tspan font-size="17" font-weight="500" fill="#c0643f">12</tspan><tspan x="484" dy="15" font-size="10">Dot's room</tspan></text><text x="604" y="62"><tspan font-size="17" font-weight="500" fill="#c0643f">13</tspan><tspan x="604" dy="15" font-size="10">dressing</tspan></text><text x="734" y="62"><tspan font-size="17" font-weight="500" fill="#c0643f">14</tspan><tspan x="734" dy="15" font-size="10">bath</tspan></text>
    <text x="484" y="172"><tspan font-size="17" font-weight="500" fill="#c0643f">15</tspan><tspan x="484" dy="15" font-size="10">hallway</tspan></text><text x="574" y="172"><tspan font-size="17" font-weight="500" fill="#c0643f">16</tspan><tspan x="574" dy="15" font-size="10">guest room</tspan></text><text x="674" y="172"><tspan font-size="17" font-weight="500" fill="#c0643f">17</tspan><tspan x="674" dy="15" font-size="10">sewing</tspan></text>
    <text x="574" y="262"><tspan font-size="17" font-weight="500" fill="#c0643f">18</tspan><tspan x="574" dy="15" font-size="10">linen</tspan></text><text x="674" y="262"><tspan font-size="17" font-weight="500" fill="#c0643f">19</tspan><tspan x="674" dy="15" font-size="10">sunroom</tspan></text><text x="774" y="262"><tspan font-size="17" font-weight="500" fill="#c0643f">20</tspan><tspan x="774" dy="15" font-size="10">attic</tspan></text>
    <text x="34" y="428"><tspan font-size="17" font-weight="500" fill="#c0643f">21</tspan><tspan x="34" dy="15" font-size="10">pool house</tspan></text><text x="134" y="428"><tspan font-size="17" font-weight="500" fill="#c0643f">22</tspan><tspan x="134" dy="15" font-size="10">cabana</tspan></text><text x="264" y="428"><tspan font-size="17" font-weight="500" fill="#c0643f">23</tspan><tspan x="264" dy="15" font-size="10">garage</tspan></text><text x="344" y="426" font-size="10.5">foley closet</text>
    <text x="655" y="476" font-size="13" text-anchor="middle" fill="#1f5567">pool · "not a room", says Dot</text>
  </g>
  <g font-size="11" fill="#fff" font-weight="500" text-anchor="middle">
    <circle cx="225" cy="108" r="15" fill="#e2575f"/><text x="225" y="112">A</text>
    <circle cx="390" cy="334" r="15" fill="#e2575f"/><text x="390" y="338">B</text>
    <circle cx="70" cy="510" r="15" fill="#e2575f"/><text x="70" y="514">C</text>
    <circle cx="385" cy="500" r="15" fill="#e2575f"/><text x="385" y="504">D</text>
    
  </g>
</svg>'''

SLIDES_A.append(("house", "The world", "s-house", False, f'''
<div>
  <p class="kick">The world</p>
  <h2 class="h">The house is <em>the third lead.</em></h2>
  <p class="small" style="margin-top:calc(var(--u)*1.6)">A 1928 Spanish Revival in Los Feliz, full of sixty years of other people's movies. About two thirds of the script happens inside it, which keeps the shoot contained and every room a new set piece.</p>
  <div class="legend">
    <div><i>A</i><span><b>The living room auction.</b> Theo sells Dot's sofa while Mara records under it.</span></div>
    <div><i>B</i><span><b>The stairs that creak in F.</b> Every step a note; they play a song getting down.</span></div>
    <div><i>C</i><span><b>The pool house.</b> The first perfect thirty seconds.</span></div>
    <div><i>D</i><span><b>The foley closet.</b> Coconut shells, cellophane, and Dot's last tape.</span></div>
  </div>
</div>
<div class="planwrap" tabindex="0" aria-label="Floor plan">{PLAN_SVG}</div>'''))
