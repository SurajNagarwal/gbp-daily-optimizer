"""Internal delivery SOPs (not for clients). Builds styled HTML + PDF per package."""
import os, subprocess, hashlib, json

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "sop")
os.makedirs(OUT, exist_ok=True)

CSS = """
@page { size: A4; margin: 15mm 15mm 17mm 15mm; }
body { font-family: 'Inter','Segoe UI',Arial,sans-serif; color:#1f2430; font-size:10pt; line-height:1.48; margin:0; }
.brand { display:flex; justify-content:space-between; border-bottom:3px solid #e8590c; padding-bottom:7px; margin-bottom:14px; font-size:8.5pt; color:#5b6475; }
.brand b { color:#0b1b3f; font-size:10.5pt; }
.internal { background:#fff4e6; border-left:4px solid #e8590c; padding:6px 10px; font-size:9pt; margin-bottom:12px; }
h1 { font-size:19pt; color:#0b1b3f; margin:0 0 4px; line-height:1.2; }
h2 { font-size:12.5pt; color:#e8590c; margin:18px 0 6px; border-bottom:1px solid #f0e2d6; padding-bottom:3px; page-break-after:avoid; }
h3 { font-size:10.5pt; color:#0b1b3f; margin:12px 0 4px; page-break-after:avoid; }
table { width:100%; border-collapse:collapse; margin:6px 0 10px; font-size:9.3pt; }
tr { page-break-inside:avoid; }
th, td { border:1px solid #e3e3e3; padding:5px 7px; text-align:left; vertical-align:top; }
th { background:#0b1b3f; color:#fff; }
tr:nth-child(even) td { background:#fafafa; }
ul, ol { margin:3px 0 8px 18px; padding:0; } li { margin:2px 0; }
.box { border:1px dashed #b8c2d6; background:#f7f9fc; padding:8px 10px; margin:6px 0 10px; white-space:pre-wrap; font-size:9.3pt; }
.check li { list-style:none; margin-left:-14px; } .check li:before { content:'☐  '; }
"""

def T(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><tr>{h}</tr>{b}</table>"

def OL(items): return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"
def UL(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def CHECK(items): return "<ul class='check'>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def BOX(t): return f"<div class='box'>{t}</div>"

def page(title, subtitle, body):
    return f"""<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
<div class='brand'><div><b>AI &amp; Digital Marketing Agency by Suraj Nagarwal</b><br>Internal delivery manual</div><div>Version 1 - 12 Dec 2026</div></div>
<div class='internal'><b>Internal use only.</b> Do not send this document to clients. Client-facing details are in the package PDFs.</div>
<h1>{title}</h1><p><i>{subtitle}</i></p>{body}</body></html>"""

# ---------- shared pieces ----------
RULES = UL([
 "Never ask a client for a password. Always get <b>Manager / Partner access</b> (Google profile: People and access; Meta: Business Settings &gt; Partners).",
 "Nothing goes public or spends money without approval: posts are approved by the client (or by Suraj on the client's behalf if the client agreed in writing); ad budgets are approved by the client.",
 "Never write, buy, swap or reward reviews. Only ask real customers.",
 "Never change a client's business name, address, phone or primary category on Google without written OK from the client.",
 "Never promise a ranking position. Promise deliverables and honest reports.",
 "Log every piece of work in the client tracker the same day.",
])

REVIEW_MSG = ("Hi {first name}, thank you for choosing {business}! 😊\n"
 "If you were happy with {service}, could you share a quick Google review? It really helps local customers find us.\n"
 "👉 {review link}\n"
 "It takes less than a minute. Thank you!")

ONBOARD_MSG = ("Welcome to AI & Digital Marketing Agency by Suraj Nagarwal! 🎉\n"
 "To start this week, please send:\n"
 "1. Manager access to your Google Business Profile → add {our email} (we'll guide you on a 2-min call)\n"
 "2. Logo, brand colours and 10 real photos (shop, team, work)\n"
 "3. Your top 3 services and current offers\n"
 "4. Your top 3 competitors (if you know them)\n"
 "We'll share your audit and 30-day plan within 3 working days.")

# ---------- 00 master ----------
MASTER = page("Agency Operations Manual", "How a client moves from first contact to renewal, and who does what.",
 "<h2>1. The client journey</h2>" + T(["Stage", "What happens", "Owner", "Time"], [
  ("1. Lead", "Business enquires via Google profile, WhatsApp, referral or the 5-Day Challenge", "Suraj", "Same day reply"),
  ("2. Free audit", "Run the Local Visibility Audit (section 3) and send a 1-page summary", "Agent + Suraj review", "48 hours"),
  ("3. Sales call", "20 min: show audit, recommend ONE package, send package PDF", "Suraj", "Day 3-5"),
  ("4. Close", "Send invoice (first month in advance), agreement and onboarding message", "Suraj", "Same day"),
  ("5. Onboarding", "Collect access + assets using the onboarding checklist (section 4)", "Agent", "Week 1"),
  ("6. Delivery", "Follow the package SOP week by week", "Agent, Suraj approves", "Monthly"),
  ("7. Reporting", "Monthly report + next month plan (section 6)", "Agent drafts, Suraj sends", "1st-3rd of month"),
  ("8. Renewal / upsell", "At month 3: review results, propose renewal or next package", "Suraj", "Month 3"),
 ]) +
 "<h2>2. Golden rules (every package)</h2>" + RULES +
 "<h2>3. Free Local Visibility Audit (lead magnet)</h2>" + OL([
  "Search the client's business on Google Maps. Note: name, primary category, rating, review count, last review date, photos count, last post date, phone shown (yes/no), website link (yes/no).",
  "Search 3 phrases customers use (e.g. 'salon in Rohini', 'best salon near me' from the client's area). Note the client's position and the top 3 competitors with their review counts.",
  "Open the client's Instagram: followers, last post date, posts in last 30 days, bio has contact (yes/no).",
  "Write 5 quick fixes in plain language (e.g. 'Add your phone number', 'Only 12 reviews vs competitor 180').",
  "Recommend ONE package and the price. Send as a 1-page PDF or WhatsApp message.",
 ]) +
 "<h2>4. Onboarding checklist (all packages)</h2>" + CHECK([
  "Invoice paid (first month) and agreement signed",
  "Client added to the tracker sheet (name, package, start date, renewal date, contacts)",
  "Google Business Profile: Manager access accepted",
  "Meta Business: Partner access to Page, Instagram and (if ads) ad account",
  "Logo, brand colours, 10+ real photos, services and prices, offers received",
  "Competitors noted; baseline audit numbers saved (rank, reviews, followers)",
  "WhatsApp group created: client + Suraj; welcome message sent",
 ]) + "<h3>Onboarding WhatsApp message</h3>" + BOX(ONBOARD_MSG) +
 "<h2>5. Tools we use</h2>" + T(["Job", "Tool"], [
  ("Google profile edits, posts, review replies", "Google Business Profile (business.google.com) - Manager access"),
  ("Post design", "Canva or Claude Design"), ("Scheduling Instagram / Facebook", "Buffer or Meta Business Suite"),
  ("Ads", "Meta Ads Manager"), ("Websites / landing pages", "FlexiFunnels, WordPress or Claude artifacts"),
  ("Reports and tracker", "Google Sheets + Google Docs (shared folder per client)"),
  ("Daily Google profile routine", "gbp-daily-optimizer skill (GitHub: SurajNagarwal/gbp-daily-optimizer)"),
 ]) +
 "<h2>6. Monthly report template</h2>" + OL([
  "Headline: 1 sentence on the main result (e.g. 'Calls from Google up from 18 to 31').",
  "Numbers table: this month vs last month (calls, direction requests, website clicks, Maps rank for 5 searches, reviews, followers, leads, cost per lead).",
  "What we did (bullet list of deliverables).",
  "What we'll do next month (3 bullets).",
  "What we need from you (photos, reviews to request, offer approvals).",
 ]) +
 "<h2>7. Client folder structure (Google Drive)</h2>" + BOX("Clients/\n  <Client name>/\n    01 Access and details\n    02 Brand assets (logo, photos)\n    03 Content (posts, reels, captions)\n    04 Ads (creatives, reports)\n    05 Reports (YYYY-MM)\n    06 Invoices and agreement"))

# ---------- 01 ----------
S01 = page("SOP - Local Visibility Package (Rs 7,999/month)", "Google Business Profile optimisation and local SEO. Goal: more calls and direction requests from Google Maps.",
 "<h2>Week 1 - Setup (one time)</h2>" + T(["Step", "Exactly what to do", "Done when"], [
  ("1. Baseline", "Screenshot the profile. Record rank for 10 searches at 5 points around the business. Save in tracker.", "Baseline saved"),
  ("2. Name check", "Name must match the real signboard. If keywords were added that are not on the signboard, tell the client (don't change it without OK).", "Checked"),
  ("3. Categories", "Primary = what most customers search (e.g. 'Hair salon'). Add 3-8 relevant secondary categories. Copy what top competitors use if relevant.", "Saved"),
  ("4. Description", "750 characters max: what you do, for whom, area names, 1 proof point. No phone/URLs, no ALL CAPS.", "Saved"),
  ("5. Services", "Add every service with a 300-character description using words customers search + area name.", "All services filled"),
  ("6. Contact", "Phone, WhatsApp chat link, website, booking link, hours (incl. special hours for holidays).", "All filled"),
  ("7. Photos", "Upload logo, cover, 10+ real photos: exterior with signboard, interior, team, work. No stock images.", "10+ photos"),
  ("8. Review system", "Create the review link ('Ask for reviews'), make a QR code, send the WhatsApp template below to the client.", "Client has link + QR"),
  ("9. Q&amp;A", "Add 5 common questions and answers (price range, timings, parking, appointment, payment).", "5 Q&amp;A live"),
  ("10. Citations", "Create/update 10 listings with the SAME name, address, phone: Justdial, Sulekha, IndiaMART, Bing Places, Apple Business Connect, Facebook page, Instagram bio, Yellow Pages India, AskLaila, Clutch (if agency).", "10 listings logged"),
 ]) +
 "<h2>Every week</h2>" + CHECK([
  "2 Google posts (Mon + Thu): 1 tip/offer + 1 work/result. 150-300 words, area name once, button = Call or WhatsApp.",
  "Reply to every new review within 48 hours (thank by name, mention service and area). Reviews of 3★ or less: draft reply and send to Suraj first.",
  "Answer any new questions.",
  "Check for 'Google updates' or rejected edits; fix or report.",
 ]) +
 "<h2>Every month</h2>" + CHECK([
  "Upload 5+ new real photos from the client.",
  "Remind client to send the review link to 10+ happy customers (target 4-6 new reviews).",
  "Rank check: 10 searches, 5 points. Record in tracker.",
  "Performance: calls, directions, website clicks from the profile (Performance tab).",
  "Monthly report (Operations Manual section 6).",
 ]) +
 "<h3>Review request message (client sends to customers)</h3>" + BOX(REVIEW_MSG) +
 "<h2>Quality check before ending the month</h2>" + CHECK(["8 posts published", "All reviews replied", "No rejected/pending edits left unexplained", "Report sent by the 3rd"]) +
 "<h2>Common problems</h2>" + T(["Problem", "Fix"], [
  ("Edit 'Not approved'", "Don't resubmit repeatedly. Check name/address/phone match signboard and other listings, then use the Business Profile edit appeal form once."),
  ("Profile suspended", "Stop all edits. Collect proof (signboard photo, GST/utility bill), submit reinstatement request."),
  ("Post rejected", "Remove phone numbers, URLs and claims from the text; repost."),
 ]))

# ---------- 02 ----------
S02 = page("SOP - Social Growth Package (Rs 14,999/month)", "Instagram + Facebook. Goal: a consistent, professional page that brings DMs and enquiries.",
 "<h2>Week 1 - Setup</h2>" + OL([
  "Get Partner access to Facebook Page + Instagram via Meta Business Suite.",
  "Audit: last 12 posts, best-performing post, bio, highlights, link. Note 3 competitors.",
  "Fix profile: bio (what, where, offer, CTA), contact buttons, link (WhatsApp or landing page), 4 highlights (Services, Results, Reviews, Location).",
  "Build brand kit: logo, 2-3 colours, 2 fonts, 3 post templates (tip, offer, testimonial).",
  "Make the content calendar for the month and get client approval.",
 ]) +
 "<h2>Monthly content mix (12 posts + 4 reels)</h2>" + T(["Type", "How many", "Example"], [
  ("Educational tip / carousel", "4", "'3 signs your skin needs a facial' (salon)"),
  ("Offer / service spotlight", "3", "'Bridal package - book before 15th'"),
  ("Proof: testimonial / before-after", "3", "Customer quote + photo (with permission)"),
  ("Behind the scenes / team", "2", "Staff intro, workspace"),
  ("Reels", "4", "From client's phone clips: process, transformation, FAQ answered"),
 ]) +
 "<h2>Weekly routine</h2>" + CHECK([
  "Monday: collect 2-3 clips/photos from client on WhatsApp.",
  "Tuesday: design posts, edit reels, write captions (hook line, value, CTA, 5-10 local hashtags).",
  "Wednesday: send for approval (one message with all previews).",
  "Thursday: schedule in Buffer/Meta Business Suite at best times (usually 11am-1pm, 7-9pm).",
  "Daily (10 min): reply to comments and DMs within 24h or forward leads to client.",
  "4 Google posts a month reusing the best content.",
 ]) +
 "<h2>Caption formula</h2>" + BOX("Line 1: Hook (question or bold claim)\nLines 2-4: Value / story / details\nLine 5: CTA - 'DM \"BOOK\" to get a slot' or 'Tap the WhatsApp link in bio'\nHashtags: 3 local (#RohiniSalon #DelhiBeauty) + 3 niche + 2 brand") +
 "<h2>Monthly report</h2>" + UL(["Reach, profile visits, followers gained, link clicks, DMs/enquiries.", "Top 3 posts and why they worked.", "Next month's plan."]) +
 "<h2>Quality check</h2>" + CHECK(["12 posts + 4 reels live", "No spelling mistakes, logo on every design", "All DMs answered", "Report sent by the 3rd"]))

# ---------- 03 ----------
S03 = page("SOP - Lead Engine Package (Rs 27,999/month + ad spend)", "Social Growth + Google profile + Meta ads. Goal: steady weekly leads at a known cost per lead.",
 "<h2>Week 1 - Ads setup</h2>" + OL([
  "Get Partner access to the client's Meta Business: Page, Instagram, ad account. Client keeps billing on their own card.",
  "Confirm pixel / dataset on the website (if any) and WhatsApp Business number.",
  "Agree the offer (free consultation, first-visit price, package). One clear offer per campaign.",
  "Agree monthly ad budget (minimum Rs 15,000) and target: e.g. 60 leads at under Rs 250.",
  "Create audience: location radius 3-8 km around the business, age/gender as relevant, broad interests.",
 ]) +
 "<h2>Campaign structure</h2>" + T(["Campaign", "Objective", "Setup"], [
  ("1. Leads", "Leads (Instant Form) or Messages (Click-to-WhatsApp)", "1 ad set, Advantage+ placements, 3-4 creatives (2 images, 2 reels)"),
  ("2. Retargeting (optional)", "Messages / Leads", "People who engaged with Page/IG or watched 50% of reels in 30 days"),
 ]) +
 "<h2>Lead form questions</h2>" + UL(["Full name", "Phone (pre-filled)", "Area / locality", "Which service are you interested in? (options)", "Preferred time to call"]) +
 "<h2>Weekly optimisation (every Monday, 30 min)</h2>" + CHECK([
  "Check cost per lead (CPL) per ad. Turn off ads with CPL 50%+ above average after Rs 1,000 spend.",
  "Add 1 new creative to test each week.",
  "Ask client how many leads were good (called back, booked). Note lead quality.",
  "Budget: increase by max 20% at a time on campaigns hitting target.",
  "Send short WhatsApp update: spend, leads, CPL, what changed.",
 ]) +
 "<h2>Lead follow-up script for the client</h2>" + BOX("Call within 15 minutes:\n'Hi {name}, this is {business}. You asked about {service} on Instagram/Facebook. Is now a good time for 2 minutes?'\nIf no answer: WhatsApp the same message + offer details + booking link.") +
 "<h2>Plus every month</h2>" + UL(["All Social Growth deliverables (16 posts + 6 reels).", "All Local Visibility deliverables."]) +
 "<h2>Monthly report</h2>" + UL(["Spend, leads, CPL, best ad, lead quality notes, bookings reported by client.", "Next month: offer, creatives, budget recommendation."]) +
 "<h2>Quality check</h2>" + CHECK(["Ads ran all month without disapproval", "Every lead delivered to client within 1 hour", "Weekly updates sent", "Report sent by the 3rd"]))

# ---------- 04 ----------
S04 = page("SOP - Elite Conversion Package (Rs 49,000/month + ad spend)", "Everything in Lead Engine + landing page + WhatsApp follow-up + retargeting + strategy call.",
 "<h2>Weeks 1-3 - Build the system</h2>" + T(["Week", "Build", "Done when"], [
  ("1", "Growth audit; choose 1 main offer; map funnel: Ad → Landing page → Form/WhatsApp → Follow-up → Booking", "Funnel map approved"),
  ("2", "Landing page: headline, offer, 3 benefits, proof (reviews/photos), FAQ, form + WhatsApp button, mobile-first", "Page live and tested on phone"),
  ("2", "WhatsApp Business: greeting message, quick replies, labels (New lead, Contacted, Booked, Lost)", "Set up"),
  ("3", "Follow-up sequence: Day 0 instant reply, Day 1 reminder, Day 3 testimonial, Day 7 last offer", "Messages approved"),
  ("3", "Campaigns: Leads + Retargeting (up to 4)", "Live"),
 ]) +
 "<h2>Monthly cycle</h2>" + CHECK([
  "All Lead Engine tasks (ads, social 20 posts + 8 reels + stories, Google profile with 20 citations total).",
  "Landing page: 1 improvement test per month (headline, offer or form length).",
  "Check funnel numbers: visitors → leads → contacted → booked → paid.",
  "30-minute strategy call with the client (agenda: numbers, what worked, next month).",
 ]) +
 "<h2>Funnel numbers to track</h2>" + T(["Step", "Healthy benchmark (local services)"], [
  ("Landing page visit → lead", "10-25%"), ("Lead → contacted", "90%+ within 1 hour"),
  ("Contacted → booked", "20-40%"), ("Booked → showed up / paid", "60-80%"),
 ]) +
 "<h2>Quality check</h2>" + CHECK(["Landing page loads in under 3 seconds on mobile", "Every lead gets the Day-0 reply automatically", "Strategy call held and notes shared", "Report sent by the 3rd"]))

# ---------- 05 ----------
S05 = page("SOP - Custom and Enterprise Plans (Rs 49,000 - 5,00,000/month)", "How to scope, price and run larger or multi-location projects.",
 "<h2>Scoping call checklist</h2>" + CHECK([
  "Number of locations / brands", "Channels needed (Google profiles, Meta, Google Ads, YouTube, LinkedIn)",
  "Monthly ad budget per channel", "Main goal and target numbers (leads, sales, launch revenue)",
  "Decision-maker and approval speed", "Existing team / agencies involved",
 ]) +
 "<h2>Pricing guide</h2>" + T(["Band", "Typical scope", "How to price"], [
  ("Rs 49,000 - 1,00,000", "2-3 branches", "Elite Conversion × branches with 20-30% multi-branch discount + Google Ads management"),
  ("Rs 1,00,000 - 2,50,000", "Franchise / regional brand", "Per-location Google profile fee (Rs 5,000-7,999 each) + central social + ads at 12-15% of ad spend (min fee)"),
  ("Rs 2,50,000 - 5,00,000", "Launches (challenge / course / event)", "Fixed build fee + monthly management + optional performance bonus agreed in writing"),
 ]) +
 "<h2>Proposal structure</h2>" + OL(["Goal and target numbers", "Scope by channel and location", "Timeline with weekly milestones", "Team and reporting rhythm (weekly)", "Fixed monthly price and terms", "What we need from the client"]) +
 "<h2>Challenge funnel launch (signature offer) - 21 days</h2>" + T(["Days", "Work"], [
  ("1-3", "Offer, challenge theme, 5-day outline, pricing of paid offer"),
  ("4-8", "Registration page, thank-you page, WhatsApp/Telegram group, email/WhatsApp reminders"),
  ("9-12", "Daily challenge content outline, slides, live-session run sheet"),
  ("13-15", "Ads (registrations), retargeting, organic promo calendar"),
  ("16-21", "Run challenge, daily engagement, sales on day 5, follow-up sequence for non-buyers"),
 ]) +
 "<h2>Quality check</h2>" + CHECK(["Weekly report every Monday", "All locations' Google profiles consistent (name, hours, categories)", "Ad spend within agreed budget", "Decision-maker review every month"]))

FILES = {
 "00": ("00 Agency Operations Manual (internal)", MASTER, "1RT_ApG94qxRfoMgibtFJ27HD8PvrOwyE"),
 "01": ("01 Local Visibility - Delivery SOP (internal)", S01, "1xnv5GKpN4uFpuZ9KAGzVLlUGgUvV90Yy"),
 "02": ("02 Social Growth - Delivery SOP (internal)", S02, "1qSgIZ6AKuAduHECKBmqwucJINtENS83r"),
 "03": ("03 Lead Engine - Delivery SOP (internal)", S03, "1N5zk6mYKwlJHiauZn7JUvQwSwGacfpay"),
 "04": ("04 Elite Conversion - Delivery SOP (internal)", S04, "1IAyUcNuwwqHwC87mn_009F6tPsBmiVac"),
 "05": ("05 Custom and Enterprise - Delivery SOP (internal)", S05, "19wdLAfCq0YMZamjZ3FC-j74SQTh-_Rsn"),
}
out = {}
for k, (name, html, parent) in FILES.items():
    src = os.path.join(OUT, f"{k}.html"); open(src, "w", encoding="utf-8").write(html)
    pdf = os.path.join(OUT, f"{name}.pdf")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", "file://" + src], check=True, capture_output=True, timeout=120)
    data = open(pdf, "rb").read()
    out[k] = {"name": name + ".pdf", "parent": parent, "ref": f"sha256:{hashlib.sha256(data).hexdigest()}:{pdf}"}
print(json.dumps(out, indent=1))
