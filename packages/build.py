import hashlib, json, os

OUT = os.path.dirname(os.path.abspath(__file__))
CONTACT = ("<p><b>AI &amp; Digital Marketing Agency by Suraj Nagarwal</b><br>"
           "2nd Floor, Plot No-121, Pocket 5, Rohini Sector 21, New Delhi 110086<br>"
           "Call / WhatsApp: +91 87504 97458 &nbsp;|&nbsp; support@surajnagarwal.com &nbsp;|&nbsp; www.surajnagarwal.com</p>")
TERMS = """<h2>Price and terms</h2>
<ul>
<li>Billed monthly in advance. GST extra if applicable.</li>
<li>Minimum term: 3 months, because local SEO and social growth need time to compound.</li>
<li>Ad spend (where included) is paid by you directly to Meta / Google. We never hold your ad money.</li>
<li>We guarantee the deliverables listed here and honest monthly reporting. No agency can honestly guarantee a #1 Google position, and we will not promise one.</li>
<li>Cancel after the minimum term with 15 days' notice. All accounts, pages and content stay yours.</li>
</ul>"""


def table(rows, head=("What you get", "Details")):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table border='1' cellpadding='6' style='border-collapse:collapse'><tr>{h}</tr>{b}</table>"


def doc(title, tagline, price, who, problem, deliverables, process, need, timeline, faq):
    faq_html = "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in faq)
    return f"""<html><body>
<h1>{title}</h1>
<p><i>{tagline}</i></p>
<p><b>Investment: {price}</b></p>
<h2>Who this is for</h2><p>{who}</p>
<h2>The problem we solve</h2><p>{problem}</p>
<h2>What you get every month</h2>{table(deliverables)}
{EXTRA.get(title, '')}
<h2>How it works</h2><ol>{''.join(f'<li>{p}</li>' for p in process)}</ol>
<h2>What we need from you</h2><ul>{''.join(f'<li>{n}</li>' for n in need)}</ul>
<h2>What to expect, month by month</h2>{table(timeline, ('When', 'What usually happens'))}
{TERMS}
<h2>Common questions</h2>{faq_html}
<h2>Next step</h2>
<p>Book a free 20-minute local visibility audit. We check your Google profile, Instagram and competitors, and show you exactly what we would fix first, whether or not you sign up.</p>
{CONTACT}
</body></html>"""



APPROACH = """<h2>Our approach: same standard, tailored plan</h2>
<p>Every business is different, so the <b>plan</b> is made for you: which services to highlight, which areas and searches to target, what offers and content will work for your customers. What stays the <b>same for every client</b> is the price, the list of deliverables, the quality checks and the monthly report, so you always know exactly what you are paying for.</p>
<table border='1' cellpadding='6' style='border-collapse:collapse'><tr><td>Fixed for every client</td><td>Tailored to your business</td></tr>
<tr><td>Monthly price and minimum term</td><td>Keywords, areas and searches we target</td></tr>
<tr><td>Number of posts, reels, campaigns and listings</td><td>Content topics, offers and creative style</td></tr>
<tr><td>Weekly and monthly routine, quality checks</td><td>Which competitors we benchmark against</td></tr>
<tr><td>Monthly report format and review rules</td><td>Ad audience, budget split and landing page message</td></tr></table>
<ol><li><b>Audit</b> - we study your profile, competitors and what customers search in your area.</li>
<li><b>Plan</b> - a 30-day plan written for your business, approved by you.</li>
<li><b>Build</b> - we set everything up properly in week 1.</li>
<li><b>Grow</b> - weekly work, monthly report, and we improve what is working.</li></ol>"""

def why(rows, compare, note):
    t = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
    c = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in compare)
    return (f"<h2>Why this price</h2><p>{note}</p>"
            f"<h3>Work that goes into your account every month</h3><table border='1' cellpadding='6' style='border-collapse:collapse'><tr><td>Task</td><td>Time per month (approx.)</td></tr>{t}</table>"
            f"<h3>What the same work would cost you otherwise</h3><table border='1' cellpadding='6' style='border-collapse:collapse'><tr><td>Option</td><td>Typical cost in Delhi</td></tr>{c}</table>" + APPROACH)

EXTRA = {
 "Local Visibility Package - Google Business Profile and Local SEO": why(
  [("Profile optimisation, services and Q&amp;A upkeep", "3-4 hours"), ("8 Google posts written and published", "4 hours"),
   ("Review replies and review system", "2-3 hours"), ("Directory listings and consistency checks", "3 hours (month 1: 6+)"),
   ("Ranking checks for 10 searches and monthly report", "3 hours")],
  [("Doing it yourself", "10-15 hours of your time every month"), ("Freelancer for local SEO", "Rs 8,000 - 15,000/month, usually without reporting"),
   ("Ranking tools alone", "Rs 2,000 - 5,000/month in software")],
  "About 15-18 hours of specialist work a month for Rs 7,999 - roughly Rs 450-530 an hour. One extra customer a week from Google usually pays for the whole month."),
 "Social Growth Package - Instagram and Facebook": why(
  [("Content calendar and strategy", "3 hours"), ("12 designed posts", "10-12 hours"), ("4 reels edited", "8 hours"),
   ("Captions, hashtags, scheduling", "4 hours"), ("Comments, DMs, Google posts", "4 hours"), ("Monthly report", "2 hours")],
  [("Hiring a social media executive", "Rs 18,000 - 30,000/month salary, plus training and tools"),
   ("Separate designer + video editor", "Rs 10,000 - 20,000/month"), ("Typical Delhi starter agency plan", "Rs 10,000 - 25,000/month")],
  "Over 30 hours of design, video and writing every month for Rs 14,999 - less than one junior employee, with a designer, editor and strategist included."),
 "Lead Engine Package - Social Media plus Meta Ads": why(
  [("Everything in Social Growth (more content)", "35-40 hours"), ("Google profile work", "15 hours"),
   ("Ad setup, audiences, lead forms", "6 hours (month 1: 12+)"), ("Ad creatives and testing", "6 hours"),
   ("Weekly optimisation and updates", "6 hours"), ("Lead report", "2 hours")],
  [("Social media executive + ads specialist", "Rs 45,000 - 70,000/month combined"),
   ("Growth agency plans in India", "Rs 40,000 - 90,000/month"), ("Boosting posts yourself", "Money spent on likes, not leads")],
  "About 70 hours of work a month across Google, social media and ads for Rs 27,999. The goal is a known cost per lead, so you can see exactly what each enquiry costs."),
 "Elite Conversion Package - Complete Growth Plan": why(
  [("Everything in Lead Engine (more content, more campaigns)", "80+ hours"), ("Landing page build and monthly improvement", "8-10 hours"),
   ("WhatsApp follow-up system", "4 hours"), ("Funnel tracking and strategy call", "4 hours")],
  [("Small in-house team (marketer, designer, ads person)", "Rs 75,000 - 1,20,000/month"),
   ("Advanced agency plans in India", "Rs 90,000 - 1,80,000/month"), ("Separate freelancers", "Hard to coordinate; nobody owns the result")],
  "About 100 hours of work a month and one accountable team for the whole path from first view to enquiry, for Rs 49,000."),
 "Custom and Enterprise Plans": why(
  [("Multi-location Google profiles", "Per location"), ("Content, ads and automation across channels", "Scoped per brand"), ("Weekly reporting and reviews", "Weekly")],
  [("In-house marketing team", "Rs 1,50,000 - 5,00,000+/month"), ("Large Indian agencies", "Rs 1,80,000 - 4,00,000+/month")],
  "Custom plans are priced on the number of locations, channels and ad budget, with a fixed monthly fee agreed in writing before we start."),
}

P = {}

P["01"] = doc(
    "Local Visibility Package - Google Business Profile and Local SEO",
    "Get found on Google Maps when customers near you search for what you sell.",
    "Rs 7,999 per month (one-time setup Rs 4,999, waived for 6-month plans)",
    "Clinics, salons, gyms, coaching institutes, restaurants, shops and service businesses in Delhi NCR that depend on nearby customers.",
    "Most people choose a local business from the top 3 results on Google Maps. If your profile is incomplete, rarely updated or has few recent reviews, those customers go to a competitor down the road, even if you are better.",
    [("Profile optimisation (month 1)", "Categories, services with keyword-rich descriptions, business description, hours, attributes, booking and WhatsApp links checked against Google's guidelines"),
     ("Google posts", "8 posts a month: offers, tips, updates and results, written for your area and services"),
     ("Review system", "A review link and QR code, a WhatsApp message template for happy customers, and replies to every review within 48 hours"),
     ("Questions and answers", "Common customer questions answered on the profile"),
     ("Photos", "Guidance and upload of your real photos each month (shop, team, work)"),
     ("Directory listings", "10 consistent listings in month 1 (Justdial, Sulekha, Bing Places, Apple Maps and more)"),
     ("Ranking report", "Monthly Maps position for 10 searches your customers use, plus calls, direction requests and website clicks")],
    ["Day 1-3: audit of your profile and your top 3 competitors.",
     "Week 1: full profile optimisation and review system set up.",
     "Every week: 2 posts, review replies, Q&A.",
     "Every month: ranking and calls report with the next month's plan."],
    ["Manager access to your Google Business Profile (we show you how; we never ask for your password).",
     "5-10 real photos a month from your phone.",
     "Sending the review link to happy customers (we give you the message)."],
    [("Month 1", "Profile complete, posting starts, first new reviews arrive"),
     ("Month 2-3", "More profile views and calls; movement up the Maps results for nearby searches"),
     ("Month 4-6", "Stronger, steady position in your area as reviews and activity build up")],
    [("Will I be #1 on Google?", "We don't promise positions; Google decides. We do the work that moves rankings and report honestly every month."),
     ("Do you buy or write reviews?", "Never. Fake reviews can get your profile suspended. We help you collect real ones.")])

P["02"] = doc(
    "Social Growth Package - Instagram and Facebook",
    "A consistent, professional Instagram and Facebook presence that turns followers into enquiries.",
    "Rs 14,999 per month",
    "Local businesses that know they should post regularly but don't have the time or design skills: salons, cafes, boutiques, clinics, gyms, institutes, real estate.",
    "Customers check your Instagram before they visit or call. An inactive or random-looking page makes them doubt you. Posting without a plan wastes time and doesn't bring enquiries.",
    [("Content calendar", "Monthly plan built around your offers, festivals and seasons"),
     ("Designed posts", "12 branded posts a month (single images and carousels)"),
     ("Reels", "4 reels a month edited from your phone clips, with captions and music"),
     ("Captions and hashtags", "Written to bring local reach, with a clear call to action"),
     ("Scheduling", "Posted at the best times on Instagram and Facebook"),
     ("Profile optimisation", "Bio, highlights, link and contact buttons set up for enquiries"),
     ("Google profile upkeep", "4 Google posts a month"),
     ("Monthly report", "Reach, followers, profile visits, enquiries and what we will improve next")],
    ["Week 1: brand and competitor review, content calendar approved by you.",
     "Every week: you send 2-3 short clips or photos; we design and edit.",
     "You approve the month's content in one go (or let us post directly).",
     "Monthly report and next month's plan."],
    ["Access to your Instagram and Facebook page via Meta Business Suite.",
     "Logo, brand colours, current offers and prices.",
     "Short phone videos of your work, team or products each week."],
    [("Month 1", "Consistent, branded page; first reels live"),
     ("Month 2-3", "Reach and profile visits grow; first DMs and enquiries from content"),
     ("Month 4-6", "A page that works as your digital shop window and supports every ad you run")],
    [("Can you make reels without me filming?", "Yes, from photos and graphics, but real clips of your business perform best."),
     ("Is ad budget included?", "No. This package is organic growth. For paid leads, see the Lead Engine package.")])

P["03"] = doc(
    "Lead Engine Package - Social Media plus Meta Ads",
    "Paid Facebook and Instagram campaigns that bring real enquiries to your WhatsApp or phone, every week.",
    "Rs 27,999 per month + ad spend (recommended minimum Rs 15,000 per month, paid directly to Meta)",
    "Businesses ready to grow faster with paid ads: clinics, coaching institutes, real estate, gyms, interior designers, salons with packages to sell.",
    "Organic posts build trust but grow slowly. Most businesses that try ads themselves boost posts, spend money and get likes, not customers. Ads need targeting, creative testing and a simple way for people to contact you.",
    [("Everything in Social Growth", "16 posts + 6 reels a month instead of 12 + 4"),
     ("Google profile", "Full Local Visibility work included"),
     ("Meta ad campaigns", "Up to 2 campaigns (lead form or click-to-WhatsApp), targeted to your area and ideal customer"),
     ("Ad creatives", "Images, short videos and copy tested every month"),
     ("Weekly optimisation", "Budgets moved to what works; poor ads switched off"),
     ("Lead capture", "Lead form or WhatsApp click-to-chat set up and tested"),
     ("Lead report", "Leads, cost per lead and which ads worked, every month")],
    ["Week 1: offer and audience planning, pixel and ad account check.",
     "Week 2: first campaigns live with 3-4 creative versions.",
     "Weekly: optimisation and a short WhatsApp update.",
     "Monthly: full report and next month's plan."],
    ["Admin access to your Meta Business account and ad account.",
     "A clear offer (for example free consultation or first-visit price).",
     "Quick replies to leads; we help with a reply script."],
    [("Weeks 1-2", "Campaigns live; Meta's learning phase"),
     ("Month 1-2", "Cost per lead becomes clear; best ads identified"),
     ("Month 3+", "Steady weekly lead flow at a known cost; scale budget on what works")],
    [("How many leads will I get?", "It depends on your offer, area and budget. We share a realistic estimate after the audit and report actual numbers every month."),
     ("Who owns the ad account?", "You do. We work inside it as a partner.")])

P["04"] = doc(
    "Elite Conversion Package - Complete Growth Plan",
    "One partner for your whole online growth: Google, social media, ads, landing page and WhatsApp follow-up.",
    "Rs 49,000 per month + ad spend (recommended minimum Rs 25,000 per month, paid directly to Meta)",
    "Established local businesses that want to stop juggling freelancers and have one team accountable for enquiries.",
    "Leads are lost between channels: an ad brings a click, the page doesn't convert, nobody follows up on WhatsApp. This package connects every step so more of the people who see you end up contacting and buying.",
    [("Google profile", "Full Local Visibility work, 8+ posts a month, 20 directory listings"),
     ("Social media", "20 posts + 8 reels a month, plus stories"),
     ("Meta ads", "Up to 4 campaigns including retargeting of people who engaged"),
     ("Landing page", "One conversion-focused landing page (built in month 1, improved monthly)"),
     ("WhatsApp follow-up", "Auto-reply and follow-up message sequence so no lead goes cold"),
     ("Funnel strategy", "Offer, page and follow-up designed by a sales funnel specialist"),
     ("Monthly strategy call", "30 minutes reviewing numbers and next steps")],
    ["Week 1: growth audit, offer and funnel plan.",
     "Weeks 2-3: landing page, WhatsApp follow-up and campaigns built.",
     "Week 4: everything live; weekly optimisation after that.",
     "Monthly: report plus strategy call."],
    ["Access to Google profile, Meta Business account and WhatsApp Business.",
     "Your offers, prices and photos/videos.",
     "Someone on your team to answer leads quickly."],
    [("Month 1", "Full system built and launched"),
     ("Month 2-3", "Clear numbers on cost per lead and lead-to-customer rate"),
     ("Month 4-6", "Scaling the channels that bring paying customers")],
    [("Why not hire separate freelancers?", "Separate people optimise separate pieces. One team owns the whole path from first view to enquiry."),
     ("Can I start smaller?", "Yes. Many clients start with Local Visibility or Lead Engine and upgrade.")])

P["05"] = doc(
    "Custom and Enterprise Plans",
    "Tailored growth plans for multi-branch businesses, franchises and brand launches.",
    "Rs 49,000 to Rs 5,00,000 per month, quoted after a strategy session",
    "Businesses with several locations, larger ad budgets, product or course launches, or needs beyond the standard packages.",
    "Standard packages fit one location and one main offer. Growing brands need several profiles, more channels and launch campaigns managed together.",
    [("Rs 49,000 - 1,00,000 / month", "2-3 branch clinic, gym or institute: Elite Conversion for each branch plus Google Ads"),
     ("Rs 1,00,000 - 2,50,000 / month", "Franchise or regional brand: multi-location Google profiles, higher content volume, Meta + Google ads"),
     ("Rs 2,50,000 - 5,00,000 / month", "Product, course or event launch: challenge or launch funnel, ads, automation and weekly reporting")],
    ["Strategy session to understand goals, budget and locations.",
     "Written proposal with scope, timeline and fixed monthly price.",
     "Launch plan with weekly milestones.",
     "Weekly reporting and a monthly review with decision-makers."],
    ["A decision-maker for weekly approvals.",
     "Access to accounts for every location or brand.",
     "Agreed ad budgets per channel."],
    [("Month 1", "Audit, plan and first launches"),
     ("Month 2-3", "All locations or channels live and measured"),
     ("Month 4+", "Scale and refine by location and channel")],
    [("Do you do challenge funnels?", "Yes. Our founder specialises in challenge and launch funnels for coaches, brands and course creators."),
     ("Can we pay per project?", "Yes, launches can be quoted as a fixed project.")],
)
P["05"] = P["05"].replace("<th>What you get</th><th>Details</th>", "<th>Band</th><th>Typical scope</th>", 1)

OVERVIEW = f"""<html><body>
<h1>Packages and Price List</h1>
<p><i>AI &amp; Digital Marketing Agency by Suraj Nagarwal - digital marketing for local businesses in Delhi NCR</i></p>
{table([
 ("1. Local Visibility", "Rs 7,999/month", "Google Business Profile optimisation, 8 posts, reviews, listings, Maps ranking report"),
 ("2. Social Growth", "Rs 14,999/month", "Instagram + Facebook: 12 posts, 4 reels, captions, scheduling, report"),
 ("3. Lead Engine", "Rs 27,999/month + ad spend", "Social (16 posts, 6 reels) + Google profile + Meta ads with lead capture"),
 ("4. Elite Conversion", "Rs 49,000/month + ad spend", "Everything + landing page, WhatsApp follow-up, retargeting, strategy call"),
 ("5. Custom / Enterprise", "Rs 49,000 - 5,00,000/month", "Multi-location, franchise and launch campaigns, quoted"),
], ("Package", "Price", "In short"))}
<h2>One-time services</h2>
{table([
 ("Google profile setup and full optimisation", "Rs 7,999", "7 days"),
 ("Business website (5 pages, mobile, SEO-ready)", "Rs 24,999", "14 days"),
 ("Landing page or sales funnel", "Rs 12,999", "7 days"),
 ("Challenge funnel build", "Rs 39,999", "21 days"),
 ("Free local visibility audit", "Free", "48 hours"),
], ("Service", "Price", "Delivery"))}
<p>All monthly plans: 3-month minimum, billed monthly in advance, GST extra if applicable. Ad spend paid directly by you to Meta/Google.</p>
<p><b>Founding-client offer:</b> the first 5 clients get 30% off for the first 3 months in return for an honest review and a short video testimonial.</p>
{APPROACH}
{CONTACT}
</body></html>"""

files = {
    "00": ("00 Packages and Price List", OVERVIEW),
    "01": ("Local Visibility Package - Client Guide", P["01"]),
    "02": ("Social Growth Package - Client Guide", P["02"]),
    "03": ("Lead Engine Package - Client Guide", P["03"]),
    "04": ("Elite Conversion Package - Client Guide", P["04"]),
    "05": ("Custom and Enterprise Plans - Client Guide", P["05"]),
}
out = {}
for k, (title, html) in files.items():
    path = os.path.join(OUT, f"{k}.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    out[k] = {"title": title, "ref": f"sha256:{hashlib.sha256(html.encode()).hexdigest()}:{path}"}
print(json.dumps(out, indent=1))
