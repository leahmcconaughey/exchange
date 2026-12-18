"""Covers for the Blueprint Micro-moves collection (1600x800), in the house template:
tag pill, a large grade and subject block, title, and the example's first two pages, tilted, in a circle.
Run: python3 tools/covermaker/micro_moves_covers.py PAGES_DIR
PAGES_DIR holds a PNG of each page, named like Rescue-Team1.png and Rescue-Team2.png."""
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
 ("covers/105-Micro-moves-Favorite-Way-to-Eat-an-Apple.png", "peach", "Favorite Way to Eat an Apple", "Grade 1 | ELA", "Favorite-Way-to-Eat-an-Apple1", "Favorite-Way-to-Eat-an-Apple2"),
 ("covers/107-Micro-moves-Reindeer-and-Human-Tools.png", "sky", "Reindeer and Human Tools", "Grade 1 | ELA", "Reindeer-and-Human-Tools1", "Reindeer-and-Human-Tools2"),
 ("covers/101-Micro-moves-Cat-for-Christmas.png", "sage", "A Cat for Christmas", "Grade 2 | ELA", "Cat-for-Christmas1", "Cat-for-Christmas2"),
 ("covers/103-Micro-moves-Donut-Array.png", "peach", "Donut Array", "Grade 3 | Math", "Donut-Array1", "Donut-Array2"),
 ("covers/95-Micro-moves-Seconds-and-Minutes.png", "sky", "Seconds and Minutes Sort", "Grade 4 | Math", "Seconds-and-Minutes1", "Seconds-and-Minutes2"),
 ("covers/96-Micro-moves-Poetry-Detectives.png", "peach", "Poetry Detectives", "Grade 4 | ELA", "Poetry-Detectives1", "Poetry-Detectives2"),
 ("covers/104-Micro-moves-Battle-of-the-Beaks.png", "sky", "Battle of the Beaks", "Grade 4 | Science", "Battle-of-the-Beaks1", "Battle-of-the-Beaks2"),
 ("covers/102-Micro-moves-Rainfall-Line-Plot.png", "navy", "Rainfall Line Plot", "Grade 5 | Math", "Rainfall-Line-Plot1", "Rainfall-Line-Plot2"),
 ("covers/106-Micro-moves-Comparing-Volumes.png", "sage", "Comparing Volumes", "Grade 5 | Math", "Comparing-Volumes1", "Comparing-Volumes2"),
 ("covers/97-Micro-moves-Rescue-Team.png", "sage", "Rescue Team Evidence", "Grade 6 | Science", "Rescue-Team1", "Rescue-Team2"),
 ("covers/98-Micro-moves-Hammurabi-DBQ.png", "cream", "Hammurabi's Code DBQ", "Grade 7 | Social Studies", "Hammurabi-DBQ1", "Hammurabi-DBQ2"),
 ("covers/99-Micro-moves-Turkey-Heist.png", "navy", "The Great Turkey Heist", "Grade 11 | ELA", "Turkey-Heist1", "Turkey-Heist2"),
 ("covers/100-Micro-moves-Ancient-Greece-WebQuest.png", "orange", "Ancient Greece WebQuest", "Grade 8 | Social Studies", "Ancient-Greece-WebQuest1", "Ancient-Greece-WebQuest2"),
]

def page(tone, title, meta, p1, p2):
    bg, fg, pb, pf, ul, circ = TONES[tone]
    # Grade and subject are big on purpose: that is how people search for an example.
    parts = [m.strip() for m in meta.split("|")]
    grade, subj = (parts if len(parts) == 2 else ("", parts[0]))
    size = 84 if len(title) <= 18 else 76 if len(title) <= 22 else 68
    gs_color = "#8CC3E6" if tone == "navy" else "#0373B8"  # blue text, no box
    return f"""<!doctype html><html><head><style>
@font-face{{font-family:Manrope;src:url('file://{FONT}/Manrope-VariableFont_wght.ttf');font-weight:200 800}}
*{{margin:0;box-sizing:border-box}} body{{width:1600px;height:800px;overflow:hidden;background:{bg};font-family:Manrope;color:{fg};position:relative}}
.txt{{position:absolute;left:90px;top:0;bottom:0;width:720px;display:flex;flex-direction:column;justify-content:center}}
.pill{{align-self:flex-start;background:{pb};color:{pf};font-weight:800;font-size:26px;letter-spacing:.09em;text-transform:uppercase;padding:12px 28px;border-radius:40px}}
.gs{{align-self:flex-start;margin-top:30px;color:{gs_color};display:flex;flex-direction:column;gap:2px}}
.gs .g{{font-size:76px;font-weight:800;line-height:1;letter-spacing:-.01em}}
.gs .s{{font-size:52px;font-weight:700;line-height:1.1;opacity:.92}}
h1{{font-size:{size}px;line-height:1.06;font-weight:800;letter-spacing:-.02em;margin:34px 0 0}}
.circ{{position:absolute;right:-60px;top:50%;transform:translateY(-50%);width:760px;height:760px;border-radius:50%;background:{circ}}}
.pg{{position:absolute;width:400px;height:518px;object-fit:cover;border-radius:10px;box-shadow:0 22px 40px -18px rgba(5,65,91,.55);border:1px solid rgba(5,65,91,.12)}}
.p2{{right:130px;top:150px;transform:rotate(7deg)}} .p1{{right:270px;top:120px;transform:rotate(-5deg)}}
</style></head><body><div class="circ"></div>
<img class="pg p2" src="file://{p2}"><img class="pg p1" src="file://{p1}">
<div class="txt"><div class="pill">Blueprint Micro-moves</div>
<div class="gs"><div class="g">{html.escape(grade)}</div><div class="s">{html.escape(subj)}</div></div>
<h1>{html.escape(title)}</h1></div></body></html>"""

async def main(pages_dir):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1600, "height": 800})
        for out, tone, title, meta, a, c in COVERS:
            tmp = "/tmp/_mm_cover.html"
            open(tmp, "w").write(page(tone, title, meta, f"{pages_dir}/{a}.png", f"{pages_dir}/{c}.png"))
            await pg.goto("file://" + tmp); await pg.wait_for_timeout(200)
            await pg.screenshot(path=os.path.join(ROOT, out)); print("made", out)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
