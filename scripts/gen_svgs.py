"""Generate every drawn asset in the profile README.

Usage:
    pip install fonttools brotli uharfbuzz
    python scripts/gen_svgs.py assets
"""
import random
import sys
from pathlib import Path

from outline import draw, width

# Palette: the navy and blue of the CV, medallion colours for data layers.
NAVY, PANEL, LINE = "#14213d", "#1b2c50", "#3a4f7c"
PAPER, MIST = "#f2f5fa", "#b3c0d8"
BLUE, GOLD, BRONZE, SILVER = "#6fa8f5", "#f2b441", "#d9935a", "#cbd5e6"
# Readable on both GitHub themes, for headings that sit directly on the page.
HEADING, BUTTON = "#3f7fd9", "#1f4e9e"

W, M = 1000, 48


def svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}" role="img">'
            f"<title>{title}</title>\n{body}\n</svg>\n")


def panel(h):
    return f'<rect width="{W}" height="{h}" rx="12" fill="{NAVY}"/>'


def banner():
    """The same 30 records three times: scattered, modelled into a table, charted."""
    h, bars = 320, [4, 6, 5, 8, 7]
    peak = bars.index(max(bars))
    step, r = 19, 6
    rng = random.Random(11)
    dots = [(b, i) for b, n in enumerate(bars) for i in range(n)]
    colour = lambda b: GOLD if b == peak else BLUE
    base = 232
    out = [panel(h),
           draw(M, 104, "Jaideep Gupta", 62, PAPER, "display", 700),
           draw(M, 146, "Tableau Developer, Analytics Engineer", 23, PAPER, "display", 600),
           draw(M, 196, "Four years of BI. Now I also build the", 18, MIST),
           draw(M, 221, "pipelines that feed the dashboards.", 18, MIST),
           draw(M, 272, "Open to Tableau and analytics engineering roles", 16, GOLD, weight=600)]
    placed = []
    while len(placed) < len(dots):
        p = (rng.uniform(530, 645), rng.uniform(base - 7 * step - 4, base))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 210 for q in placed):
            placed.append(p)
    rng.shuffle(placed)
    for k, (b, i) in enumerate(dots):
        spots = [placed[k], (700 + k % 5 * step, base - (5 - k // 5) * step), (846 + b * step * 1.25, base - i * step)]
        out += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour(b)}"/>' for x, y in spots]
    out.append(f'<path d="M836 {base + 13}H952" stroke="{LINE}" stroke-width="2"/>')
    for x, label in ((588, "Raw"), (738, "Modelled"), (894, "Charted")):
        out.append(draw(x, 272, label, 16, MIST, anchor="middle"))
    return svg(W, h, "Jaideep Gupta, Tableau Developer and Analytics Engineer", "\n".join(out))


def flow(y, nodes, h=62):
    """A left-to-right pipeline: (title, detail, colour) per step."""
    nw = 122
    step = (W - 2 * M - nw) / (len(nodes) - 1)
    out = []
    for i, (title, sub, c) in enumerate(nodes):
        x = M + i * step
        if i:
            out.append(f'<path d="M{x - step + nw + 5:.1f} {y + h/2}H{x - 9:.1f}m-6 -5l6 5l-6 5" fill="none" stroke="{MIST}" stroke-width="1.8"/>')
        out.append(f'<rect x="{x:.1f}" y="{y}" width="{nw}" height="{h}" rx="4" fill="{PANEL}"/>'
                   f'<rect x="{x:.1f}" y="{y}" width="{nw}" height="4" fill="{c}"/>'
                   + draw(x + nw / 2, y + 30, title, 17, PAPER, "display", 600, "middle")
                   + draw(x + nw / 2, y + 49, sub, 12.5, MIST, anchor="middle"))
    return "".join(out)


def atliq():
    h = 340
    batch = [("Azure SQL", "OLTP and CSV", BLUE), ("ADF", "metadata-driven", BLUE), ("Bronze", "ADLS Gen2", BRONZE),
             ("Silver", "Spark MERGE", SILVER), ("Gold", "dbt star schema", GOLD), ("Power BI", "Microsoft Fabric", BLUE)]
    stream = [("Producer", "order events", BLUE), ("Kafka", "topic", BLUE), ("Bronze", "stream ingest", BRONZE),
              ("Silver", "dedup, watermark", SILVER), ("Gold", "aggregates", GOLD), ("Airflow", "runs the DAG", BLUE)]
    body = [panel(h),
            draw(M, 56, "Batch, every night", 20, PAPER, "display", 600), flow(76, batch),
            draw(M, 192, "Streaming, in real time", 20, PAPER, "display", 600), flow(212, stream),
            draw(M, 310, "13 dbt models and 18 tests, run by GitHub Actions on every pull request", 15, MIST)]
    return svg(W, h, "AtliQ Commerce architecture", "\n".join(body))


def healthcare():
    h = 562
    nodes = [("10 CSVs", "hospital data", BLUE), ("Bronze", "raw Delta", BRONZE), ("Staging", "10 dbt views", SILVER),
             ("Intermediate", "7 dbt tables", SILVER), ("Marts", "7 dbt tables", GOLD), ("Tests", "20 dbt tests", BLUE)]

    def box(x, y, w, title, sub, c):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="66" rx="4" fill="{PANEL}"/><rect x="{x}" y="{y}" width="4" height="66" fill="{c}"/>'
                + draw(x + 20, y + 30, title, 19, PAPER, "text", 600) + draw(x + 20, y + 51, sub, 14, MIST))

    dims = [(48, 296, "dim_patient", 419), (48, 386, "dim_doctor", 419), (48, 476, "dim_department", 419),
            (752, 386, "dim_date", 419), (752, 476, "dim_insurance", 509)]
    links = "".join(f'<path d="M{x + 200 if x < 400 else x} {y + 33}L{380 if x < 400 else 620} {t}" stroke="{LINE}" stroke-width="2"/>' for x, y, _, t in dims)
    body = [panel(h), draw(M, 62, "Healthcare Data Platform", 30, PAPER, "display", 700), flow(96, nodes, 66),
            draw(M, 256, "Gold star schema", 24, PAPER, "display", 600), links,
            *(box(x, y, 200, n, "dimension", BLUE) for x, y, n, _ in dims),
            box(380, 386, 240, "fact_encounter", "one row per encounter", GOLD),
            box(380, 476, 240, "fact_billing", "one row per bill", GOLD)]
    return svg(W, h, "Healthcare Data Platform architecture", "\n".join(body))


def realty():
    h = 210
    nodes = [("Salesforce", "15+ extracts", BLUE), ("Amazon S3", "6 loads a day", BRONZE), ("PostgreSQL", "Amazon RDS", SILVER),
             ("Star schema", "4 facts, 5 dims", GOLD), ("Tableau", "one global view", BLUE)]
    body = [panel(h), draw(M, 56, "Rebuilding the data model behind the dashboards", 20, PAPER, "display", 600), flow(76, nodes),
            draw(M, 180, "The ingestion already existed. My work is the PostgreSQL star schema and the dashboards.", 15, MIST)]
    return svg(W, h, "Real estate reporting: data model and dashboards", "\n".join(body))


def heading(text, size):
    w = width(text, "display", 700, size)
    return svg(round(w + 2), round(size * 1.3), text, draw(0, size * 0.98, text, size, HEADING, "display", 700))


def button(text, solid):
    w = round(width(text, "text", 600, 15) + 28)
    box = (f'<rect width="{w}" height="34" rx="5" fill="{BUTTON}"/>' if solid else
           f'<rect x="1" y="1" width="{w - 2}" height="32" rx="4" fill="none" stroke="{HEADING}" stroke-width="1.6"/>')
    return svg(w, 34, text, box + draw(w / 2, 22.3, text, 15, PAPER if solid else HEADING, "text", 600, "middle"))


SECTIONS = ["About me", "Key skills", "Client work", "My projects", "My experience", "Certificates and education", "Let's connect"]
CATEGORIES = ["Data engineering", "Tableau", "Power BI", "Python", "More projects", "Currently learning"]
SOLID = ["Portfolio", "Email", "LinkedIn", "Live dashboard", "Live demo", "Live app"]
OUTLINE = ["Tableau Public", "Codebasics", "YouTube", "Code"]


def slug(text):
    return text.lower().replace("'", "").replace(" ", "-")


if __name__ == "__main__":
    out = Path(sys.argv[1])
    ui = out / "ui"
    ui.mkdir(parents=True, exist_ok=True)
    files = {out / "profile-banner.svg": banner(), out / "atliq-architecture.svg": atliq(),
             out / "healthcare-architecture.svg": healthcare(), out / "realty-architecture.svg": realty()}
    files |= {ui / f"h-{slug(t)}.svg": heading(t, 30) for t in SECTIONS}
    files |= {ui / f"h-{slug(t)}.svg": heading(t, 23) for t in CATEGORIES}
    files |= {ui / f"b-{slug(t)}.svg": button(t, t in SOLID) for t in SOLID + OUTLINE}
    for path, content in files.items():
        path.write_text(content, encoding="utf-8")
    print(f"wrote {len(files)} files")
