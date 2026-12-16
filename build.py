#!/usr/bin/env python3
"""Builds the redesigned portfolio ("operations board").

Run:  python build.py   (Windows: py build.py)   -- standard library only.

Inputs : src/pages/*.html   page bodies carried over from the original portfolio, untouched in wording
         (first line holds a <!-- meta {...} --> comment with title and description)
Outputs: *.html in the project root (what GitHub Pages / Cloudflare Pages serve)
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src", "pages")

NAME = "Delfia Putri Yanda"
ROLE = "Supply chain and business operations automation specialist"
EMAIL = "delfiaputri4@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/delfiaayanda"
FONTS = ("https://fonts.googleapis.com/css2?family=Caveat:wght@500;600"
         "&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400"
         "&family=Space+Grotesk:wght@400;500;600;700&display=swap")
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect x='3' y='7' width='26' height='22' fill='%23fff' stroke='%2315140F' stroke-width='2.5'/%3E"
           "%3Ccircle cx='16' cy='7' r='5' fill='%23E8452C'/%3E%3C/svg%3E")

# (href, label, sheet number). Capabilities lives on the home page.
NAV = [("projects.html", "Work", "02"), ("index.html#capabilities", "Capabilities", "01"),
       ("experience.html", "Experience", "03"), ("about.html", "About", "04"),
       ("credentials.html", "Credentials", "05"), ("contact.html", "Contact", "06")]
SHEETS = "06"
e = html.escape


# ----------------------------------------------------------------------------- shell
CALL_ROW = f"""<a href="{LINKEDIN}" rel="me noopener" target="_blank">LinkedIn &#8599;</a>
      <a href="projects.html">Work samples</a>
      <a href="experience.html">Experience</a>
      <a href="credentials.html">Credentials</a>"""


def shell(fname, title, desc, body, current, sheet, nav_items=None, sheet_label=None,
          call_row=CALL_ROW, foot_role=ROLE, brand_sub="Operations board", noindex=False, home="index.html"):
    nav = "".join(
        f'<a href="{h}"' + (' aria-current="page"' if h == current else "") + f">{t}</a>"
        for h, t, *_ in (nav_items or NAV))
    sheet_label = sheet_label or f"Sheet {sheet} of {SHEETS}"
    robots = '\n<meta name="robots" content="noindex">' if noindex else ""
    out = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="{NAME}">{robots}
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="assets/img/excel-dashboard-thumb.jpg">
<meta name="theme-color" content="#F4F0E8">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="assets/css/board.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-row">
    <a class="brand" href="{home}"><span class="brand-name">{NAME}</span><span class="brand-sub"> &mdash; {brand_sub}</span></a>
    <span class="sheet" aria-hidden="true">{sheet_label}</span>
    <nav class="nav" aria-label="Main">{nav}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="call-sheet" id="call-sheet">
  <div class="wrap">
    <p class="kicker light">Call sheet &middot; the quickest way to reach me is email</p>
    <p class="call-mail"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <div class="call-row">
      {call_row}
    </div>
    <p class="call-foot"><span>{NAME}</span><span>{foot_role}</span><span>Employer reports and data files never appear on this site.</span></p>
  </div>
</footer>
<script src="assets/js/board.js" defer></script>
</body>
</html>
"""
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print("wrote", fname)


def fragment(name):
    with open(os.path.join(SRC, name + ".html"), encoding="utf-8") as f:
        first, body = f.read().split("\n", 1)
    meta = json.loads(re.match(r"<!-- meta (.*) -->", first).group(1))
    return meta, body


# ----------------------------------------------------------------------------- project data
# Wording comes from the original project index; only the panel labels are new.
PROJECTS = [
    dict(slug="sap-stock-export-automation", bay="01", bin="A", kind="Work tooling", kclass="work",
         title="SAP stock export automation",
         summary="A Python script that drives SAP GUI to log in, fill a stock report and export it to Excel.",
         note="Sanitised edition. Company names and data replaced. Built with AI assistance.",
         stack="Python · SAP GUI scripting · Windows Credential Manager",
         thumb="flow-sap.svg", w=420, h=444, pos="center top", cats="automation erp"),
    dict(slug="scm-allocation-mail", bay="02", bin="B", kind="Work tooling", kclass="work",
         title="SCM allocation mail extraction",
         summary="A read-only Outlook scanner that turns allocation-request emails into structured, traceable records.",
         note="Sanitised edition. 155 automated tests pass. Built with AI assistance.",
         stack="Python · Outlook (pywin32) · openpyxl · HTML and Excel parsing",
         thumb="flow-mail.svg", w=420, h=444, pos="center top", cats="automation"),
    dict(slug="tableau-export-bot", bay="03", bin="C", kind="Work tooling · scheduled", kclass="work",
         title="Tableau export bot",
         summary="A tool that exports a recurring Tableau return report to a date-stamped Excel file on a schedule, with a documented trail of what worked and what was blocked along the way.",
         note="Runs on a schedule on the work server. 168 automated tests in the published code.",
         stack="Python · Tableau REST API · Playwright · pandas",
         thumb="flow-tableau.svg", w=420, h=444, pos="center top", cats="automation dashboards"),
    dict(slug="inventory-planning", bay="04", bin="D", kind="Demonstration · fictional data", kclass="demo",
         title="Inventory allocation, forecasting and replenishment planning",
         summary="Demand forecasting, inventory health classes, store allocation from a regional warehouse, and supplier purchasing, in one Excel model with a Power BI specification.",
         note="Fictional retailer and data. Not employer work. Workbook downloadable.",
         stack="Excel · Power Query (M) · DAX · Python for independent checks",
         thumb="excel-dashboard-thumb.jpg", w=1205, h=900, pos="left top", cats="planning dashboards"),
    dict(slug="programme-coordination", bay="05", bin="E", kind="Application sample · illustrative", kclass="demo",
         title="Programme coordination: task board, event plan and meeting records",
         summary="A Kanban workflow in Jira, an event plan with stakeholder map and risk table, and a meeting documentation routine that ends in tracked action points.",
         note="Illustrative tasks and dates. Not programme records.",
         stack="Jira Kanban · Google Docs · Excel and Sheets · Outlook and Gmail",
         thumb="jira-board.jpg", w=1037, h=425, pos="left top", cats="operations"),
    dict(slug="cobalt-supply-chain-research", bay="06", bin="F", kind="Research · published 2025", kclass="research",
         title="Child labour in the DRC cobalt supply chain",
         summary="Journal article in Jurnal Pena Wimaya (2025) and a ten-page ESG case brief.",
         note="Published, 2025. Funded by an LPPM student research grant.",
         stack="Global Production Network · UN Global Compact · UNGP · OECD due diligence",
         thumb="pena-wimaya-cover.jpg", w=266, h=441, pos="center 20%", cats="research"),
]
BY_SLUG = {p["slug"]: p for p in PROJECTS}
TILTS = ["-0.7deg", "0.5deg", "-0.3deg", "0.6deg", "-0.5deg", "0.4deg"]
FILTERS = [("all", "All work"), ("automation", "Automation"), ("planning", "Inventory planning"),
           ("dashboards", "Dashboards & reporting"), ("erp", "ERP / SAP"), ("operations", "Operations & coordination"),
           ("research", "Research")]


def panel(p, i, heading="h3"):
    return f"""<article class="panel kind-{p['kclass']}" data-cats="{p['cats']}" style="--tilt:{TILTS[i % len(TILTS)]}">
  <span class="pin l" aria-hidden="true"></span><span class="pin r" aria-hidden="true"></span>
  <div class="panel-head"><span>Bay {p['bay']} / Bin {p['bin']}</span><span class="kind">{e(p['kind'])}</span></div>
  <div class="panel-frame"><img src="assets/img/{p['thumb']}" width="{p['w']}" height="{p['h']}" alt="" style="object-position:{p['pos']}" loading="lazy"></div>
  <div class="panel-body">
    <{heading}><a class="stretch" href="{p['slug']}.html">{e(p['title'])}</a></{heading}>
    <p>{e(p['summary'])}</p>
    <p class="panel-note">{e(p['note'])}</p>
    <p class="hand">stack: {e(p['stack'])}</p>
  </div>
</article>"""


def board(heading="h3"):
    chips = "".join(
        f'<button type="button" class="chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>'
        for k, t in FILTERS)
    panels = "\n".join(panel(p, i, heading) for i, p in enumerate(PROJECTS))
    return f"""<div class="filters" role="group" aria-label="Filter work by skill" hidden>{chips}</div>
<div class="board">
{panels}
</div>
<p class="legend"><span><b>Work tooling</b> built for my job, published as sanitised editions</span><span><b class="dash">Demonstration / sample</b> fictional or illustrative data</span><span><b>Research</b> published academic work</span></p>"""


# ----------------------------------------------------------------------------- capability + deliverable data
def L(href, text):
    ext = href.startswith("http")
    return f'<a href="{href}"' + (' target="_blank" rel="noopener noreferrer"' if ext else "") + f">{text}</a>"


CAPS = [
    ("Supply chain &amp; inventory operations",
     "Nationwide inventory allocation across Erafone and iBox for approximately 128 SKUs at PT Erajaya Swasembada Tbk.: reviewing Blue Yonder recommendations, analysing out-of-stock exposure and Days of Cover. Earlier: inventory reporting across 92+ items, and stock opname reporting.",
     "SAP S/4HANA 1909 · Blue Yonder · Excel · Tableau",
     [L("experience.html", "Experience")]),
    ("Inventory planning &amp; replenishment",
     "Reorder points, safety stock and days of cover; priority-based allocation of warehouse stock to stores; supplier orders raised to MOQ and rounded to case packs.",
     "Excel · Power Query (M)",
     [L("inventory-planning.html#method", "Planning model: method")]),
    ("Data analysis &amp; business reporting",
     "Comparing forecast methods on MAE, RMSE, WAPE and bias; reconciling 20 workbook measures against an independent recomputation; price benchmarks and cash-flow tracking.",
     "Excel · Google Sheets · Python for checks",
     [L("inventory-planning.html#results", "Planning model: results"), L("projects.html#more", "Vendor database, KOALA")]),
    ("Dashboard development &amp; visualisation",
     "An Excel executive dashboard; a Power BI report specification with DAX measures, Power Query scripts and a theme; Tableau reports at work. Power BI at a fundamentals level.",
     "Excel · Power BI · Tableau · DAX",
     [L("inventory-planning.html#results", "Executive dashboard"), L("inventory-planning.html#files", "Power BI files")]),
    ("Workflow &amp; reporting automation",
     "Python tools that export an SAP stock report, turn allocation emails into traceable records, and export a Tableau dashboard. Built with AI tools: I define the business rules and the checks, the AI helps write and troubleshoot the code.",
     "Python · pywin32 · openpyxl · Playwright · pytest",
     [L("sap-stock-export-automation.html", "SAP export"), L("scm-allocation-mail.html", "Mail extraction"), L("tableau-export-bot.html", "Tableau bot")]),
    ("ERP &amp; operational systems",
     "SAP S/4HANA 1909 and Blue Yonder in daily work; SAP GUI scripting, desktop Outlook and the Tableau REST API inside automation tooling.",
     "SAP S/4HANA · Blue Yonder · Outlook · Tableau REST API",
     [L("experience.html", "Current role"), L("sap-stock-export-automation.html", "SAP GUI scripting")]),
    ("Business operations &amp; process improvement",
     "Processing 30–120+ documents a day; preparing 50+ audit documentation sets, including working papers and audit matrices; Kanban task boards, event plans with risk tables, and meeting records that end in tracked actions.",
     "Jira · Google Docs and Sheets · Word, Excel, Outlook · Asana",
     [L("experience.html", "Audit support"), L("programme-coordination.html", "Programme coordination")]),
    ("Supply chain research &amp; responsible sourcing",
     "Published research on child labour in the DRC cobalt supply chain, applying the Global Production Network framework, the UNGP and OECD due diligence guidance.",
     "Qualitative research · ESG frameworks",
     [L("cobalt-supply-chain-research.html", "Cobalt research")]),
]

XLSX = "files/inventory-planning/Inventory_Allocation_Forecasting_Planning.xlsx"
DELIVERABLES = [
    ("Inventory planning workbook",
     "A formula-driven Excel model: demand forecast, stock health classes, store allocation and purchase proposals, with a methodology sheet and a reconciliation sheet.",
     [f'<a href="{XLSX}" download>Download the demo workbook</a> <span class="fsz">XLSX, 4.8 MB</span>', L("inventory-planning.html", "Read the case study")]),
    ("Report export automation",
     "A script that runs the same ERP or BI export every time, with credentials kept out of code, timeouts on every wait and date-stamped output files.",
     [L("sap-stock-export-automation.html", "SAP stock export"), L("tableau-export-bot.html", "Tableau export bot")]),
    ("Email-to-data extraction",
     "Read-only processing of request emails and attachments into one structured, traceable record per line, with valid, partial and invalid kept apart for review.",
     [L("scm-allocation-mail.html", "SCM allocation mail extraction")]),
    ("Dashboard and report specification",
     "Dashboard sheets, DAX measures, Power Query scripts, report page specifications and a theme file that a Power BI report can be built from.",
     [L("files/inventory-planning/Report_Page_Specifications.md", "Page specifications"), L("files/inventory-planning/Measures.dax.txt", "DAX measures"), L("files/inventory-planning/All_Queries.m.txt", "Power Query scripts")]),
    ("Trackers, plans and operational records",
     "Sourcing databases with comparable fields and price benchmarks, Kanban task boards, plans with owners and risk tables, and minutes that end in assigned actions.",
     [L("programme-coordination.html", "Programme coordination"), L("projects.html#more", "Vendor sourcing database")]),
]

NUMBERS = [
    ("3", "Automation tools built with AI assistance", "SAP, Outlook, Tableau"),
    ("155", "Automated tests passing", "Allocation mail extraction"),
    ("20/20", "Workbook measures matching an independent recomputation", "Planning model, fictional data"),
    ("~128", "SKUs in nationwide allocation", "Erafone and iBox, PT Erajaya Swasembada Tbk."),
    ("50+", "Audit documentation sets prepared", "Ministry of Trade of Indonesia"),
    ("3.82", "GPA out of 4.00", "International Relations, UPN “Veteran” Yogyakarta"),
]

ROUTE = [
    ("Jun 2026 – now", "Stock Analyst and Distribution Staff", "PT Erajaya Swasembada Tbk.",
     "Nationwide allocation across Erafone and iBox for ~128 SKUs; Grade A distribution KPIs; SAP S/4HANA, Blue Yonder, Tableau."),
    ("Dec 2025 – May 2026", "Internal Audit, Compliance & Administrative Support", "Ministry of Trade of Indonesia",
     "30–120+ documents a day; 50+ documentation sets including working papers and audit matrices."),
    ("Sep – Nov 2025", "Customer Operations Officer", "Teleperformance Indonesia",
     "60 to 123+ customer inquiries a day with accurate case documentation."),
    ("2023 – 2025", "Inventory reporting, sales administration", "Agoge · MOI Group",
     "Inventory reporting across 92+ items; stock opname reporting."),
]

STAMPS = [
    ("Degree", "B.Soc.Sc. International Relations", "UPN “Veteran” Yogyakarta · GPA 3.82"),
    ("Course · 2026", "Managing Logistics", "LinkedIn Learning"),
    ("Course · 2026", "Agile Project Management", "HP LIFE"),
    ("Apprenticeship · 2026", "Graduate apprenticeship, “Good”", "Ministry of Trade"),
    ("Language · 2025", "English C2 Proficient", "EF SET 73/100"),
    ("Publication · 2025", "Jurnal Pena Wimaya", "Vol. 5 No. 2"),
    ("Grant · 2025", "Student research grant", "LPPM UPN “Veteran” Yogyakarta"),
    ("Course · 2025", "Excel: Solving Error Data", "Jobstreet Career Hub"),
]


def kicker(n, text, light=False):
    return f'<p class="kicker{" light" if light else ""}"><span class="lane">Lane {n}</span> &mdash; {text}</p>'


# ----------------------------------------------------------------------------- pages
def home():
    caps = "".join(
        f"""<li class="cap"><span class="code">Cap. {i:02d}</span>
  <div class="cap-main"><h3>{t}</h3><p>{d}</p></div>
  <div class="cap-tools"><span class="mini">Tools</span>{tools}</div>
  <div class="cap-proof"><span class="mini">Evidence</span>{"".join(f"<span>{x}</span>" for x in ev)}</div></li>"""
        for i, (t, d, tools, ev) in enumerate(CAPS, 1))
    dels = "".join(
        f"""<li><span class="code">Del. {i:02d}</span><div><h3>{t}</h3><p>{d}</p>
  <p class="del-proof"><span class="mini">Real sample</span>{" &middot; ".join(s)}</p></div></li>"""
        for i, (t, d, s) in enumerate(DELIVERABLES, 1))
    nums = "".join(f'<div class="num"><b>{n}</b><span class="num-l">{l}</span><span class="num-s">{s}</span></div>'
                   for n, l, s in NUMBERS)
    route = "".join(f'<li><span class="tc">{w}</span><div><h3>{r}</h3><p class="org">{o}</p><p>{d}</p></div></li>'
                    for w, r, o, d in ROUTE)
    stamps = "".join(f'<li class="stamp"><span class="mini">{k}</span><b>{t}</b><span>{s}</span></li>'
                     for k, t, s in STAMPS)
    body = f"""
<section class="title-card wrap" aria-labelledby="hero-name">
  <div class="tc-text">
    <p class="hand big">title card &mdash;</p>
    <h1 id="hero-name">{NAME}</h1>
    <p class="role">{ROLE}</p>
    <p>I currently work as a Stock Analyst and Distribution Staff at PT Erajaya Swasembada Tbk. My background is in International Relations (GPA 3.82/4.00), and my automation work is done in collaboration with AI tools rather than as a software engineer.</p>
    <div class="journeys">
      <a class="btn" href="#work">See the work samples <span aria-hidden="true">&darr;</span></a>
      <a class="btn ghost" href="experience.html">Hiring? Experience &amp; credentials</a>
      <a class="btn ghost" href="#deliver">Clients: what I can deliver</a>
    </div>
  </div>
  <div class="tc-side">
    <div class="logline"><span class="pin c" aria-hidden="true"></span>
      <p class="mini">Logline</p>
      <p class="logline-text">I work on stock, distribution and reporting: finding where inventory is out of balance, and building repeatable reports so the next decision starts from clean numbers.</p>
    </div>
    <figure class="polaroid"><span class="pin c" aria-hidden="true"></span>
      <img src="assets/img/portrait.jpg" width="427" height="585" alt="Portrait of {NAME}">
    </figure>
  </div>
  <dl class="manifest">
    <div><dt>Now</dt><dd>Stock Analyst &amp; Distribution Staff, PT Erajaya Swasembada Tbk.</dd></div>
    <div><dt>Systems</dt><dd>SAP S/4HANA 1909 · Blue Yonder · Tableau · Excel</dd></div>
    <div><dt>Builds</dt><dd>Python reporting automation (AI-assisted) · Excel planning models</dd></div>
    <div><dt>Contact</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
  </dl>
</section>

<section class="zone dots" id="work" aria-labelledby="work-h">
  <div class="wrap">
    {kicker("01", "Selected work")}
    <div class="zone-head"><h2 id="work-h">Six panels, each labelled for what it is</h2>
    <p>Open a panel for the problem, my part in it, the tools, screenshots and the files. Filter by skill to jump to the evidence.</p></div>
    {board()}
    <p class="after-board"><a href="projects.html">All work, plus older samples: vendor database, business plan, market mapping, policy brief &rarr;</a></p>
  </div>
</section>

<section class="zone ink" id="achievements" aria-labelledby="ach-h">
  <div class="wrap two">
    <div class="two-l">
      {kicker("02", "Achievements", light=True)}
      <h2 id="ach-h" class="big-h">Grand Finalist</h2>
      <p><b>Erajaya Achievement Award 2026, Innovation Project</b></p>
      <p>A national competition open to teams across Erajaya Group. Our team of four reached the grand final with a web app and dashboard that connects SAP S/4HANA and Blue Yonder data, so STO tracking and allocation files no longer depend on manual pulls and hand-built spreadsheets.</p>
      <p>My part, built with AI assistance: the SAP data-pull robot, the Tableau export and the email parsing. I also helped fix the planning dashboard logic.</p>
      <p><a class="btn light" href="credentials.html#awards">All achievements &rarr;</a></p>
    </div>
    <div>
      <div class="nums">
        <div class="num"><b>Top 5</b><span class="num-l">of 197 teams</span><span class="num-s">Grand final, company-wide</span></div>
        <div class="num"><b>30 s</b><span class="num-l">Target file prep</span><span class="num-s">down from about 30 minutes</span></div>
        <div class="num"><b>&lt;2%</b><span class="num-l">Target STO rejections</span><span class="num-s">down from about 25%</span></div>
      </div>
      <p class="fine">Prep time and rejection figures are project targets, not yet measured results. Production data is confidential and is not shown.</p>
    </div>
  </div>
</section>

<section class="zone" id="capabilities" aria-labelledby="cap-h">
  <div class="wrap">
    {kicker("03", "Capabilities")}
    <div class="zone-head"><h2 id="cap-h">What I can do, and where it shows</h2>
    <p>Every capability links to the project or role that demonstrates it. Nothing here is listed without evidence on this site.</p></div>
    <ol class="caps">{caps}</ol>
  </div>
</section>

<section class="zone ink" aria-labelledby="num-h">
  <div class="wrap">
    {kicker("04", "Roll camera", light=True)}
    <h2 id="num-h" class="big-h">The numbers so far</h2>
    <div class="nums">{nums}</div>
    <p class="fine">Planning-model figures describe fictional data and show that the logic works, not how a real network behaves.</p>
  </div>
</section>

<section class="zone" id="deliver" aria-labelledby="del-h">
  <div class="wrap two">
    <div class="two-l">
      {kicker("05", "For clients and teams")}
      <h2 id="del-h" class="big-h">What I can deliver</h2>
      <p>Each deliverable below links to a real sample you can open or download. If one of these looks like your problem, email me and describe the report, the system and how often it runs.</p>
      <p><a class="btn" href="mailto:{EMAIL}">Email {EMAIL}</a></p>
      <p class="hand">no employer data files, ever &rarr;</p>
    </div>
    <ol class="shotlist">{dels}</ol>
  </div>
</section>

<section class="zone ink" aria-labelledby="route-h">
  <div class="wrap two">
    <div class="two-l">
      {kicker("06", "Route history", light=True)}
      <h2 id="route-h" class="big-h">Experience</h2>
      <p>From customer operations to internal oversight to stock analysis, with inventory reporting roles before that.</p>
      <p><a class="btn light" href="experience.html">Full experience &amp; leadership &rarr;</a></p>
    </div>
    <ol class="route">{route}</ol>
  </div>
</section>

<section class="zone" aria-labelledby="cred-h">
  <div class="wrap">
    {kicker("07", "Inspection stamps")}
    <div class="zone-head"><h2 id="cred-h">Education &amp; credentials</h2>
    <p>Certificates with verification links and the documents behind them are on the <a href="credentials.html">credentials page</a>.</p></div>
    <ul class="stamps">{stamps}</ul>
  </div>
</section>
"""
    shell("index.html", f"{NAME} | Supply chain and business operations automation",
          "Portfolio of Delfia Putri Yanda: inventory planning, stock reporting, and AI-assisted workflow automation for supply chain operations.",
          body, "index.html", "01")


def contact():
    meta, _ = fragment("contact")  # keeps the original title and description
    body = f"""
<div class="wrap">
<div class="proj-head"><p class="hand big">call sheet &mdash;</p><h1>Contact</h1>
<p class="lede">The quickest way to reach me is email. I am glad to talk about stock analysis, reporting automation or supply chain research.</p></div>
<div class="contact-cards">
  <a class="ccard" href="mailto:{EMAIL}"><span class="mini">Email</span><b>{EMAIL}</b><span class="hand">best for project briefs &rarr;</span></a>
  <a class="ccard" href="{LINKEDIN}" rel="me noopener" target="_blank"><span class="mini">LinkedIn</span><b>linkedin.com/in/delfiaayanda</b><span class="hand">career history &amp; posts &rarr;</span></a>
</div>
<div class="contact-help">
  <div><p class="mini">Recruiters</p><p>Start with <a href="experience.html">experience</a>, <a href="credentials.html">credentials</a> and the <a href="projects.html">work samples</a>.</p></div>
  <div><p class="mini">Clients</p><p>See <a href="index.html#deliver">what I can deliver</a>, each with a real sample, then email me the report, the system and how often it runs.</p></div>
</div>
</div>
"""
    shell("contact.html", meta["title"], meta["description"], body, "contact.html", "06")


# ----------------------------------------------------------------------------- VA landing page
# Hidden page for virtual assistant applications: not in NAV, not linked from any other page,
# marked noindex. Same facts as the rest of the site, told in a client's language.
UPWORK = "https://www.upwork.com/freelancers/~01004626b9964dbb62"
VA_NAV = [("#services", "Services"), ("#samples", "Samples"), ("#tools", "Tools"), ("#hire", "Hire me")]
VA_SERVICES = [
    ("Admin &amp; document handling",
     "Filing, checking and preparing documents at volume: 30–120+ documents a day during my Ministry of Trade apprenticeship, 50+ documentation sets including working papers, and 200+ letters and MoUs drafted as secretary of a university study club.",
     [L("experience.html", "Experience")]),
    ("Email, inbox &amp; customer communication",
     "Handled 60 to 123+ customer inquiries a day at Teleperformance while keeping case records accurate. I also built a tool that turns request emails into a clean, traceable list.",
     [L("experience.html", "Customer operations"), L("scm-allocation-mail.html", "Email-to-list tool")]),
    ("Spreadsheets, data entry &amp; reporting",
     "Clean trackers and reports in Excel and Google Sheets: sourcing databases with price comparisons, inventory reports, and dashboards that summarise the numbers on one page.",
     [L("projects.html#more", "Vendor database"), L("inventory-planning.html", "Excel model")]),
    ("Project coordination &amp; meeting notes",
     "Task boards, plans with owners and deadlines, and meeting notes that end in assigned action points. Directed 31 projects as chairperson of a student representative council.",
     [L("programme-coordination.html", "Coordination sample")]),
    ("Research &amp; written briefs",
     "Desk research written up as clear briefs: a published journal article, an ESG case brief, a policy brief and a market mapping.",
     [L("cobalt-supply-chain-research.html", "Research"), L("projects.html#more", "Briefs")]),
    ("Automating repeat tasks",
     "If a weekly report is always built the same way, I can often make it run by itself. I build these small automations with AI tools, as I have done with stock and dashboard reports at work.",
     [L("sap-stock-export-automation.html", "Report automation"), L("tableau-export-bot.html", "Scheduled export")]),
]
VA_SAMPLES = [
    ("Coordination pack",
     "A Kanban task board, an event plan with a stakeholder map and risk table, and a meeting-notes routine that ends in tracked actions.",
     [L("programme-coordination.html", "Open the sample")]),
    ("Spreadsheet model with dashboard",
     "A formula-driven Excel workbook with a one-page dashboard, a method sheet and a check sheet. Fictional data.",
     [L("inventory-planning.html", "Read the case study"), f'<a href="{XLSX}" download>Download the workbook</a>']),
    ("Email requests to a tracker",
     "Request emails and attachments turned into one row per item, with complete, partial and invalid requests kept apart for review.",
     [L("scm-allocation-mail.html", "Open the sample")]),
    ("Vendor sourcing database and briefs",
     "A sourcing database with comparable fields and price benchmarks, plus written briefs and plans.",
     [L("projects.html#more", "Open the samples")]),
]
VA_TOOLS = ("Google Docs, Sheets, Slides and Drive · Gmail and Outlook · Word and Excel · Teams and Zoom · "
            "Jira, Asana and Notion · Canva · Power BI (fundamentals) and Tableau · Python automation, built with AI tools")


def va():
    services = "".join(
        f"""<li class="cap"><span class="code">Svc. {i:02d}</span>
  <div class="cap-main"><h3>{t}</h3><p>{d}</p></div>
  <div class="cap-proof"><span class="mini">Evidence</span>{"".join(f"<span>{x}</span>" for x in ev)}</div></li>"""
        for i, (t, d, ev) in enumerate(VA_SERVICES, 1))
    samples = "".join(
        f"""<li><span class="code">No. {i:02d}</span><div><h3>{t}</h3><p>{d}</p>
  <p class="del-proof"><span class="mini">Sample</span>{" &middot; ".join(s)}</p></div></li>"""
        for i, (t, d, s) in enumerate(VA_SAMPLES, 1))
    body = f"""
<section class="title-card wrap" aria-labelledby="hero-name">
  <div class="tc-text">
    <p class="hand big">virtual assistant &mdash;</p>
    <h1 id="hero-name">{NAME}</h1>
    <p class="role">Virtual assistant: admin, documents, spreadsheets and research</p>
    <p>Organised, detail-focused support for founders and small teams. My background is document-heavy admin, customer operations and stock reporting, and I can automate the tasks you repeat every week.</p>
    <div class="journeys">
      <a class="btn" href="#services">What I can help with <span aria-hidden="true">&darr;</span></a>
      <a class="btn ghost" href="#hire">Hire me</a>
    </div>
  </div>
  <div class="tc-side">
    <div class="logline"><span class="pin c" aria-hidden="true"></span>
      <p class="mini">In short</p>
      <p class="logline-text">You hand over the admin, the inbox and the spreadsheets. I keep them accurate, documented and on time.</p>
    </div>
    <figure class="polaroid"><span class="pin c" aria-hidden="true"></span>
      <img src="assets/img/portrait.jpg" width="427" height="585" alt="Portrait of {NAME}">
    </figure>
  </div>
  <dl class="manifest">
    <div><dt>Languages</dt><dd>English (EF SET C2 Proficient) · Indonesian (native)</dd></div>
    <div><dt>Based in</dt><dd>Indonesia · GMT+7</dd></div>
    <div><dt>Education</dt><dd>B.Soc.Sc. International Relations · GPA 3.82/4.00</dd></div>
    <div><dt>Contact</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
  </dl>
</section>

<section class="zone" id="services" aria-labelledby="svc-h">
  <div class="wrap">
    {kicker("01", "Services")}
    <div class="zone-head"><h2 id="svc-h">What I can take off your plate</h2>
    <p>Each service links to the role or sample that shows it.</p></div>
    <ol class="caps">{services}</ol>
  </div>
</section>

<section class="zone ink" aria-labelledby="vnum-h">
  <div class="wrap">
    {kicker("02", "Track record", light=True)}
    <h2 id="vnum-h" class="big-h">Volume I have handled</h2>
    <div class="nums">
      <div class="num"><b>30–120+</b><span class="num-l">Documents a day</span><span class="num-s">Ministry of Trade of Indonesia</span></div>
      <div class="num"><b>60–123+</b><span class="num-l">Customer inquiries a day</span><span class="num-s">Teleperformance Indonesia</span></div>
      <div class="num"><b>200+</b><span class="num-l">Letters and MoUs drafted</span><span class="num-s">Secretary, university study club</span></div>
      <div class="num"><b>589+</b><span class="num-l">Official documents reviewed</span><span class="num-s">Chairperson, student council</span></div>
      <div class="num"><b>50+</b><span class="num-l">Documentation sets prepared</span><span class="num-s">Ministry of Trade of Indonesia</span></div>
      <div class="num"><b>3</b><span class="num-l">Report automations built</span><span class="num-s">With AI assistance, at work</span></div>
    </div>
  </div>
</section>

<section class="zone" id="samples" aria-labelledby="smp-h">
  <div class="wrap two">
    <div class="two-l">
      {kicker("03", "Work samples")}
      <h2 id="smp-h" class="big-h">See how I work</h2>
      <p>Samples use fictional or sanitised data. Employer reports and data files are never shared.</p>
    </div>
    <ol class="shotlist">{samples}</ol>
  </div>
</section>

<section class="zone ink" id="tools" aria-labelledby="tools-h">
  <div class="wrap">
    {kicker("04", "Tools", light=True)}
    <h2 id="tools-h" class="big-h">Tools I use</h2>
    <p class="lede">{VA_TOOLS}</p>
  </div>
</section>

<section class="zone" id="hire" aria-labelledby="hire-h">
  <div class="wrap">
    {kicker("05", "Hire me")}
    <div class="zone-head"><h2 id="hire-h">Two ways to work together</h2>
    <p>Email me what you need help with, how many hours a week, and your time zone.</p></div>
    <div class="contact-cards">
      <a class="ccard" href="mailto:{EMAIL}"><span class="mini">Email</span><b>{EMAIL}</b><span class="hand">direct, fastest &rarr;</span></a>
      <a class="ccard" href="{UPWORK}" rel="noopener" target="_blank"><span class="mini">Upwork</span><b>Hire through Upwork</b><span class="hand">if you prefer contracts and payments there &rarr;</span></a>
    </div>
    <p class="after-board"><a href="index.html">Full portfolio &rarr;</a></p>
  </div>
</section>
"""
    call_row = f"""<a href="{UPWORK}" rel="noopener" target="_blank">Upwork &#8599;</a>
      <a href="{LINKEDIN}" rel="me noopener" target="_blank">LinkedIn &#8599;</a>
      <a href="#samples">Work samples</a>
      <a href="index.html">Full portfolio</a>"""
    shell("va.html", f"{NAME} | Virtual assistant",
          "Virtual assistant support from Delfia Putri Yanda: admin and documents, inbox and customer communication, spreadsheets, coordination, research and task automation.",
          body, "", "", nav_items=VA_NAV, sheet_label="Remote · GMT+7", call_row=call_row,
          foot_role="Virtual assistant: admin, documents, spreadsheets and research",
          brand_sub="Virtual assistant", noindex=True, home="va.html")


SIMPLE = [("about", "04"), ("experience", "03"), ("credentials", "05")]


def simple_pages():
    for name, sheet in SIMPLE:
        meta, body = fragment(name)
        shell(f"{name}.html", meta["title"], meta["description"], body, f"{name}.html", sheet)


def projects():
    meta, body = fragment("projects")
    body = body.replace("{{PROJECT_BOARD}}", board())
    body = body.replace('<section><div class="grid">\n  <div class="sec-head"><h2>More work samples',
                        '<section id="more"><div class="grid">\n  <div class="sec-head"><h2>More work samples', 1)
    body = body.replace('<section><div class="grid">\n  <div class="sec-head"><h2>Case studies',
                        '<section id="case-studies" class="wide-board"><div class="grid">\n  <div class="sec-head"><h2>Case studies', 1)
    assert 'id="more"' in body and 'class="board"' in body, "projects fragment changed shape"
    shell("projects.html", meta["title"], meta["description"], body, "projects.html", "02")


def details():
    for p in PROJECTS:
        meta, body = fragment(p["slug"])
        crumb = (f'<div class="wrap crumb"><a href="projects.html">&larr; All work</a>'
                 f'<span>Bay {p["bay"]} / Bin {p["bin"]}</span><span class="kind">{e(p["kind"])}</span></div>')
        shell(f'{p["slug"]}.html', meta["title"], meta["description"], crumb + body, "projects.html", f'02.{p["bin"]}')


if __name__ == "__main__":
    home(); projects(); details(); simple_pages(); contact(); va()
