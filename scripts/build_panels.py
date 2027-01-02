#!/usr/bin/env python3
"""ACE README visual system — purpose-built panels.

Design contract (every element has a named job):
- One 1200 grid, 64px margins, content 64..1136 on every panel.
- Circulation rail at y=36 on every panel: inlet port (64), outlet
  port (1136), a full EKG trace (four P-QRS-T complexes: P bump, Q dip,
  tall R spike, S below baseline, T wave) always visible in deep
  crimson, with a bright trace segment and packet travelling the
  waveform inlet->outlet on a shared 6s cycle. The EKG lives inside
  the animated cards only; no standalone EKG rail between sections.
  A fainter echo segment trails the bright trace: pulse
  wave propagation. The travelling packet is a red cell, deforming
  (squashing) as it passes each R spike.
- Droplet appears only where it IS the ACE mark (hero, terminal),
  plus the bleeding system: blood beads at the rail ports, a drip
  forms at the outlet, stretches, detaches, and falls in free fall
  (distance proportional to t squared, stretch growing with velocity;
  no vertical guide line) into a pool with a sheen at the bottom,
  synced to the same 6s heartbeat, with necking before detachment and
  rebound spreading in the pool. No random droplets, particles, halos, or
  ripples. Physics inspired by curated droplet/blood references
  (formation, necking, detachment, rebound spreading, red-cell
  deformation, pulse-wave propagation); original implementation,
  no copied code.
- Packets travel only on real paths: rail, graph edges, comparison
  arrows, roadmap spine, demo timeline.
- Data is visible in the first frame; motion pulses around the true
  value, never grows from zero.
- Palette only: #050505 vantablack, #9b111e matte crimson,
  #7d1220 deep crimson, #c0c0c0 silver.
"""
import math, pathlib

OUT = pathlib.Path.home() / "workspace/ace-repo/assets"
BG="#050505"; CARD="#0a0a0b"; LINE="#2a2a2e"; CRIM="#9b111e"; DEEP="#7d1220"
SILVER="#c0c0c0"; TEXT="#e8e8ea"; MUTED="#9a9a9a"; FAINT="#6f6f72"
SANS="Inter,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
CYCLE="6s"

CSS=f"""
text{{font-family:{SANS}}}
.mono{{font-family:{MONO}}}
.k{{font-size:14px;font-weight:700;letter-spacing:4px;fill:{SILVER}}}
.idx{{font-size:13px;font-weight:700;letter-spacing:3px;fill:{CRIM}}}
.lab{{font-size:12px;font-weight:700;letter-spacing:3px;fill:{MUTED}}}
.rail{{fill:none;stroke:{DEEP};stroke-width:2;stroke-linecap:round;stroke-linejoin:round}}
.port{{fill:{BG};stroke:{CRIM};stroke-width:2}}
.ekg-base{{fill:none;stroke:{DEEP};stroke-width:2;stroke-linecap:round;stroke-linejoin:round;opacity:.6}}
.ekg-trace{{fill:none;stroke:{CRIM};stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:150 850;animation:ekgtravel {CYCLE} linear infinite}}
@keyframes ekgtravel{{from{{stroke-dashoffset:1000}}to{{stroke-dashoffset:0}}}}
.ekg-echo{{fill:none;stroke:{CRIM};stroke-width:2;stroke-linecap:round;stroke-linejoin:round;opacity:.32;stroke-dasharray:110 890;animation:ekgecho {CYCLE} linear infinite}}
@keyframes ekgecho{{from{{stroke-dashoffset:1180}}to{{stroke-dashoffset:180}}}}
.flow{{fill:none;stroke:{DEEP};stroke-width:2;stroke-linecap:round;stroke-dasharray:3 9;animation:dash 1.2s linear infinite}}
@keyframes dash{{to{{stroke-dashoffset:-24}}}}
.blink{{animation:blink 1.2s steps(1) infinite}}
@keyframes blink{{0%,55%{{opacity:1}}56%,100%{{opacity:0}}}}
.pool-sheen{{fill:none;stroke:{CRIM};stroke-width:2;stroke-linecap:round;stroke-dasharray:90 910;animation:poolsheen {CYCLE} linear infinite}}
@keyframes poolsheen{{0%,86%{{stroke-dashoffset:1000;opacity:0}}92%{{opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}
@media(prefers-reduced-motion:reduce){{.ekg-trace,.ekg-echo,.flow,.blink,.pool-sheen{{animation:none}}.ekg-trace{{stroke-dasharray:none}}.ekg-echo{{display:none}}.pool-sheen{{stroke-dasharray:none;opacity:.5}}}}
"""

def ekg_path(y=36):
    """Full EKG trace, inlet (64) to outlet (1136): four P-QRS-T complexes.

    Each 268px complex: flat baseline, P bump, flat, Q dip, tall R spike,
    S below baseline, flat, T wave, flat. R apex y-28, S trough y+18.
    """
    d = f"M64 {y}"
    for i in range(4):
        s = 64 + i * 268
        d += (f" H{s+64} Q{s+76} {y-11} {s+88} {y}"          # P wave
              f" H{s+112} L{s+120} {y+6}"                      # Q dip
              f" L{s+132} {y-28}"                              # R spike
              f" L{s+144} {y+18}"                              # S below baseline
              f" L{s+154} {y} H{s+178}"                        # back to baseline
              f" Q{s+194} {y-15} {s+210} {y}"                  # T wave
              f" H{s+268}")                                    # flat to next complex
    return d

def rail(y=36):
    """Circulation rail: EKG trace always visible, bright segment + packet travel it."""
    d = ekg_path(y)
    return f"""<path class="ekg-base" d="{d}"/>
<path class="ekg-echo" pathLength="1000" d="{d}"/>
<path class="ekg-trace" pathLength="1000" d="{d}"/>
<circle class="port" cx="64" cy="{y}" r="5"/><circle class="port" cx="1136" cy="{y}" r="5"/>
<circle cx="64" cy="{y}" r="3" fill="{CRIM}"><animate attributeName="r" values="5;2.5;5" keyTimes="0;.5;1" dur="{CYCLE}" repeatCount="indefinite"/></circle>
<ellipse rx="7" ry="4.5" fill="{CRIM}"><animateMotion dur="{CYCLE}" repeatCount="indefinite" rotate="auto" path="{d}"/><animate attributeName="rx" values="7;9.5;7;9.5;7;9.5;7;9.5;7" keyTimes="0;.12;.25;.37;.5;.62;.75;.87;1" dur="{CYCLE}" repeatCount="indefinite"/><animate attributeName="ry" values="4.5;3;4.5;3;4.5;3;4.5;3;4.5" keyTimes="0;.12;.25;.37;.5;.62;.75;.87;1" dur="{CYCLE}" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.04;.96;1" dur="{CYCLE}" repeatCount="indefinite"/></ellipse>"""

def bleed(h, compact=False):
    """Purposeful bleeding, synced to the 6s heartbeat cycle.

    Blood runs from the outlet port (1136,36) to the drop junction at
    x=1168, forms and stretches there, detaches at 68% of the cycle,
    and falls in free fall into the pool: no vertical guide line, the
    fall segment uses a spline whose distance is proportional to t
    squared, and the drop stretches as its velocity grows. Every panel
    uses a small organic puddle: irregular
    asymmetric lobes, natural edge, bounding box 1142-1194 so its
    center and the impact point sit exactly on the x=1168 drop axis.
    One drip per heartbeat, always the same path.
    """
    pool_y = h - 12
    ripple_rx = "4;4;15;20"
    sheen = f"M1150 {pool_y-2} C1160 {pool_y-4} 1178 {pool_y-3} 1188 {pool_y-1}"
    puddle = (f"M1142 {pool_y+1} C1144 {pool_y-4} 1152 {pool_y-5} 1157 {pool_y-2} "
              f"C1161 {pool_y-6} 1167 {pool_y-4} 1172 {pool_y-3} "
              f"C1178 {pool_y-7} 1187 {pool_y-5} 1190 {pool_y-1} "
              f"C1196 {pool_y+1} 1194 {pool_y+5} 1187 {pool_y+5} "
              f"C1182 {pool_y+8} 1175 {pool_y+5} 1169 {pool_y+6} "
              f"C1162 {pool_y+9} 1155 {pool_y+6} 1150 {pool_y+6} "
              f"C1144 {pool_y+6} 1140 {pool_y+4} 1142 {pool_y+1} Z")
    # Free fall, detach (68%) to impact (92%): spline control points
    # (1/3,0)(2/3,1/3) make distance exactly proportional to t squared.
    # Scale samples at fall fractions 0/.25/.5/.75/.875/1: recoil after
    # detachment, then stretch growing with velocity (proportional to t).
    return f"""<path class="rail" d="M1136 36 H1168"/>
<path d="{puddle}" fill="{DEEP}" opacity=".55"/>
<ellipse cx="1168" cy="{pool_y}" rx="6" ry="2" fill="none" stroke="{CRIM}" stroke-width="1.5" opacity="0"><animate attributeName="rx" values="{ripple_rx}" keyTimes="0;.92;.97;1" dur="{CYCLE}" repeatCount="indefinite"/><animate attributeName="ry" values="2;2;6;7" keyTimes="0;.92;.97;1" dur="{CYCLE}" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0;.85;0" keyTimes="0;.92;.95;1" dur="{CYCLE}" repeatCount="indefinite"/></ellipse>
<path class="pool-sheen" pathLength="1000" d="{sheen}"/>
<circle cx="1168" cy="36" r="3" fill="{CRIM}"><animate attributeName="r" values="3;6.5;3" keyTimes="0;.55;1" dur="{CYCLE}" repeatCount="indefinite"/></circle>
<g opacity="0"><animate attributeName="opacity" values="0;1;1;1;0" keyTimes="0;.12;.68;.92;1" dur="{CYCLE}" repeatCount="indefinite"/>
<animateTransform attributeName="transform" type="translate" values="1168 44;1168 48;1168 60;1168 {pool_y-6};1168 {pool_y-2}" keyTimes="0;.55;.68;.92;1" calcMode="spline" keySplines=".42 0 .58 1;.42 0 .58 1;.333 0 .667 .333;.42 0 .58 1" dur="{CYCLE}" repeatCount="indefinite"/>
<g><animateTransform attributeName="transform" type="scale" values=".25 .25;1 1;.78 1.5;.9 1.1;.86 1.18;.8 1.3;.76 1.4;.72 1.48;1.5 .3" keyTimes="0;.55;.68;.74;.8;.86;.89;.92;1" dur="{CYCLE}" repeatCount="indefinite"/>
<path d="M0 -11 C4 -3 8 3 8 8 a8 8 0 1 1 -16 0 C-8 3 -4 -3 0 -11 Z" fill="url(#drop)" stroke="{CRIM}" stroke-width="1"/></g></g>"""

def header(title, idx):
    return f"""{rail()}
<text x="64" y="86" class="k">{title}</text>
<text x="1136" y="86" text-anchor="end" class="idx">{idx}</text>
<line x1="64" y1="106" x2="1136" y2="106" stroke="{LINE}"/>"""

def panel(h, label, body, title=None, idx=None):
    head = header(title, idx) if title else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-label="{label}">
<defs><style>{CSS}</style>
<linearGradient id="drop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7d1220"/><stop offset=".55" stop-color="#4d0810"/><stop offset="1" stop-color="#1c0307"/></linearGradient>
</defs>
<rect width="1200" height="{h}" rx="20" fill="{BG}"/>
<rect x="1" y="1" width="1198" height="{h-2}" rx="19" fill="none" stroke="{LINE}"/>
{head}
{body}
{bleed(h)}
</svg>
"""

def mark(cx, cy, s):
    """Approved droplet mark, A centered on droplet axis (215 in mark coords)."""
    return f"""<g transform="translate({cx-215*s:.1f} {cy-205*s:.1f}) scale({s})">
<path d="M215 58 C232 112 302 190 302 262 a87 88 0 0 1 -174 0 C128 190 198 112 215 58 Z" fill="url(#drop)"/>
<path d="M215 157 L270 260 H185 L160 295 Z" fill="#050505" stroke="#7d1220" stroke-width="3" stroke-linejoin="round"/>
<path d="M215 170 L255 250 H192 L178 278 Z" fill="#101012"/></g>"""

def packet(path, begin=0, dur=6, r=4, color=CRIM):
    return (f'<circle r="{r}" fill="{color}"><animateMotion dur="{dur}s" begin="{begin}s" '
            f'repeatCount="indefinite" path="{path}"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.9;1" '
            f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></circle>')

def card(x,y,w,h,fill=CARD,stroke=LINE,rx=16):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'

# ---------------------------------------------------------------- hero
def hero():
    nums=[("60,400 B","Blood kernel"),("0.313×","vs seL4 size"),("6.4 MB","candidate disk"),
          ("2.072×","IPC cycles"),("20/20","certified suite"),("90 / 88","OS / kernel %")]
    cells=""
    cw=1072/6
    for i,(v,l) in enumerate(nums):
        x=64+i*cw
        if i: cells+=f'<line x1="{x:.0f}" y1="452" x2="{x:.0f}" y2="512" stroke="{LINE}"/>'
        cells+=(f'<text x="{x+cw/2:.0f}" y="486" text-anchor="middle" class="mono" font-size="29" font-weight="800" fill="{TEXT}">{v}</text>'
                f'<text x="{x+cw/2:.0f}" y="512" text-anchor="middle" font-size="13" letter-spacing="1" fill="{SILVER}">{l}</text>')
    # cardinal ports on the mark frame: the four ASI services, orthogonal circuit
    ports=[("registry",232,64,232,92,"middle"),("modules",400,232,384,222,"end"),
           ("resources",232,400,232,384,"middle"),("decision",64,232,80,222,"start")]
    plines=""; plabels=""
    for name,x,y,lx,ly,anchor in ports:
        plines+=f'<path class="flow" d="M{x} {y} L232 232"/>'
        plabels+=(f'<circle class="port" cx="{x}" cy="{y}" r="4"/>'
                  f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" class="mono" font-size="13" fill="{MUTED}">{name}</text>')
    body=f"""{rail()}
{card(64,64,336,336)}
{plines}
{mark(232,232,0.92)}
{plabels}
<text x="448" y="168" font-size="96" font-weight="800" letter-spacing="12" fill="{TEXT}">ACE</text>
<text x="452" y="212" font-size="25" letter-spacing="2" fill="{SILVER}">ADAPTIVE COMPUTATIONAL ENVIRONMENT</text>
<text x="452" y="256" font-size="20" fill="{SILVER}">An AI-native adaptive operating system.</text>
<text x="452" y="292" font-size="20" fill="{TEXT}">Capability graph. Declarative recipes. No fixed apps.</text>
<text x="452" y="348" font-size="30" font-weight="700" fill="{CRIM}">No bleed, Only BLOOD.</text>
<text x="452" y="384" font-size="16" fill="{MUTED}">All ACE logic is Blood · Apache 2.0 · aceblood.app · It’s coming.</text>
<line x1="64" y1="428" x2="1136" y2="428" stroke="{LINE}"/>
{cells}"""
    return panel(560,"ACE — Adaptive Computational Environment. No bleed, Only BLOOD. 60,400 byte kernel, 0.313 times seL4, 6.4 MB disk, 2.072 times IPC, 20 of 20 suite, 90 and 88 percent.",body)

# ---------------------------------------------------------------- activity
def activity(stars=0,forks=0,issues=0,last="2027-01-02",updated="2027-01-02 01:15 UTC"):
    cards=[("STARS",stars),("FORKS",forks),("OPEN ISSUES",issues),("CERTIFIED SUITE","20/20")]
    cells=""
    for i,(l,v) in enumerate(cards):
        x=64+i*(256+16)
        cells+=(card(x,128,256,88)
          +f'<text x="{x+128}" y="172" text-anchor="middle" class="mono" font-size="36" font-weight="800" fill="{TEXT}">{v}</text>'
          +f'<text x="{x+128}" y="198" text-anchor="middle" font-size="12" letter-spacing="3" fill="{SILVER}">{l}</text>')
    body=f"""{rail()}
<text x="64" y="86" class="k">ACE IS ALIVE</text>
<text x="1136" y="86" text-anchor="end" class="mono" font-size="14" fill="{MUTED}">last push {last} · updated {updated}</text>
<line x1="64" y1="106" x2="1136" y2="106" stroke="{LINE}"/>
{cells}"""
    return panel(248,"ACE repository activity — stars, forks, open issues, certified suite",body)

# ---------------------------------------------------------------- vision
def vision():
    layers=[("APPLICATIONS","capability domains · recipes"),("OPERATING SYSTEM","capability graph · consent"),("KERNEL","Blood · measured gates")]
    stack=""
    for i,(t,s) in enumerate(layers):
        y=196+i*104
        stack+=(card(792,y,312,88,fill="#0a0506" if i==2 else CARD,stroke=DEEP if i==2 else LINE)
          +f'<text x="824" y="{y+38}" font-size="17" font-weight="700" letter-spacing="2" fill="{TEXT}">{t}</text>'
          +f'<text x="824" y="{y+64}" font-size="14" fill="{MUTED}">{s}</text>')
    body=f"""{header("VISION · NATIVE BLOOD FIRST","01 · OVERVIEW")}
{card(64,130,1072,456)}
<text x="104" y="178" class="idx">01 · MAIN GOAL</text>
<text x="104" y="230" font-size="33" font-weight="700" fill="{TEXT}">The main goal of ACE is a completely</text>
<text x="104" y="276" font-size="33" font-weight="700" fill="{TEXT}">native Blood kernel and a completely</text>
<text x="104" y="322" font-size="33" font-weight="700" fill="{TEXT}">native Blood operating system.</text>
<text x="104" y="376" font-size="21" fill="{SILVER}">Blood is not only the language the OS is written in;</text>
<text x="104" y="410" font-size="21" fill="{SILVER}">it is the native application model itself.</text>
<text x="104" y="456" font-size="21" fill="{SILVER}">A native ACE application is a Blood capability domain</text>
<text x="104" y="490" font-size="21" fill="{SILVER}">that declares its authority in a manifest, is composed</text>
<text x="104" y="524" font-size="21" fill="{SILVER}">through recipes and the capability graph, and receives</text>
<text x="104" y="558" font-size="21" fill="{SILVER}">only the badged sessions it is granted.</text>
<line x1="760" y1="170" x2="760" y2="498" stroke="{LINE}"/>
<text x="792" y="178" class="lab">THE STACK, ALL BLOOD</text>
{stack}
<path class="flow" d="M776 240 V452"/>
{packet("M776 452 V240",0,6,3.5)}
{card(64,610,520,232)}
<text x="96" y="654" class="idx">02 · THE BLOODLINE</text>
<text x="96" y="698" font-size="20" fill="{SILVER}">ACE is a living environment where</text>
<text x="96" y="730" font-size="20" fill="{SILVER}">community Blood projects are listed</text>
<text x="96" y="762" font-size="20" fill="{SILVER}">in the registry, in their own repos,</text>
<text x="96" y="794" font-size="20" fill="{SILVER}">becoming native capabilities and</text>
<text x="96" y="826" font-size="20" fill="{SILVER}">recipes that other projects compose.</text>
{card(616,610,520,232)}
<text x="648" y="654" class="idx">03 · LIMITS, PLAINLY</text>
<text x="648" y="698" font-size="20" fill="{SILVER}">Bloodline catalog live: 549 Listed.</text>
<text x="648" y="730" font-size="20" fill="{SILVER}">Pull tiers, SDK, publisher trust,</text>
<text x="648" y="762" font-size="20" fill="{SILVER}">and production signing custody</text>
<text x="648" y="794" font-size="20" fill="{SILVER}">still being built.</text>
<text x="648" y="826" font-size="20" fill="{SILVER}">ACE is not production ready.</text>
{card(64,866,1072,96,fill="#0a0506",stroke=DEEP)}
<text x="104" y="908" font-size="19" font-weight="650" fill="{TEXT}">ACE proves the model in its shipped Blood domains and in a native sample app</text>
<text x="104" y="938" font-size="19" font-weight="650" fill="{TEXT}">in its own protection domain. seL4 remains the shipped kernel for now.</text>"""
    return panel(994,"ACE vision — native Blood kernel and operating system first, Bloodline catalog live with 549 Listed projects, not production ready, seL4 remains the shipped kernel",body)

# ---------------------------------------------------------------- comparison
def comparison():
    rows=[("Fixed apps","Capability + recipe"),("Tokens / ambient","Session capability"),
          ("Consent dialogs","Consent capability"),("Install + hope","Soak + promotion"),
          ("Logs if kept","Hash-chained lineage"),("Many languages","Blood logic"),
          ("Inherited kernel","Measured gates")]
    body=header("CONVENTIONAL OS / ACE","02 · OVERVIEW")
    body+=f'<text x="64" y="140" class="lab">CONVENTIONAL</text><text x="704" y="140" class="lab">ACE</text>'
    for i,(a,b) in enumerate(rows):
        y=156+i*64; cy=y+24
        body+=(card(64,y,432,48)+card(704,y,432,48,fill="#0a0506",stroke=DEEP)
          +f'<rect x="704" y="{y}" width="4" height="48" fill="{CRIM}"/>'
          +f'<text x="92" y="{cy+6}" font-size="18" fill="{MUTED}">{a}</text>'
          +f'<text x="732" y="{cy+6}" font-size="18" font-weight="650" fill="{TEXT}">{b}</text>'
          +f'<path class="flow" d="M512 {cy} H688"/>'
          +f'<path d="M688 {cy} l-10 -5 v10 Z" fill="{CRIM}"/>'
          +packet(f"M512 {cy} H688",i*0.85,6,3.5))
    return panel(156+7*64+24,"Conventional OS versus ACE — fixed apps to capability and recipe, tokens to session capability, consent dialogs to consent capability",body)

# ---------------------------------------------------------------- status gauges
def gauge(cx,cy,r,frac):
    # 240-degree arc, gap at bottom; visible in first frame, pulse via opacity of value arc
    start=150; sweep=240*frac
    def pt(deg):
        a=math.radians(deg); return cx+r*math.cos(a), cy+r*math.sin(a)
    x0,y0=pt(start); x1,y1=pt(start+240); x2,y2=pt(start+sweep)
    large=1 if sweep>180 else 0
    ticks=""
    for d in range(0,241,30):
        a=math.radians(start+d)
        ticks+=(f'<line x1="{cx+(r+14)*math.cos(a):.0f}" y1="{cy+(r+14)*math.sin(a):.0f}" '
                f'x2="{cx+(r+22)*math.cos(a):.0f}" y2="{cy+(r+22)*math.sin(a):.0f}" stroke="{FAINT}" stroke-width="2"/>')
    return (ticks
      +f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 1 1 {x1:.0f} {y1:.0f}" fill="none" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
      +f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 {large} 1 {x2:.0f} {y2:.0f}" fill="none" stroke="{CRIM}" stroke-width="10" stroke-linecap="round">'
      +f'<animate attributeName="stroke-opacity" values="1;.72;1" dur="{CYCLE}" repeatCount="indefinite"/></path>')

def status():
    items=[("90%","OS","honest estimate",0.90),("88%","KERNEL","toward replacement",0.88),("20/20","SUITE","certified",1.0)]
    body=header("STATUS","03 · STATUS")
    for i,(v,l,s,f) in enumerate(items):
        x=64+i*(341+24); cx=x+170
        body+=(card(x,130,341,288)+gauge(cx,262,96,f)
          +f'<text x="{cx}" y="272" text-anchor="middle" class="mono" font-size="40" font-weight="800" fill="{TEXT}">{v}</text>'
          +f'<text x="{cx}" y="302" text-anchor="middle" font-size="13" letter-spacing="4" fill="{SILVER}">{l}</text>'
          +f'<text x="{cx}" y="392" text-anchor="middle" font-size="15" fill="{MUTED}">{s}</text>')
    return panel(450,"ACE status gauges — 90 percent OS, 88 percent kernel, 20 of 20 suite certified",body)

# ---------------------------------------------------------------- performance
def performance():
    rows=[("Spawn",1.1),("Grant",1.4),("Audio / sample",3.4),("Decision",7.3),("Mint grant",113),("Endpoint reply",449)]
    x0,x1=360,976
    def bx(v): return x0+ (math.log10(v)/3)*(x1-x0)  # log scale to 1000us budget
    body=header("MEASURED PERFORMANCE · VIRTUALBOX","04 · STATUS")
    body+=(f'<text x="64" y="140" class="lab">OPERATION</text>'
           f'<text x="1136" y="140" text-anchor="end" class="lab">MEASURED</text>'
           f'<line x1="{x1}" y1="156" x2="{x1}" y2="492" stroke="{DEEP}" stroke-dasharray="4 6"/>'
           f'<text x="{x1}" y="516" text-anchor="middle" font-size="13" fill="{MUTED}">budget 1,000 µs</text>')
    for i,(name,v) in enumerate(rows):
        y=172+i*54; w=bx(v)-x0
        body+=(f'<text x="64" y="{y+6}" font-size="18" fill="{SILVER}">{name}</text>'
          +f'<rect x="{x0}" y="{y-8}" width="{x1-x0}" height="16" rx="8" fill="{CARD}" stroke="{LINE}"/>'
          +f'<rect x="{x0}" y="{y-8}" width="{max(w,14):.0f}" height="16" rx="8" fill="{CRIM}">'
          +f'<animate attributeName="fill-opacity" values="1;.78;1" dur="{CYCLE}" begin="{i*0.5}s" repeatCount="indefinite"/></rect>'
          +f'<text x="1136" y="{y+6}" text-anchor="end" class="mono" font-size="18" fill="{TEXT}">~{v:g} µs</text>')
    body+=(f'<text x="64" y="516" font-size="14" fill="{MUTED}">Log scale · equal-work IPC emulation 56,951 vs 117,992 cycles · 2.072× · direction only</text>')
    return panel(548,"Measured performance bars — spawn 1.1 microseconds to endpoint reply 449 microseconds, sub-millisecond",body)

# ---------------------------------------------------------------- metrics
def metrics():
    body=header("MEASURED FOOTPRINT · CURRENT BUILD","05 · STATUS")
    # kernel bars proportional
    body+=f'<text x="64" y="146" class="lab">KERNEL BINARY</text>'
    for i,(name,v) in enumerate([("Blood kernel",60400),("seL4",193034)]):
        y=176+i*64; w=520*v/193034
        body+=(f'<text x="64" y="{y}" font-size="18" fill="{SILVER}">{name}</text>'
          +f'<text x="584" y="{y}" text-anchor="end" class="mono" font-size="18" fill="{TEXT}">{v:,} B</text>'
          +f'<rect x="64" y="{y+14}" width="520" height="14" rx="7" fill="{CARD}" stroke="{LINE}"/>'
          +f'<rect x="64" y="{y+14}" width="{w:.0f}" height="14" rx="7" fill="{CRIM if i==0 else FAINT}"/>')
    body+=f'<text x="64" y="330" font-size="15" fill="{MUTED}">Ratio 0.313× · not equal function yet</text>'
    # counts
    body+=f'<text x="648" y="146" class="lab">BUILD COUNTS</text>'
    tiles=[("6.4 MB","CANDIDATE DISK"),("809,184","APP PACK · BYTES"),("34","RING-3"),("10","DOMAINS"),("31","LEMMAS")]
    pos=[(648,162,232),(896,162,240),(648,262,144),(808,262,144),(968,262,168)]
    for (v,l),(x,y,w) in zip(tiles,pos):
        body+=(card(x,y,w,84)
          +f'<text x="{x+20}" y="{y+42}" class="mono" font-size="28" font-weight="800" fill="{TEXT}">{v}</text>'
          +f'<text x="{x+20}" y="{y+66}" font-size="11" letter-spacing="2" fill="{MUTED}">{l}</text>')
    # IPC bars
    body+=(f'<line x1="64" y1="378" x2="1136" y2="378" stroke="{LINE}"/>'
           f'<text x="64" y="414" class="lab">EQUAL-WORK IPC · EMULATION CYCLES</text>'
           f'<text x="1136" y="414" text-anchor="end" font-size="15" fill="{SILVER}">2.072× fewer cycles</text>')
    for i,(name,v) in enumerate([("Blood",56951),("seL4",117992)]):
        y=448+i*56; w=760*v/117992
        body+=(f'<text x="64" y="{y}" font-size="18" fill="{SILVER}">{name}</text>'
          +f'<rect x="176" y="{y-14}" width="760" height="16" rx="8" fill="{CARD}" stroke="{LINE}"/>'
          +f'<rect x="176" y="{y-14}" width="{w:.0f}" height="16" rx="8" fill="{CRIM if i==0 else FAINT}"/>'
          +f'<text x="1136" y="{y}" text-anchor="end" class="mono" font-size="18" fill="{TEXT}">{v:,}</text>')
    body+=(f'<circle cx="70" cy="578" r="5" fill="{CRIM}"/>'
           f'<text x="88" y="584" font-size="16" fill="{SILVER}">20/20 certified suite · fresh functional boot included</text>'
           f'<text x="64" y="618" font-size="14" fill="{MUTED}">Direction only in emulation. Bare-metal equal-work measurement is still owed and not claimed.</text>')
    return panel(650,"Measured footprint — Blood kernel 60,400 bytes versus seL4 193,034 bytes, candidate disk 6.4 megabytes, app pack 809,184 bytes, 34 ring-3 components, 10 domains, 31 lemmas, IPC 56,951 versus 117,992 cycles",body)

# ---------------------------------------------------------------- graph
def graph():
    nodes={"Human":(160,300),"Recipe":(360,190),"Resolver":(560,300),
           "Registry":(800,170),"Modules":(980,190),"Resources":(800,420),
           "Decision":(980,420),"Domains":(1050,300)}
    edges=[("Human","Recipe"),("Recipe","Resolver"),("Human","Resolver"),
           ("Resolver","Registry"),("Resolver","Modules"),("Resolver","Resources"),
           ("Resolver","Decision"),("Registry","Domains"),("Modules","Domains"),
           ("Resources","Decision"),("Decision","Domains")]
    body=header("CAPABILITY GRAPH · LIVE","06 · ARCHITECTURE")
    for i,(a,b) in enumerate(edges):
        (x1,y1),(x2,y2)=nodes[a],nodes[b]
        body+=f'<path class="flow" d="M{x1} {y1} L{x2} {y2}"/>'+packet(f"M{x1} {y1} L{x2} {y2}",i*0.55,6,3.5)
    for name,(x,y) in nodes.items():
        w=150 if name!="Resolver" else 170
        hot = name=="Resolver"
        body+=(card(x-w//2,y-28,w,56,fill="#0a0506" if hot else CARD,stroke=CRIM if hot else LINE,rx=28)
          +f'<text x="{x}" y="{y+6}" text-anchor="middle" font-size="18" font-weight="{"700" if hot else "600"}" fill="{TEXT}">{name}</text>')
    body+=(f'<text x="600" y="524" text-anchor="middle" font-size="15" fill="{MUTED}">authority = holding a session capability · consent gates promotion</text>')
    return panel(556,"ACE capability graph — human, recipe, resolver, registry, modules, resources, decision, protection domains",body)

# ---------------------------------------------------------------- components
def components():
    cols=[("CORE",["registry","decision","modules","resources","human"]),
          ("SERVICES",["net","fs","gui","audio","web"]),
          ("USERLAND",["console","apps","editor","packages","devkit"]),
          ("BOOT + DRIVERS",["UEFI","AHCI/ATA","e1000","USB","virtio"])]
    body=header("COMPONENTS","07 · ARCHITECTURE")
    for i,(title,items) in enumerate(cols):
        x=64+i*(256+16)
        body+=f'<text x="{x}" y="146" class="lab">{title}</text>'
        body+=f'<line x1="{x}" y1="160" x2="{x+256}" y2="160" stroke="{DEEP}"/>'
        for j,it in enumerate(items):
            y=176+j*64
            body+=(card(x,y,256,52)
              +f'<circle cx="{x+24}" cy="{y+26}" r="4" fill="{CRIM}"/>'
              +f'<text x="{x+44}" y="{y+32}" class="mono" font-size="17" fill="{SILVER}">{it}</text>')
    return panel(176+5*64+8,"ACE components grid — core, services, userland, boot and drivers",body)

# ---------------------------------------------------------------- principles
def principles():
    items=[("01","No bleed","authority stays"),("02","Consent","human gate"),
           ("03","Measured","or not claimed"),("04","Rollback","way back kept"),
           ("05","Unearned","nothing inherited"),("06","Fail closed","stop, not degrade"),
           ("07","Small","on purpose")]
    body=header("PRINCIPLES","10 · PRINCIPLES")
    for i,(n,t,s) in enumerate(items):
        if i<4: x=64+i*(256+16); y=130; w=256
        else: x=64+(i-4)*(341+24); y=286; w=341
        body+=(card(x,y,w,132)
          +f'<rect x="{x}" y="{y}" width="{w}" height="4" fill="{LINE}"/>'
          +f'<rect x="{x}" y="{y}" width="56" height="4" fill="{CRIM}">'
          +f'<animate attributeName="width" values="56;{w};56" keyTimes="0;.5;1" dur="{CYCLE}" begin="{i*0.85}s" repeatCount="indefinite"/></rect>'
          +f'<text x="{x+24}" y="{y+44}" class="mono" font-size="14" fill="{CRIM}">{n}</text>'
          +f'<text x="{x+24}" y="{y+82}" font-size="23" font-weight="700" fill="{TEXT}">{t}</text>'
          +f'<text x="{x+24}" y="{y+110}" font-size="15" fill="{MUTED}">{s}</text>')
    return panel(450,"ACE principles — no bleed, consent, measured, rollback, unearned, fail closed, small",body)

# ---------------------------------------------------------------- demo
def demo():
    body=header("DEMO PREVIEW","11 · DEMO")
    body+=(card(64,130,1072,248)
      +f'<circle cx="600" cy="240" r="52" fill="none" stroke="{CRIM}" stroke-width="3"/>'
      +f'<path d="M582 212 L630 240 L582 268 Z" fill="{CRIM}"/>'
      +f'<text x="600" y="338" text-anchor="middle" font-size="19" fill="{SILVER}">60fps capture coming — boot to GUI, no cuts</text>'
      # timeline: boot -> GUI, packet is the playhead
      +f'<line x1="160" y1="426" x2="1040" y2="426" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/>'
      +f'<line x1="160" y1="426" x2="1040" y2="426" stroke="{DEEP}" stroke-width="4" stroke-linecap="round" stroke-dasharray="880" stroke-dashoffset="880">'
      +f'<animate attributeName="stroke-dashoffset" values="880;0" dur="{CYCLE}" repeatCount="indefinite"/></line>'
      +packet("M160 426 H1040",0,6,6)
      +f'<text x="160" y="462" class="mono" font-size="14" fill="{MUTED}">BOOT</text>'
      +f'<text x="1040" y="462" text-anchor="end" class="mono" font-size="14" fill="{MUTED}">GUI</text>')
    return panel(494,"ACE demo preview coming soon — boot to GUI capture",body)

# ---------------------------------------------------------------- roadmap
def roadmap():
    rows=[("External hosted images","LANDED"),("UEFI app pack loading","LANDED"),
          ("Blood 0.0.30 clean pass","LANDED"),("Signed pack custody enforcement","LANDED"),
          ("Signing domain separation","LANDED"),
          ("VEIN serialization · schemas 1–11","LANDED · SCHEMA 4 REJECTED"),
          ("PIC shared runtime","PROVEN · FOLD OWED"),
          ("Literal bodies, phase 11","PROVEN · FOLD OWED"),
          ("Refinement gaps L32–L36","FOLDED · RERUNS OWED"),
          ("Swarm19 integrator fold","DONE · NOT CERTIFIED"),
          ("TLS chain trust","MERGED · TLS-CHECK FAIL"),
          ("Bloodline catalog · 549 Listed","LIVE"),
          ("Bare-metal equal-work IPC","PLANNED"),
          ("Production signing keys","PLANNED")]
    body=header("ROADMAP","12 · ROADMAP")
    top=150; step=44; bottom=top+(len(rows)-1)*step
    body+=(f'<line x1="96" y1="{top}" x2="96" y2="{bottom}" stroke="{LINE}" stroke-width="3"/>'
           f'<line x1="96" y1="{top}" x2="96" y2="{bottom}" stroke="{CRIM}" stroke-width="3" stroke-dasharray="{bottom-top}" stroke-dashoffset="{bottom-top}">'
           f'<animate attributeName="stroke-dashoffset" values="{bottom-top};0" dur="{CYCLE}" repeatCount="indefinite"/></line>')
    for i,(name,state) in enumerate(rows):
        y=top+i*step
        done = state.startswith("LANDED"); fail = "FAIL" in state
        fill = CRIM if done else BG
        body+=(f'<circle cx="96" cy="{y}" r="7" fill="{fill}" stroke="{CRIM}" stroke-width="2"/>'
          +f'<text x="136" y="{y+6}" font-size="18" fill="{TEXT if done else SILVER}">{name}</text>'
          +f'<text x="1136" y="{y+6}" text-anchor="end" class="mono" font-size="13" letter-spacing="2" fill="{CRIM if fail else SILVER if done else MUTED}">{state}</text>'
          +(f'<line x1="136" y1="{y+22}" x2="1136" y2="{y+22}" stroke="{LINE}"/>' if i<len(rows)-1 else ""))
    body+=packet(f"M96 {top} V{bottom}",0,6,5)
    return panel(bottom+56,"ACE roadmap — landed including VEIN schemas 1 to 11 with schema 4 rejected, proven in isolation, Swarm19 integrator fold done not certified, TLS chain trust merged with tls-check fail, Bloodline catalog live with 549 Listed projects, and planned items",body)


# ---------------------------------------------------------------- vein
def vein():
    body=header("VEIN · VITAL ENVELOPE INTERCHANGE NOTATION","08 · VEIN")
    body+=f'<text x="64" y="140" font-size="21" fill="{SILVER}">Blood’s data serialization format. Canonical binary envelope, deterministic bytes,</text>'
    body+=f'<text x="64" y="172" font-size="21" fill="{SILVER}">bounded fail-closed parsing, zero-copy decode. Data only, never code.</text>'
    # envelope anatomy, packet travels the fields in order
    fields=[("MAGIC","VEIN",112),("VER","1 · 2",72),("SCHEMA","1–11",112),("COUNT","varint",112),("DICTIONARY","owners",168),("RECORDS","schema-shaped",278),("CRC-32","integrity",140)]
    x=64
    for name,val,w in fields:
        hot=name in ("MAGIC","CRC-32")
        body+=(card(x,196,w,92,fill="#0a0506" if hot else CARD,stroke=DEEP if hot else LINE)
          +f'<text x="{x+w/2:.0f}" y="232" text-anchor="middle" class="lab">{name}</text>'
          +f'<text x="{x+w/2:.0f}" y="264" text-anchor="middle" class="mono" font-size="17" font-weight="700" fill="{TEXT}">{val}</text>')
        x+=w+13
    body+=f'<path class="flow" d="M64 312 H1136"/>'+packet("M64 312 H1136",0,6,4)
    # measured size bars, proportional, true value visible first frame
    body+=f'<text x="64" y="356" class="lab">514-RECORD CATALOG · MEASURED SIZE</text>'
    rows=[("VEIN schema 11 compressed",9556,"9,556 B",True),("gzip -9 of schema 1",11483,"11,483 B",False),("VEIN schema 1 envelope",22581,"22,581 B",False),("stdlib JSON",72379,"72,379 B",False)]
    for i,(lab,v,txt,hot) in enumerate(rows):
        y=368+i*44; w=760*v/72379
        body+=(f'<text x="64" y="{y+22}" font-size="17" fill="{TEXT if hot else MUTED}">{lab}</text>'
          +f'<rect x="300" y="{y}" width="760" height="26" rx="6" fill="{CARD}" stroke="{LINE}"/>'
          +f'<rect x="300" y="{y}" width="{w:.0f}" height="26" rx="6" fill="{CRIM if hot else FAINT}"><animate attributeName="opacity" values="1;.72;1" dur="{CYCLE}" begin="{i*0.7}s" repeatCount="indefinite"/></rect>'
          +f'<text x="1136" y="{y+22}" text-anchor="end" class="mono" font-size="16" font-weight="700" fill="{TEXT}">{txt}</text>')
    cards=[("VALIDATED LOAD","26.7–27.6 ms","parallel CRC + UTF-8 · 1M"),
           # Split across lines: the combined value overflows the 256px card.
           ("ED25519 V2","+111 B\nsign 166–214 µs","verify 113–191 µs · tamper fails"),
           ("BLOOM ABSENT","238–257 µs","vs 28–47 ms shard decode · 1M"),
           ("HARDENING","42/42","32,000 mutations rejected")]
    for i,(t,v,sub) in enumerate(cards):
        x=64+i*(256+16)
        body+=card(x,548,256,104,fill="#0a0506" if i<2 else CARD,stroke=DEEP if i<2 else LINE)
        if "\n" in v:
            first,second=v.split("\n",1)
            body+=(f'<text x="{x+24}" y="582" class="lab">{t}</text>'
              +f'<text x="{x+24}" y="602" class="mono" font-size="24" font-weight="800" fill="{TEXT}">{first}</text>'
              +f'<text x="{x+24}" y="624" class="mono" font-size="16" font-weight="700" fill="{TEXT}">{second}</text>'
              +f'<text x="{x+24}" y="644" font-size="13" fill="{MUTED}">{sub}</text>')
        else:
            body+=(f'<text x="{x+24}" y="574" class="lab">{t}</text>'
              +f'<text x="{x+24}" y="616" class="mono" font-size="24" font-weight="800" fill="{TEXT}">{v}</text>'
              +f'<text x="{x+24}" y="640" font-size="13" fill="{MUTED}">{sub}</text>')
    # schema registry chips, schema 4 rejected under the measured-improvement criterion
    body+=f'<text x="64" y="690" class="lab">SCHEMAS SHIPPED OPT-IN · MEASURED IMPROVEMENT OR REJECTED</text>'
    chips=[("1","catalog"),("2","registry"),("3","shard"),("4","REJECTED"),("5","license"),("6","bloom v2"),("7","shared dict"),("8","delta"),("9","indexed"),("10","columnar"),("11","compressed")]
    for i,(n,lab) in enumerate(chips):
        x=64+i*(92+5); rej=(n=="4")
        body+=(card(x,704,92,64,fill="#0a0506" if rej else CARD,stroke=CRIM if rej else LINE)
          +f'<text x="{x+46}" y="732" text-anchor="middle" class="mono" font-size="19" font-weight="800" fill="{CRIM if rej else TEXT}">{n}</text>'
          +f'<text x="{x+46}" y="754" text-anchor="middle" font-size="11" fill="{MUTED}">{lab}</text>')
    body+=packet("M64 772 H1136",2.5,6,3.5)
    body+=f'<text x="64" y="804" font-size="15" fill="{MUTED}">Auto-select: distribution schema 11 · runtime schema 1 · explicit flag overrides</text>'
    body+=f'<text x="1136" y="804" text-anchor="end" font-size="15" fill="{MUTED}">catalog sha256 37e904c2… · no silent form change</text>'
    return panel(838,"VEIN — Vital Envelope Interchange Notation, Blood data serialization format, schemas 1 2 3 5 6 7 8 9 10 11 shipped, schema 4 rejected, Ed25519 signed version 2, schema 11 compressed catalog 9,556 bytes beating gzip -9 at 11,483, parallel validated load 26.7 to 27.6 ms at 1M, tests 42 of 42, fail closed",body)

# ---------------------------------------------------------------- bloodline
def bloodline():
    body=header("THE BLOODLINE · REGISTRY, NOT A MERGE","09 · BLOODLINE")
    body+=f'<text x="64" y="140" font-size="21" fill="{SILVER}">Projects stay in their own repos, listed like apps in a store. The STEM</text>'
    body+=f'<text x="64" y="172" font-size="21" fill="{SILVER}">project.stem is the listing card. Code is fetched at use time, never absorbed.</text>'
    body+=f'<text x="64" y="216" class="lab">CATALOG LIVE · SYNC EVERY SIX HOURS</text>'
    rows=[("listed",549,True),("GitHub link",422,False),("no link captured",126,False),("other link",1,False)]
    for i,(lab,v,hot) in enumerate(rows):
        y=232+i*62; w=430*v/549
        body+=(f'<text x="64" y="{y+20}" font-size="16" fill="{TEXT if hot else MUTED}">{lab}</text>'
          +f'<rect x="252" y="{y}" width="430" height="24" rx="6" fill="{CARD}" stroke="{LINE}"/>'
          +f'<rect x="252" y="{y}" width="{w:.0f}" height="24" rx="6" fill="{CRIM if hot else DEEP}"><animate attributeName="opacity" values="1;.72;1" dur="{CYCLE}" begin="{i*0.6}s" repeatCount="indefinite"/></rect>'
          +f'<text x="700" y="{y+20}" class="mono" font-size="17" font-weight="800" fill="{TEXT}">{v}</text>')
    tiers=[("LISTED","549 · discovery only"),("DECLARED","STEM + repo-control proof"),("LICENSED","verified · pullable"),("CORE","registry approval")]
    for i,(t,sub) in enumerate(tiers):
        y=232+i*66
        body+=(card(756,y,380,54,fill="#0a0506" if i==3 else CARD,stroke=CRIM if i==3 else LINE)
          +f'<text x="784" y="{y+34}" font-size="17" font-weight="700" letter-spacing="2" fill="{TEXT}">{t}</text>'
          +f'<text x="1108" y="{y+34}" text-anchor="end" font-size="13" fill="{MUTED}">{sub}</text>')
    steps=[("OWN REPO","project.stem · 76 B"),("CATALOG","549 · VEIN envelope"),("GRAPH","pulls by tier + weights"),("USE TIME","fetched from their repo")]
    for i,(t,sub) in enumerate(steps):
        x=64+i*(256+16)
        body+=(card(x,520,256,96,fill="#0a0506" if i in (0,3) else CARD,stroke=DEEP if i in (0,3) else LINE)
          +f'<text x="{x+128}" y="560" text-anchor="middle" font-size="17" font-weight="700" letter-spacing="2" fill="{TEXT}">{t}</text>'
          +f'<text x="{x+128}" y="590" text-anchor="middle" font-size="13" fill="{MUTED}">{sub}</text>')
        if i<3:
            body+=f'<path class="flow" d="M{x+256} 568 H{x+272}"/>'+packet(f"M{x+256} 568 H{x+272}",i*1.4,6,3.5)
    body+=f'<text x="64" y="656" font-size="15" fill="{MUTED}">STEM view 103 ns · batch 10k 96 ms · tests 13/13 · removal = delete project.stem</text>'
    body+=f'<text x="1136" y="656" text-anchor="end" font-size="15" font-weight="700" fill="{CRIM}">live · 549 Listed</text>'
    return panel(690,"The Bloodline registry live — 549 Listed projects, 422 with GitHub link, 126 no link captured, 1 other link, sync every six hours, STEM binary 76 bytes, view parse 103 ns, tests 13 of 13, never merged",body)

# ---------------------------------------------------------------- terminal
def terminal():
    # Dark only, always: no light variant, regardless of viewer theme.
    cardc=CARD; tx=TEXT; sil=SILVER; mut=MUTED; ln=LINE
    rows=[("OS","ACE — Adaptive Computational Environment"),
          ("Kernel","Blood (seL4 until measured gates are beaten)"),
          ("Language","Blood 0.0.30 proven · gate PASS"),
          ("Arch","x86-64 · QEMU pc/q35 · UEFI OVMF"),
          ("Shell","capability graph + declarative recipes"),
          ("Authority","session capability — no tokens"),
          ("Status","certified candidate · 20/20 suite"),
          ("Estimate","~90% OS · ~88% kernel — not 100"),
          ("License","Apache 2.0")]
    body=f"""{rail()}
<rect x="64" y="64" width="1072" height="440" rx="16" fill="{cardc}" stroke="{ln}"/>
<circle cx="96" cy="96" r="7" fill="{CRIM}"/><circle cx="124" cy="96" r="7" fill="{FAINT}"/><circle cx="152" cy="96" r="7" fill="{FAINT}"/>
<text x="600" y="102" text-anchor="middle" class="mono" font-size="15" fill="{mut}">ace@blood: ~</text>
<line x1="64" y1="120" x2="1136" y2="120" stroke="{ln}"/>
{mark(232,300,0.78)}
<text x="232" y="452" text-anchor="middle" font-size="16" font-weight="650" fill="{CRIM}">No bleed, Only BLOOD.</text>
<line x1="400" y1="144" x2="400" y2="480" stroke="{ln}"/>
<text x="440" y="168" class="mono" font-size="22" font-weight="800" fill="{tx}">ace<tspan fill="{CRIM}">@</tspan>blood</text>
<line x1="440" y1="184" x2="1104" y2="184" stroke="{ln}"/>"""
    for i,(k,v) in enumerate(rows):
        y=218+i*30
        body+=(f'<text x="440" y="{y}" class="mono" font-size="16" font-weight="700" fill="{CRIM}">{k}</text>'
               f'<text x="580" y="{y}" font-size="16" fill="{sil}">{v}</text>')
    body+=(f'<text x="440" y="492" class="mono" font-size="16" fill="{mut}">$</text>'
           f'<rect class="blink" x="462" y="478" width="9" height="17" fill="{CRIM}"/>')
    return panel(536,"ACE system card: Blood language, x86-64, certified candidate, Apache 2.0",body)

FILES={
 "ace-hero.svg":hero, "activity.svg":activity,
 "dashboard-vision.svg":vision, "dashboard-comparison.svg":comparison,
 "dashboard-status.svg":status, "dashboard-performance.svg":performance,
 "dashboard-metrics.svg":metrics, "dashboard-graph.svg":graph,
 "dashboard-components.svg":components, "dashboard-principles.svg":principles,
 "demo-placeholder.svg":demo, "dashboard-roadmap.svg":roadmap,
 "dashboard-vein.svg":vein, "dashboard-bloodline.svg":bloodline,
 "terminal-dark.svg":terminal,
}
if __name__=="__main__":
    for name,fn in FILES.items():
        (OUT/name).write_text(fn(),encoding="utf-8")
        print("wrote",name)
