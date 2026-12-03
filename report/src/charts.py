"""Generate static SVG charts for the report (print PDF, so no hover layer)."""
TEAL = "#0d9488"; PLC = "#c2410c"; INK = "#1b2430"; INK2 = "#46505c"; GRID = "#e3e7ec"; AX = "#9aa7b6"


def forest():
    rows = [
        ("Grossberg 2020｜NCT01862640", "固定 1 mg/日，12 週", 0.23, -3.40, 3.86, "n.s."),
        ("Grossberg 2020｜NCT01862640", "固定 2 mg/日，12 週", -3.77, -7.38, -0.17, "p=0.040"),
        ("Grossberg 2020｜NCT01922258", "彈性 0.5–2 mg/日，12 週", -2.34, -5.49, 0.82, "n.s."),
        ("Lee 2023｜NCT03548584", "固定 2 或 3 mg/日，12 週", -5.32, -8.77, -1.87, "p=0.003｜d=0.35"),
        ("Nakamura 2024｜NCT03620981（日本）", "1 mg/日，10 週", -3.7, -6.8, -0.7, "p=0.018"),
        ("Nakamura 2024｜NCT03620981（日本）", "2 mg/日，10 週", -7.2, -10.0, -4.3, "p<0.0001"),
    ]
    pooled = ("Cummings 2026 合併分析（N=621）", "2 或 3 mg/日，12 週", -4.50, -6.90, -2.10, "p<0.001｜d=0.30")
    W, rowh, top = 680, 30, 34
    lx, rx = 300, 560          # plot area x-range
    xmin, xmax = -12, 6
    sx = lambda v: lx + (v - xmin) / (xmax - xmin) * (rx - lx)
    H = top + rowh * (len(rows) + 1) + 52
    o = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Brexpiprazole 各試驗 CMAI 總分差異森林圖">']
    # grid + ticks
    for t in range(-12, 7, 2):
        x = sx(t)
        o.append(f'<line x1="{x:.1f}" y1="{top-6}" x2="{x:.1f}" y2="{H-40}" stroke="{GRID}" stroke-width="1"/>')
        o.append(f'<text x="{x:.1f}" y="{H-26}" font-size="10" fill="{INK2}" text-anchor="middle">{t}</text>')
    o.append(f'<line x1="{sx(0):.1f}" y1="{top-10}" x2="{sx(0):.1f}" y2="{H-40}" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<text x="{(lx+rx)/2:.0f}" y="{H-8}" font-size="10.5" fill="{INK2}" text-anchor="middle">CMAI 總分 LS mean difference vs placebo（95% CI）</text>')
    o.append(f'<text x="{sx(-6):.1f}" y="{top-14}" font-size="10" fill="{TEAL}" text-anchor="middle" font-weight="700">← 有利 brexpiprazole</text>')
    o.append(f'<text x="{sx(3.2):.1f}" y="{top-14}" font-size="10" fill="{INK2}" text-anchor="middle">有利 placebo →</text>')
    o.append(f'<text x="4" y="{top-14}" font-size="10.5" fill="{INK}" font-weight="700">試驗｜劑量與療程</text>')
    o.append(f'<text x="{W-4}" y="{top-14}" font-size="10.5" fill="{INK}" font-weight="700" text-anchor="end">差異（95% CI）</text>')

    def row(i, r, diamond=False):
        y = top + rowh * i + rowh / 2
        name, dose, m, lo, hi, p = r
        sig = hi < 0
        col = TEAL if sig else "#8a96a3"
        if i % 2 == 0:
            o.append(f'<rect x="0" y="{y-rowh/2:.1f}" width="{W}" height="{rowh}" fill="#f6f8fa" opacity="0.8"/>')
        o.append(f'<text x="4" y="{y-2:.1f}" font-size="10" fill="{INK}" font-weight="{700 if diamond else 500}">{name}</text>')
        o.append(f'<text x="4" y="{y+10:.1f}" font-size="9" fill="{INK2}">{dose}</text>')
        if diamond:
            o.append(f'<polygon points="{sx(lo):.1f},{y:.1f} {sx(m):.1f},{y-8:.1f} {sx(hi):.1f},{y:.1f} {sx(m):.1f},{y+8:.1f}" fill="{TEAL}" stroke="#fff" stroke-width="2"/>')
        else:
            o.append(f'<line x1="{sx(lo):.1f}" y1="{y:.1f}" x2="{sx(hi):.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="2" stroke-linecap="round"/>')
            o.append(f'<rect x="{sx(m)-5:.1f}" y="{y-5:.1f}" width="10" height="10" rx="2" fill="{col}" stroke="#fff" stroke-width="2"/>')
        fm = lambda v: (f"{v:.2f}").replace("-", "−")
        o.append(f'<text x="{W-4}" y="{y-2:.1f}" font-size="10" fill="{INK}" text-anchor="end" font-weight="{700 if (sig or diamond) else 400}">{fm(m)}（{fm(lo)}, {fm(hi)}）</text>')
        o.append(f'<text x="{W-4}" y="{y+10:.1f}" font-size="8.6" fill="{INK2}" text-anchor="end">{p}</text>')

    for i, r in enumerate(rows):
        row(i, r)
    o.append(f'<line x1="0" y1="{top+rowh*len(rows)+1}" x2="{W}" y2="{top+rowh*len(rows)+1}" stroke="{AX}" stroke-dasharray="3 3"/>')
    row(len(rows), pooled, diamond=True)
    o.append('</svg>')
    return "\n".join(o)


def safety():
    data = [
        ("因 AE 停藥", 6.3, 3.4),
        ("頭痛", 7.6, 9.3),
        ("EPS 相關 TEAE", 5.3, 3.1),
        ("心血管 TEAE", 3.7, 2.3),
        ("嗜睡／鎮靜", 3.7, 1.8),
        ("死亡", 0.9, 0.3),
        ("腦血管 TEAE", 0.5, 0.3),
    ]
    W, lab, top, gh, bh = 680, 120, 30, 34, 11
    xmax = 10
    pw = W - lab - 60
    sx = lambda v: lab + v / xmax * pw
    H = top + gh * len(data) + 30
    o = [f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Brexpiprazole 與安慰劑 12 週不良事件發生率比較">']
    # legend
    o.append(f'<rect x="{lab}" y="6" width="12" height="10" rx="2" fill="{TEAL}"/><text x="{lab+17}" y="15" font-size="10" fill="{INK}">Brexpiprazole 0.5–3 mg/日（N=655）</text>')
    o.append(f'<rect x="{lab+245}" y="6" width="12" height="10" rx="2" fill="{PLC}"/><text x="{lab+262}" y="15" font-size="10" fill="{INK}">Placebo（N=388）</text>')
    for t in range(0, xmax + 1, 2):
        x = sx(t)
        o.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{H-24}" stroke="{GRID}"/>')
        o.append(f'<text x="{x:.1f}" y="{H-10}" font-size="9.5" fill="{INK2}" text-anchor="middle">{t}%</text>')
    for i, (n, b, p) in enumerate(data):
        y = top + gh * i + 5
        o.append(f'<text x="{lab-8}" y="{y+bh+4}" font-size="10.5" fill="{INK}" text-anchor="end">{n}</text>')
        for j, (v, c) in enumerate(((b, TEAL), (p, PLC))):
            yy = y + j * (bh + 2)
            w = max(sx(v) - lab, 1.5)
            o.append(f'<path d="M{lab},{yy} h{w-4:.1f} a4,4 0 0 1 4,4 v{bh-8} a4,4 0 0 1 -4,4 h-{w-4:.1f} z" fill="{c}"/>' if w > 8 else f'<rect x="{lab}" y="{yy}" width="{w:.1f}" height="{bh}" fill="{c}"/>')
            o.append(f'<text x="{lab+w+4:.1f}" y="{yy+bh-1.5}" font-size="9.2" fill="{INK}">{v:.1f}%</text>')
    o.append(f'<line x1="{lab}" y1="{top-2}" x2="{lab}" y2="{H-24}" stroke="{AX}" stroke-width="1.2"/>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    import sys, pathlib
    src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    out = src.replace("{{FOREST}}", forest()).replace("{{SAFETY}}", safety())
    pathlib.Path(sys.argv[2]).write_text(out, encoding="utf-8")
