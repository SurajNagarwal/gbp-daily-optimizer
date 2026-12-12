import os, re, subprocess

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "pdf")
os.makedirs(OUT, exist_ok=True)

CSS = """
@page { size: A4; margin: 16mm 16mm 18mm 16mm; }
* { box-sizing: border-box; }
body { font-family: 'Inter','Segoe UI',Arial,sans-serif; color:#1f2430; font-size:10.5pt; line-height:1.5; margin:0; }
.brand { display:flex; justify-content:space-between; align-items:center; border-bottom:3px solid #0b5cff; padding-bottom:8px; margin-bottom:18px; }
.brand .name { font-weight:700; font-size:11pt; color:#0b1b3f; }
.brand .tag { font-size:8.5pt; color:#5b6475; }
h1 { font-size:21pt; line-height:1.2; color:#0b1b3f; margin:0 0 6px; }
h1 + p i { color:#4a5468; font-size:11.5pt; }
h2 { font-size:13pt; color:#0b5cff; margin:20px 0 6px; padding-bottom:3px; border-bottom:1px solid #e3e8f2; page-break-after:avoid; }
p { margin:4px 0 8px; }
p b:first-child { color:#0b1b3f; }
table { width:100%; border-collapse:collapse !important; margin:6px 0 10px; font-size:9.8pt; page-break-inside:auto; }
tr { page-break-inside:avoid; }
th, td { border:1px solid #dfe5ef !important; padding:6px 8px !important; text-align:left; vertical-align:top; }
th { background:#0b1b3f; color:#fff; font-weight:600; }
tr:nth-child(even) td { background:#f6f8fc; }
td:first-child { font-weight:600; width:32%; }
ul, ol { margin:4px 0 8px 18px; padding:0; }
li { margin:2px 0; }
.price { background:#eef4ff; border-left:4px solid #0b5cff; padding:8px 12px; margin:10px 0 4px; font-size:12pt; }
.contact { margin-top:18px; background:#0b1b3f; color:#fff; padding:12px 14px; border-radius:6px; font-size:9.5pt; }
.contact b { color:#fff; }
"""

HEAD = ("<div class='brand'><div><div class='name'>AI &amp; Digital Marketing Agency by Suraj Nagarwal</div>"
        "<div class='tag'>Elite Conversion packages for local businesses in Delhi NCR</div></div>"
        "<div class='tag'>Rohini Sector 21, New Delhi</div></div>")

NAMES = {
    "00": "00 Packages and Price List",
    "01": "01 Local Visibility Package",
    "02": "02 Social Growth Package",
    "03": "03 Lead Engine Package",
    "04": "04 Elite Conversion Package",
    "05": "05 Custom and Enterprise Plans",
}

for k, name in NAMES.items():
    html = open(os.path.join(D, f"{k}.html"), encoding="utf-8").read()
    # style hooks
    html = re.sub(r"<p><b>Investment: (.*?)</b></p>", r"<div class='price'><b>Investment:</b> \1</div>", html)
    html = html.replace("<p><b>AI &amp; Digital Marketing Agency by Suraj Nagarwal</b><br>",
                        "<div class='contact'><b>AI &amp; Digital Marketing Agency by Suraj Nagarwal</b><br>")
    html = re.sub(r"(support@surajnagarwal.com &nbsp;\|&nbsp; www.surajnagarwal.com)</p>", r"\1</div>", html)
    # first table row -> header cells
    html = re.sub(r"<table([^>]*)><tr>((?:<td>.*?</td>)+)</tr>",
                  lambda m: f"<table{m.group(1)}><tr>" + m.group(2).replace("<td>", "<th>").replace("</td>", "</th>") + "</tr>",
                  html)
    html = html.replace("<html><body>", f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{HEAD}")
    src = os.path.join(OUT, f"{k}.styled.html")
    open(src, "w", encoding="utf-8").write(html)
    pdf = os.path.join(OUT, f"{name}.pdf")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--no-pdf-header-footer", f"--print-to-pdf={pdf}", "file://" + src],
                   check=True, capture_output=True, timeout=120)
    print(pdf, os.path.getsize(pdf))
