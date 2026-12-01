"""Covers for the Before and After collection (1600x800), in the house template:
tag pill, a large grade and subject block, title, and the example's first two pages, tilted, in a circle.
Run: python3 tools/covermaker/before_after_covers.py PAGES_DIR
PAGES_DIR holds a PNG of each page, named like Poetry1.png and Poetry2.png."""
import asyncio, os, html, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FONT = os.path.join(ROOT, "tools")
TONES = {  # same as make_covers.py: bg, text, pill bg, pill text, underline, circle
 "navy":  ("#05415B","#FFFFFF","#F2A766","#05415B","#F2A766","#FCF2E8"),
 "orange":("#F2A766","#05415B","#05415B","#FFFFFF","#FFFFFF","#FCF2E8"),
 "peach": ("#F8CFA3","#05415B","#05415B","#FFFFFF","#038FDD","#FCF2E8"),
 "sage":  ("#BFDCC2","#05415B","#FFFFFF","#05415B","#038FDD","#FCF2E8"),
 "sky":   ("#DDEEFA","#05415B","#FCF2E8","#05415B","#038FDD","#FFFFFF"),
 "cream": ("#FCF2E8","#05415B","#DDEEFA","#05415B","#F2A766","#F8CFA3"),
}

# (cover file, tone, title, meta, first page image, second page image)
COVERS = [
 ("covers/75-Before-and-After-Animal-Features.png", "sky", "Animal Features", "Grade 1 | ELA", "Features1", "Features2"),
 ("covers/76-Before-and-After-Animal-Sort.png", "sage", "Animal Sort", "Grade 2 | Science", "AnimalSort1", "AnimalSort2"),
 ("covers/77-Before-and-After-Zoo-Area.png", "peach", "Zoo Area", "Grade 3 | Math", "Zoo1", "Zoo2"),
 ("covers/78-Before-and-After-Poetry-Detectives.png", "cream", "Poetry Detectives", "Grade 4 | ELA", "Poetry1", "Poetry2"),
 ("covers/79-Before-and-After-Character-Traits.png", "sky", "Character Traits", "Grade 5 | ELA", "Traits1", "Traits2"),
 ("covers/80-Before-and-After-Pasta-Towers.png", "orange", "Pasta Towers", "Grade 6 | Science", "Towers1", "Towers2"),
 ("covers/81-Before-and-After-Energy-Sources.png", "sage", "Energy Sources", "Grade 6 | Science", "Energy1", "Energy2"),
 ("covers/82-Before-and-After-Things-Getting-Warmer.png", "peach", "Things Getting Warmer", "Grade 6 | Science", "Warm1", "Warm2"),
 ("covers/83-Before-and-After-New-Orleans-Floods.png", "navy", "New Orleans Floods", "Grade 7 | Science", "Nola1", "Nola2"),
 ("covers/84-Before-and-After-Cell-Transport.png", "cream", "Cell Transport", "Grade 7 | Science", "Cells1", "Cells2"),
 ("covers/85-Before-and-After-Government-Spending.png", "sky", "Government Spending", "Grades 10–12 | Social Studies", "Main", "Example2"),
]

def page(tone, title, meta, p1, p2):
    bg, fg, pb, pf, ul, circ = TONES[tone]
    # Grade and subject are big on purpose: that is how people search for an example.
    grade, subj = [m.strip() for m in meta.split("|")]
    size = 84 if len(title) <= 18 else 76 if len(title) <= 22 else 68
    chip_bg, chip_fg = ("#FFFFFF", "#05415B") if tone == "navy" else ("#05415B", "#FFFFFF")
    return f"""<!doctype html><html><head><style>
@font-face{{font-family:Manrope;src:url('file://{FONT}/Manrope-VariableFont_wght.ttf');font-weight:200 800}}
*{{margin:0;box-sizing:border-box}} body{{width:1600px;height:800px;overflow:hidden;background:{bg};font-family:Manrope;color:{fg};position:relative}}
.txt{{position:absolute;left:90px;top:0;bottom:0;width:720px;display:flex;flex-direction:column;justify-content:center}}
.pill{{align-self:flex-start;background:{pb};color:{pf};font-weight:800;font-size:26px;letter-spacing:.09em;text-transform:uppercase;padding:12px 28px;border-radius:40px}}
.gs{{align-self:flex-start;margin-top:34px;background:{chip_bg};color:{chip_fg};border-radius:22px;padding:18px 34px 20px;display:flex;flex-direction:column;gap:2px}}
.gs .g{{font-size:76px;font-weight:800;line-height:1;letter-spacing:-.01em}}
.gs .s{{font-size:52px;font-weight:700;line-height:1.1;opacity:.92}}
h1{{font-size:{size}px;line-height:1.06;font-weight:800;letter-spacing:-.02em;margin:34px 0 0}}
.circ{{position:absolute;right:-60px;top:50%;transform:translateY(-50%);width:760px;height:760px;border-radius:50%;background:{circ}}}
.pg{{position:absolute;width:400px;height:518px;object-fit:cover;border-radius:10px;box-shadow:0 22px 40px -18px rgba(5,65,91,.55);border:1px solid rgba(5,65,91,.12)}}
.p2{{right:130px;top:150px;transform:rotate(7deg)}} .p1{{right:270px;top:120px;transform:rotate(-5deg)}}
</style></head><body><div class="circ"></div>
<img class="pg p2" src="file://{p2}"><img class="pg p1" src="file://{p1}">
<div class="txt"><div class="pill">Before and After</div>
<div class="gs"><div class="g">{html.escape(grade)}</div><div class="s">{html.escape(subj)}</div></div>
<h1>{html.escape(title)}</h1></div></body></html>"""

async def main(pages_dir):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1600, "height": 800})
        for out, tone, title, meta, a, c in COVERS:
            tmp = "/tmp/_ba_cover.html"
            open(tmp, "w").write(page(tone, title, meta, f"{pages_dir}/{a}.png", f"{pages_dir}/{c}.png"))
            await pg.goto("file://" + tmp); await pg.wait_for_timeout(200)
            await pg.screenshot(path=os.path.join(ROOT, out)); print("made", out)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
