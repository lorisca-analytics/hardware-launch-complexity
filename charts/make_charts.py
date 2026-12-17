"""Draws the two README charts as plain SVG from the same files the tests read."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "schedule"))
import cpm  # noqa: E402

TEAL, TEAL_BG = "#0f6e56", "#e1f5ee"
AMBER, AMBER_BG = "#854f0b", "#faeeda"
GRAY, GRAY_BG = "#6b6963", "#e8e6df"
INK, LINE = "#22211f", "#dedbd2"
FONT = "font-family='Archivo, Helvetica, Arial, sans-serif'"


def text(x, y, s, size=13, fill=INK, anchor="start", weight="400"):
    return f"<text x='{x}' y='{y}' font-size='{size}' fill='{fill}' text-anchor='{anchor}' font-weight='{weight}' {FONT}>{s}</text>"


def schedule_chart():
    tasks = cpm.load()
    sched, end = cpm.schedule(tasks)
    left, width, row, top = 230, 560, 34, 40
    scale = width / end
    h = top + row * len(sched) + 60
    out = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 860 {h}' width='860' height='{h}'>",
           f"<rect width='860' height='{h}' fill='#ffffff'/>"]
    for day in (1, 30, 60, 90, 120, 150, 164):
        x = left + (day - 1) * scale
        out.append(f"<line x1='{x:.1f}' y1='{top - 8}' x2='{x:.1f}' y2='{top + row * len(sched)}' stroke='{LINE}'/>")
        out.append(text(x, top - 14, f"Day {day}", 11, GRAY, "middle"))
    for i, (t, s) in enumerate(sched.items()):
        y = top + i * row + 6
        x = left + (s["es"] - 1) * scale
        w = tasks[t]["duration"] * scale
        critical = s["float"] == 0
        assumed = t == "rollout"
        out.append(text(left - 12, y + 16, tasks[t]["name"], 13, INK, "end"))
        if s["float"]:
            fx = x + w
            out.append(f"<rect x='{fx:.1f}' y='{y + 8}' width='{s['float'] * scale:.1f}' height='6' fill='{GRAY_BG}'/>")
        fill, stroke = (TEAL_BG, TEAL) if critical else (AMBER_BG, AMBER) if t == "certifications" else (GRAY_BG, GRAY)
        dash = " stroke-dasharray='5 3'" if assumed else ""
        out.append(f"<rect x='{x:.1f}' y='{y}' width='{w:.1f}' height='22' rx='4' fill='{fill}' stroke='{stroke}'{dash}/>")
        label = "assumed, no task in the plan's network" if assumed else f"float {s['float']}" if s["float"] else ""
        if label:
            lx = x + w + (s["float"] * scale if s["float"] else 0) + 8
            anchor = "start"
            if lx > 780:
                lx, anchor = x - 8, "end"
            out.append(text(lx, y + 16, label, 11, GRAY, anchor))
    y = top + row * len(sched) + 28
    out.append(f"<rect x='{left}' y='{y - 11}' width='14' height='12' fill='{TEAL_BG}' stroke='{TEAL}'/>")
    out.append(text(left + 20, y, "critical, zero float", 12, GRAY))
    out.append(f"<rect x='{left + 160}' y='{y - 11}' width='14' height='12' fill='{AMBER_BG}' stroke='{AMBER}'/>")
    out.append(text(left + 180, y, "closest to critical", 12, GRAY))
    out.append(f"<rect x='{left + 320}' y='{y - 7}' width='24' height='6' fill='{GRAY_BG}'/>")
    out.append(text(left + 350, y, "float", 12, GRAY))
    out.append("</svg>")
    (ROOT / "charts" / "schedule.svg").write_text("\n".join(out) + "\n")


def complexity_chart():
    with open(ROOT / "complexity" / "scores.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    left, unit, row, top = 300, 100, 22, 30
    cats = ["structural", "socio-political", "emergent"]
    h = top + row * len(rows) + 34 * len(cats) + 40
    out = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 820 {h}' width='820' height='{h}'>",
           f"<rect width='820' height='{h}' fill='#ffffff'/>"]
    for s in range(1, 5):
        x = left + s * unit
        out.append(f"<line x1='{x}' y1='{top - 6}' x2='{x}' y2='{h - 40}' stroke='{LINE}'/>")
        out.append(text(x, top - 12, str(s), 11, GRAY, "middle"))
    y = top
    for cat in cats:
        items = [r for r in rows if r["category"] == cat]
        mean = sum(int(r["score"]) for r in items) / len(items)
        y += 22
        out.append(text(12, y, f"{cat.capitalize()}, average {mean:.2f}", 13, INK, "start", "600"))
        y += 6
        for r in items:
            mine = r["added_by_me"] == "yes"
            fill, stroke = (AMBER_BG, AMBER) if mine else (TEAL_BG, TEAL)
            out.append(text(left - 10, y + 15, r["dimension"], 12, INK, "end"))
            out.append(f"<rect x='{left}' y='{y + 3}' width='{int(r['score']) * unit}' height='15' rx='3' fill='{fill}' stroke='{stroke}'/>")
            y += row
        y += 6
    y = h - 16
    out.append(f"<rect x='{left}' y='{y - 11}' width='14' height='12' fill='{AMBER_BG}' stroke='{AMBER}'/>")
    out.append(text(left + 20, y, "rows I added to the standard model", 12, GRAY))
    out.append("</svg>")
    (ROOT / "charts" / "complexity.svg").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    schedule_chart()
    complexity_chart()
