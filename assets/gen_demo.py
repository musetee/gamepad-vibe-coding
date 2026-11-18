"""Generate assets/demo.svg: an animated gamepad-drives-terminal loop (CSS keyframes, 12 s)."""
import sys

T = 12.0  # loop length, seconds
OUT = sys.argv[1]

css = []
def pct(t):
    return f"{t / T * 100:.2f}%"

def show(name, start, end=11.4, fade=0.25):
    """Element fades in at `start`, out at `end`."""
    css.append(f"@keyframes {name}{{0%,{pct(start)}{{opacity:0}}{pct(start+fade)},{pct(end)}{{opacity:1}}{pct(end+fade)},100%{{opacity:0}}}}")
    css.append(f".{name}{{opacity:0;animation:{name} {T}s linear infinite}}")

def press(name, start, dur=0.5):
    """Button glow: quick flash."""
    css.append(f"@keyframes {name}{{0%,{pct(start)}{{opacity:0}}{pct(start+0.08)},{pct(start+dur)}{{opacity:1}}{pct(start+dur+0.2)},100%{{opacity:0}}}}")
    css.append(f".{name}{{opacity:0;animation:{name} {T}s linear infinite}}")

PROMPT = "add a dark mode toggle to settings"
CW = 9  # px per character (forced with textLength)
TW = len(PROMPT) * CW
TYPE_START, TYPE_END = 1.9, 4.6

# typing: a cover rect + cursor slide right in steps
css.append(
    f"@keyframes typing{{0%,{pct(TYPE_START)}{{transform:translateX(0)}}"
    f"{pct(TYPE_END)},100%{{transform:translateX({TW}px)}}}}"
)
css.append(f".typing{{animation:typing {T}s steps({len(PROMPT)}, end) infinite}}")
# cursor blinks, and hides once the prompt is sent
css.append("@keyframes blink{0%,50%{opacity:1}50.01%,100%{opacity:0}}")
css.append(".blink{animation:blink 1s steps(1) infinite}")
show("cursorvis", 0, end=5.0, fade=0.01)
css.append(".cursorvis{opacity:1}")
# typed text fades with the rest at loop end
show("prompttext", 0, fade=0.01)
css.append(".prompttext{opacity:1}")

# wave bars bounce
for i, (d, delay) in enumerate([(0.5, 0), (0.42, 0.1), (0.55, 0.2), (0.38, 0.05), (0.47, 0.15), (0.6, 0.25)]):
    css.append(f".w{i}{{transform-box:fill-box;transform-origin:center;animation:wave {d}s ease-in-out {delay}s infinite alternate}}")
css.append("@keyframes wave{from{transform:scaleY(.25)}to{transform:scaleY(1)}}")

# timeline
press("g_ls", 1.0, 0.6)
show("lbl_voice", 1.0, end=4.7)
show("voicebar", 1.4, end=4.8)
press("g_a1", 5.0)
show("lbl_enter", 5.0, end=6.4)
show("r1", 5.6)
show("r2", 6.2)
show("r3", 6.8)
show("lbl_approve", 7.7, end=9.1)
press("g_a2", 8.0)
show("sel", 6.8, end=8.4, fade=0.1)
show("r4", 8.6)
show("lbl_end", 9.4, end=11.4)

style = "\n".join(css)

MONO = "ui-monospace,'Cascadia Mono',Consolas,'SFMono-Regular',Menlo,monospace"
SANS = "-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 420" width="880" height="420" role="img" aria-label="A gamepad drives a terminal: left stick click starts voice typing, the spoken request is typed in, A sends it, the agent edits files, A approves the edit.">
<style>
{style}
.mono{{font-family:{MONO}}}
.sans{{font-family:{SANS}}}
</style>
<defs><clipPath id="term"><rect x="1" y="35" width="458" height="304"/></clipPath></defs>
<rect width="880" height="420" rx="18" fill="#0d1117"/>

<!-- ===== gamepad ===== -->
<g transform="translate(20,24)">
  <!-- triggers + bumpers -->
  <rect x="96" y="102" width="56" height="22" rx="9" fill="#3a4050"/>
  <rect x="248" y="102" width="56" height="22" rx="9" fill="#3a4050"/>
  <!-- body -->
  <path d="M112,122 C150,108 250,108 288,122 C322,134 346,210 350,262 C353,300 324,318 302,300 C288,288 276,266 262,256 C252,249 240,247 228,247 L172,247 C160,247 148,249 138,256 C124,266 112,288 98,300 C76,318 47,300 50,262 C54,210 78,134 112,122 Z" fill="#262b36" stroke="#465062" stroke-width="2"/>
  <!-- left stick -->
  <circle cx="132" cy="168" r="24" fill="#1a1e26"/>
  <circle cx="132" cy="168" r="17" fill="#3a4050"/>
  <circle class="g_ls" cx="132" cy="168" r="24" fill="#58a6ff" fill-opacity=".85"/>
  <circle class="g_ls" cx="132" cy="168" r="32" fill="none" stroke="#58a6ff" stroke-width="3"/>
  <!-- d-pad -->
  <g fill="#3a4050">
    <rect x="160" y="200" width="14" height="42" rx="3"/>
    <rect x="146" y="214" width="42" height="14" rx="3"/>
  </g>
  <!-- right stick -->
  <circle cx="236" cy="221" r="22" fill="#1a1e26"/>
  <circle cx="236" cy="221" r="15" fill="#3a4050"/>
  <!-- view / menu -->
  <rect x="181" y="160" width="14" height="9" rx="4" fill="#3a4050"/>
  <rect x="205" y="160" width="14" height="9" rx="4" fill="#3a4050"/>
  <!-- ABXY -->
  <g class="sans" font-size="11" font-weight="700" text-anchor="middle">
    <circle cx="268" cy="144" r="11" fill="#3a4050"/><text x="268" y="148" fill="#e3b341">Y</text>
    <circle cx="246" cy="166" r="11" fill="#3a4050"/><text x="246" y="170" fill="#58a6ff">X</text>
    <circle cx="290" cy="166" r="11" fill="#3a4050"/><text x="290" y="170" fill="#f85149">B</text>
    <circle cx="268" cy="188" r="11" fill="#3a4050"/>
    <circle class="g_a1" cx="268" cy="188" r="11" fill="#3fb950"/>
    <circle class="g_a2" cx="268" cy="188" r="11" fill="#3fb950"/>
    <circle class="g_a1" cx="268" cy="188" r="18" fill="none" stroke="#3fb950" stroke-width="3"/>
    <circle class="g_a2" cx="268" cy="188" r="18" fill="none" stroke="#3fb950" stroke-width="3"/>
    <text x="268" y="192" fill="#e6edf3">A</text>
  </g>

  <!-- captions -->
  <g class="sans" text-anchor="middle">
    <g class="lbl_voice">
      <text x="200" y="352" font-size="17" font-weight="600" fill="#e6edf3">Press left stick</text>
      <text x="200" y="374" font-size="13" fill="#8b949e">voice typing on · Win+H</text>
    </g>
    <g class="lbl_enter">
      <text x="200" y="352" font-size="17" font-weight="600" fill="#e6edf3">Press A</text>
      <text x="200" y="374" font-size="13" fill="#8b949e">send · Enter</text>
    </g>
    <g class="lbl_approve">
      <text x="200" y="352" font-size="17" font-weight="600" fill="#e6edf3">Press A again</text>
      <text x="200" y="374" font-size="13" fill="#8b949e">approve the edit</text>
    </g>
    <g class="lbl_end">
      <text x="200" y="352" font-size="17" font-weight="600" fill="#e6edf3">Vibe coding,</text>
      <text x="200" y="374" font-size="13" fill="#8b949e">hands on the gamepad</text>
    </g>
  </g>
</g>

<!-- ===== terminal ===== -->
<g transform="translate(400,40)">
  <rect width="460" height="340" rx="12" fill="#1e1e2e" stroke="#313244"/>
  <path d="M0,12 A12,12 0 0 1 12,0 H448 A12,12 0 0 1 460,12 V34 H0 Z" fill="#181825"/>
  <circle cx="20" cy="17" r="6" fill="#f38ba8"/>
  <circle cx="40" cy="17" r="6" fill="#f9e2af"/>
  <circle cx="60" cy="17" r="6" fill="#a6e3a1"/>
  <text x="230" y="22" class="sans" font-size="12" fill="#7f849c" text-anchor="middle">~/my-app — agent</text>

  <g class="mono" font-size="15">
    <!-- prompt line -->
    <text x="20" y="70" fill="#a6e3a1">❯</text>
    <text class="prompttext" x="40" y="70" fill="#cdd6f4" textLength="{TW}" lengthAdjust="spacingAndGlyphs">{PROMPT}</text>
    <g clip-path="url(#term)"><g class="typing">
      <rect x="40" y="52" width="{TW + 30}" height="26" fill="#1e1e2e"/>
      <g class="cursorvis"><rect class="blink" x="40" y="55" width="9" height="19" fill="#cdd6f4"/></g>
    </g></g>

    <!-- agent output -->
    <g class="r1"><text x="20" y="108" fill="#f9e2af">●</text><text x="40" y="108" fill="#bac2de">Reading src/settings.tsx</text></g>
    <g class="r2"><text x="20" y="136" fill="#f9e2af">●</text><text x="40" y="136" fill="#bac2de">Adding &lt;ThemeToggle /&gt;</text></g>
    <g class="r3">
      <rect x="20" y="152" width="420" height="88" rx="6" fill="none" stroke="#cba6f7" stroke-opacity=".6"/>
      <text x="36" y="178" fill="#cdd6f4">Apply edit to settings.tsx?</text>
      <rect class="sel" x="30" y="188" width="140" height="22" rx="4" fill="#cba6f7" fill-opacity=".18"/>
      <text x="36" y="204" fill="#cba6f7">❯ 1. Yes</text>
      <text x="54" y="228" fill="#7f849c">2. No</text>
    </g>
    <g class="r4"><text x="20" y="270" fill="#a6e3a1">✓</text><text x="40" y="270" fill="#a6e3a1">Edited 2 files · dark mode is live</text></g>
  </g>

  <!-- Windows voice typing bar -->
  <g class="voicebar">
    <rect x="90" y="276" width="280" height="46" rx="23" fill="#2b2b2b" stroke="#4a4a4a"/>
    <circle cx="116" cy="299" r="15" fill="#4cc2ff"/>
    <path d="M112,292 a4,4 0 0 1 8,0 v7 a4,4 0 0 1 -8,0 Z M108,299 a8,8 0 0 0 16,0 M116,307 v4" fill="none" stroke="#1b1b1b" stroke-width="2" stroke-linecap="round"/>
    <text x="142" y="304" class="sans" font-size="14" fill="#e6e6e6">Listening…</text>
    <g fill="#4cc2ff">
      <rect class="w0" x="262" y="287" width="5" height="24" rx="2.5"/>
      <rect class="w1" x="274" y="287" width="5" height="24" rx="2.5"/>
      <rect class="w2" x="286" y="287" width="5" height="24" rx="2.5"/>
      <rect class="w3" x="298" y="287" width="5" height="24" rx="2.5"/>
      <rect class="w4" x="310" y="287" width="5" height="24" rx="2.5"/>
      <rect class="w5" x="322" y="287" width="5" height="24" rx="2.5"/>
    </g>
  </g>
</g>
</svg>
'''
open(OUT, "w").write(svg)
print("wrote", OUT, len(svg), "bytes")
