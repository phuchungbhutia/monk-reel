"""Generate dual-font ASS captions for the donghua pipeline:
base = Bahnschrift (condensed sans, black), keyword = Georgia bold-italic in teal accent."""
import pathlib

BASE = pathlib.Path(__file__).parent
WORDS = [15, 6, 13, 13, 9, 12, 12, 13, 10, 9, 8, 10, 8, 13]
TOTAL_W = sum(WORDS)
V0, VSPAN = 0.4, 58.9
B = [0.0]
acc = 0
for w in WORDS[:-1]:
    acc += w
    B.append(V0 + VSPAN * acc / TOTAL_W)
B.append(60.0)

# (lines, keyword) — lines are plain caption lines; keyword word gets accent styling inline
CAPS = [
    (["A boy once asked a teacher", "how to quiet a racing mind at night."], "quiet"),
    (["This was the", "surprising answer:"], "surprising"),
    (['"Sit on your mat.', "Tell your thoughts to stop,", "said the teacher."], "Tell"),
    (["The boy closed his eyes.", "He tried to push every worry away."], "push"),
    (["His face was tight.", "His chest felt heavy."], "heavy"),
    (["Soon he put his hands up.", "He was tired and gave up."], "tired"),
    (['"I try to stop them,', 'but they just get louder," he said.'], "louder"),
    (["The teacher smiled.", "He pointed to a dark pond", "by the garden."], "dark"),
    (["If you slap the water,", "you make more ripples."], "ripples"),
    (['"But leave it alone,', 'and calm will follow."'], "calm"),
    (['"What do you mean?"', "the boy asked."], "What"),
    (['"Try again.', "Just follow your breath, in and out."], "breath"),
    (['"Feel it come in.', 'Feel it go out."'], "out"),
    (["And when he stopped fighting,", "sleep slowly found him in the quiet..."], "quiet"),
]

TEAL_BGR = "&H00A08C00&"  # RGB(0,140,160) -> ASS alpha+blue+green+red

def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def accented(line, kw):
    if kw not in line:
        return line
    pre, post = line.split(kw, 1)
    return (pre + "{\\fnGeorgia\\i1\\b1\\fs64\\1c" + TEAL_BGR + "}" + kw +
            "{\\fnBahnschrift\\i0\\b0\\fs58\\1c&H000000&}" + post)

lines = []
lines.append("[Script Info]")
lines.append("ScriptType: v4.00+")
lines.append("PlayResX: 1080")
lines.append("PlayResY: 1920")
lines.append("WrapStyle: 2")
lines.append("ScaledBorderAndShadow: yes")
lines.append("")
lines.append("[V4+ Styles]")
lines.append("Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding")
lines.append("Style: Base,Bahnschrift,58,&H00000000,&H00000000,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,8,50,50,96,1")
lines.append("")
lines.append("[Events]")
lines.append("Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text")
for i, (cls, kw) in enumerate(CAPS):
    text = "\\N".join(accented(l, kw) for l in cls)
    lines.append(f"Dialogue: 0,{ts(B[i])},{ts(B[i+1])},Base,,0,0,0,,{text}")

out = BASE / 'captions.ass'
out.write_text("\n".join(lines) + "\n", encoding='utf-8')
print('wrote', out)
