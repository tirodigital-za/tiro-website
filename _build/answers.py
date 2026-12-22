# -*- coding: utf-8 -*-
"""Answer pages: one buyer's question per page, answered in the first two sentences.

Brief: Tiro-Digital/20-Marketing/work/2026-12-22-website-answer-pages/BRIEF.md
Rules: no amounts, no VAT, no person's name, no client names, no procurement thresholds, no tax PIN claim.
Examples use the made-up municipality Motsweding LM.
"""

# Founder has not yet approved putting the billing terms on the public site (BRIEF, point 1).
SHOW_BILLING_TERMS = False

_BILLING = """<h2 id="invoices">How is it invoiced?</h2>
<p>In two halves, against your official order. The first half when the inputs are complete and the preliminary findings note is delivered; the second half on the final report and the walkthrough. Each invoice is payable within 30 days, as the MFMA requires.</p>
"""

ANSWERS = [
    # ------------------------------------------------------------------ 1. fee
    {
        "slug": "health-check-fee",
        "title": "What does a data string health check cost?",
        "lede": "One fixed fee, quoted and agreed in writing before any work starts. The amount is in the written quotation, which we send on request, because it depends on the size of the job.",
        "related": "/health-check/",
        "related_label": "The data string health check",
        "faq": True,
        "body": """<p><strong>A data string health check costs one fixed fee, quoted and agreed in writing before any work starts.</strong> We give the amount in a written quotation on request, because it depends on whether you need one municipality checked, a district with its entities, or a check every quarter.</p>

<h2 id="fixed">Is the fee fixed or hourly?</h2>
<p>Fixed. It is not an hourly rate: if your inputs are complete, the fee does not move, however long the work takes us. If you later ask for more than the quotation covers, that is a new quotation, never a bigger invoice for the same work.</p>

<h2 id="included">What does the fee include?</h2>
<p>Everything in the quotation: the analysis, the report, the fix list with an owner for every finding, the walkthrough with your budget office and travel. There are no extra charges for travel or the walkthrough.</p>

<h2 id="vat">Is VAT added?</h2>
<p>No. Tiro Digital is not registered for VAT, so the quoted fee is the final amount.</p>

<h2 id="sizes">What are the sizes?</h2>
<ul>
<li><strong>One municipality:</strong> one local municipality, one period.</li>
<li><strong>District and entities:</strong> one district, one period, including the consolidation of its municipal entities.</li>
<li><strong>Quarterly:</strong> the check repeated every quarter, with support on provincial treasury queries and mid-year reporting.</li>
</ul>

<h2 id="quick-check">Is there a smaller option?</h2>
<p>Yes: the data string quick check, a separate and smaller job. It looks at one period, done remotely: where each posting lands in the schedules, the fund, function and item combinations that break Treasury's rules, and the ten largest findings with their rand value and fix, followed by a one-hour call. It is delivered within 5 working days of a complete set of inputs. It is also a fixed fee, quoted in writing on request. Transaction chains, the provincial rules, this year against last year and the debtors book stay in the full health check.</p>
<h2 id="why-not-published">Why isn't the amount on the website?</h2>
<p>Because the right size depends on your municipality: a district with entities is a bigger job than one local municipality, and a quarterly arrangement is priced differently from a single check. A written quotation names the scope, the inputs we need, the timeline and the fee, so your supply chain office has one document to approve.</p>

<h2 id="order">When can the work start?</h2>
<p>When we receive your official purchase order. A verbal go-ahead or an email is not enough, because without an order a municipality cannot lawfully pay a supplier. The 10 working days start once your inputs are complete.</p>
{billing}
<h2 id="ask">How do I get a quotation?</h2>
<p>Email <a href="mailto:info@tirodigital.co.za?subject=Health%20check%20quotation">info@tirodigital.co.za</a> with your municipality's name, the period you want checked and whether entities are included. We reply within 2 working days.</p>""",
    },
    # ------------------------------------------------------------------ 2. process
    {
        "slug": "health-check-process-and-timeline",
        "title": "What happens in a data string health check, and how long does it take?",
        "lede": "We check your mSCOA data string against your ledger, last year's audited figures and the schedules, then hand you a ranked fix list. It takes 10 working days from a complete set of inputs.",
        "related": "/health-check/",
        "related_label": "The data string health check",
        "faq": True,
        "body": """<p><strong>A health check tests whether your mSCOA data string is credible, not only whether National Treasury accepts it, and ends with a ranked fix list and a walkthrough with your budget office.</strong> It takes 10 working days from the day we have a complete set of inputs.</p>

<h2 id="inputs">What do you need from us?</h2>
<ul>
<li>The data string for the period you want checked.</li>
<li>The prior year's audited string, or the audited closing balances.</li>
<li>Your chart master and the mapping your ERP uses, so we can see how your own accounts translate to mSCOA codes.</li>
<li>A debtors extract, if you want the debtors book tested.</li>
</ul>
<p>A missing input doesn't stop the work. The section it affects is marked "not assessed", and the report says so plainly.</p>

<h2 id="days">What happens on each day?</h2>
<ul>
<li><strong>Days 1–2:</strong> inputs received and checked.</li>
<li><strong>Days 3–6:</strong> analysis and manual review.</li>
<li><strong>Days 7–8:</strong> report drafted.</li>
<li><strong>Day 9:</strong> walkthrough with your budget office.</li>
<li><strong>Day 10:</strong> final report issued.</li>
</ul>

<h2 id="quick-check">Is there a shorter option?</h2>
<p>Yes. The data string quick check is a separate, smaller job on one period, done remotely, and delivered within 5 working days of a complete set of inputs. It needs only the data string, your chart master and your ERP mapping. See <a href="/answers/health-check-fee/#quick-check">what it covers</a>.</p>
<h2 id="clock">When does the clock start?</h2>
<p>When the inputs are complete, not when the order arrives. If an input comes late, the timeline moves with it; the fee does not.</p>

<h2 id="what-we-check">What do you actually check?</h2>
<p>Where every posting lands in the budget and reporting schedules, and which lines land nowhere. Transaction chains that stop halfway: salaries, capital, revenue and VAT. Fund, function and item combinations that break the rules or tell the wrong story. And whether your opening balances, closing cash and movements follow on from last year's audited figures.</p>
<p>Each finding is labelled <strong>rejection-grade</strong> (Treasury will catch it on a coming upload), <strong>credibility</strong> (Treasury won't catch it; the auditors will) or <strong>advisory</strong> (good practice that makes next year easier).</p>

<h2 id="access">Do you need access to our live system?</h2>
<p>No. We work on copies and standard reports, never in your live system, and we never ask for a password. Every correcting journal is prepared and proven by us, then approved and posted by your own officials.</p>

<h2 id="popia">What about personal information?</h2>
<p>A POPIA operator agreement is signed before any personal information, such as a debtors extract, is sent to us. We work from totals wherever we can.</p>

<h2 id="report">Who owns the report?</h2>
<p>You do. It is yours to keep, put in your audit file and share with your ERP vendor, whether or not you work with us afterwards.</p>""",
    },
    # ------------------------------------------------------------------ 3. appoint
    {
        "slug": "how-to-appoint-tiro-digital",
        "title": "How does a municipality appoint Tiro Digital?",
        "lede": "Ask us for a written quotation, buy it under your own supply chain management policy, and issue an official purchase order. We sign a POPIA operator agreement, you send the inputs, and the work starts.",
        "related": "/#services",
        "related_label": "Our services",
        "faq": True,
        "body": """<p><strong>A municipality appoints Tiro Digital by asking for a written quotation and then issuing an official purchase order under its own supply chain management policy.</strong> Once the order is in, we sign a POPIA operator agreement, you send the inputs and the work starts.</p>

<h2 id="steps">What are the steps?</h2>
<ol>
<li><strong>Ask.</strong> Email <a href="mailto:info@tirodigital.co.za">info@tirodigital.co.za</a>. We reply within 2 working days, and a short call usually settles which service fits.</li>
<li><strong>Written quotation.</strong> It sets out the scope, the fixed fee, what we need from you and how long the work takes.</li>
<li><strong>Your supply chain process.</strong> Your SCM unit buys it under your SCM policy, as it would any other service.</li>
<li><strong>Official purchase order.</strong> No work starts before the order arrives. The order is the contract.</li>
<li><strong>POPIA operator agreement.</strong> Signed before any personal information moves.</li>
<li><strong>Inputs.</strong> You send what the quotation lists. The working-day clock starts when they are complete.</li>
<li><strong>The work, the walkthrough and the report.</strong> Remote by default and read-only. We take your team through the findings, then issue the final report.</li>
<li><strong>Invoice and payment.</strong> We invoice against your order, quoting its number.</li>
</ol>

<h2 id="quotation-or-tender">Is it bought on quotations or through a tender?</h2>
<p>That depends on the value and on your own policy. Smaller purchases are bought on written quotations; larger ones need a competitive bid. The amounts that separate the two are set by the Municipal Supply Chain Management Regulations and your municipality's SCM policy, so your SCM unit will tell you which applies. Our services are sized so that a single check can be bought on its own.</p>

<h2 id="details">What supplier details will our SCM unit need?</h2>
<ul>
<li>Company: Tiro Digital (Pty) Ltd</li>
<li>Registration number: 2026/573880/07</li>
<li>Central Supplier Database (CSD) supplier number: MAAA1799453</li>
<li>B-BBEE: Level 1, exempted micro enterprise (EME)</li>
<li>VAT: not registered, so our prices are final</li>
</ul>
<p>Our banking details are on every quotation and invoice. Our CSD registration report and B-BBEE certificate are sent with a quotation on request.</p>

<h2 id="first">Can we start small?</h2>
<p>Yes. Each of our services can be bought on its own: a single fixed-fee check first lets you judge the work before you commit to anything larger.</p>""",
    },
    # ------------------------------------------------------------------ 4. questions to ask
    {
        "slug": "questions-to-ask-an-mscoa-consultant",
        "title": "Questions to ask before you appoint an mSCOA consultant",
        "lede": "Eleven questions that separate a consultant who fixes the data from one who only gets it past validation. They are fair to any firm, including us.",
        "related": "/health-check/",
        "related_label": "How our health check answers them",
        "faq": False,
        "body": """<p><strong>Before you appoint an mSCOA consultant, ask what exactly you will receive, what it will cost in writing, and how they will handle your data and your live system.</strong> The questions below are fair to any firm, including us, and a good consultant will answer each one without hesitating.</p>

<h2 id="q1">1. Do you test credibility, or only validation?</h2>
<p>National Treasury's validation checks format and segment rules. It does not check that transaction chains are complete, that every item lands in a schedule, or that this year follows on from last year's audited figures. Ask how they test those.</p>

<h2 id="q2">2. What exactly will we receive?</h2>
<p>Ask to see the outline of the report. Look for findings ranked by severity, a Rand value where it can be measured, and a named correction with an owner for each.</p>

<h2 id="q3">3. Is the fee fixed, and is it in writing before you start?</h2>
<p>A fixed fee is easier to approve and puts the risk of overruns on the consultant. Ask what would make the fee change.</p>

<h2 id="q4">4. When does the timeline start, and what do you need from us?</h2>
<p>A clear list of inputs, and a clock that starts when they are complete, means both sides know where they stand.</p>

<h2 id="q5">5. Do you need our passwords or access to our live system?</h2>
<p>Good practice is to work on copies and standard reports. Nobody outside the municipality should need a password.</p>

<h2 id="q6">6. Who posts the corrections?</h2>
<p>Your own officials should approve and post every correcting journal. The consultant prepares and proves it.</p>

<h2 id="q7">7. Will you sign a POPIA operator agreement before any data moves, and when will our data be deleted?</h2>
<p>Ask for the agreement before you send anything that contains personal information, and for a date by which your data will be deleted.</p>

<h2 id="q8">8. Is the report ours to keep?</h2>
<p>You should be able to put it in your audit file and share it with your ERP vendor, whether or not you keep working with the consultant.</p>

<h2 id="q9">9. Who will actually do the work?</h2>
<p>Ask for the CVs of the people who will do it, not only the firm's profile, and what municipal finance work they have done themselves.</p>

<h2 id="q10">10. Can you give us references for similar work?</h2>
<p>Ask for them, and call them. A newer firm may have few yet; then look harder at the CVs of the people doing the work, and start with a small job with a fixed scope before you commit to anything larger.</p>

<h2 id="q11">11. Will our team be able to do it themselves next time?</h2>
<p>Ask how the skills stay behind: a walkthrough, a fix list with owners, working notes your team can reuse. And be wary of anyone who guarantees a clean audit or no rejections: nobody outside the municipality can promise either.</p>""",
    },
    # ------------------------------------------------------------------ 5. glossary
    {
        "slug": "mscoa-glossary",
        "title": "mSCOA and municipal finance glossary",
        "lede": "The terms used in South African municipal finance, from ADJB to vote, each in plain language.",
        "related": "/insights/",
        "related_label": "Our plain-language guides",
        "faq": False,
        "glossary": True,
        "body": "",
    },
]

# (id, term, plain-language meaning). Plain language, no figures that change every year.
GLOSSARY = [
    ("a-b-c-schedules", "A-, B- and C-schedules", "The report formats set by the Municipal Budget and Reporting Regulations: A-schedules for the annual budget, B-schedules for the adjustments budget and C-schedules for the monthly in-year report."),
    ("adjb", "ADJB (adjustments budget string)", "The data string for the adjustments budget, uploaded after council adopts it."),
    ("afs", "AFS (annual financial statements)", "The year-end accounts, prepared under GRAP and audited by the Auditor-General."),
    ("age-analysis", "Age analysis", "A report of how long customers' debts have been unpaid, in bands such as 30, 60 and 90 days and more."),
    ("agsa", "AGSA (Auditor-General of South Africa)", "Audits every municipality every year."),
    ("auda-paud", "AUDA and PAUD (audited and pre-audit strings)", "The year-end data strings: PAUD before the audit, with the AFS, and AUDA after it."),
    ("b-bbee", "B-BBEE (Broad-Based Black Economic Empowerment)", "A supplier's empowerment status, which earns preference points in municipal procurement."),
    ("bto", "BTO (budget and treasury office)", "The chief financial officer's department."),
    ("chart-version", "Chart version", "The edition of the mSCOA chart that applies to a financial year. Treasury publishes a new one every year, so a code valid last year can be rejected this year."),
    ("cfo", "CFO (chief financial officer)", "Heads the budget and treasury office and advises the accounting officer on the municipality's finances."),
    ("control-account", "Control account (control vote)", "A ledger account that holds the total of a sub-ledger, such as all debtors or all salaries owed. It should clear or agree to the sub-ledger."),
    ("credibility", "Credibility", "Whether the numbers in a data string are right: complete chains, every item in a schedule, and opening balances that follow last year's audited figures. An accepted string is not necessarily a credible one."),
    ("csd", "CSD (Central Supplier Database)", "National Treasury's register of suppliers to government. A municipality may not pay a supplier that is not on it."),
    ("data-string", "Data string", "The mSCOA file a municipality exports from its finance system and uploads to National Treasury. It lists every combination of segments with its amount."),
    ("emp201", "EMP201", "The monthly employer declaration to SARS of PAYE, UIF and SDL."),
    ("erp", "ERP (enterprise resource planning)", "The municipality's finance system, which produces the data string."),
    ("grap", "GRAP (Generally Recognised Accounting Practice)", "The accounting standards for municipal annual financial statements."),
    ("idp", "IDP (integrated development plan)", "The municipality's five-year plan, which the budget must support."),
    ("iym", "IYM (in-year monthly string)", "The monthly data string, for months M01 to M12."),
    ("mbrr", "MBRR (Municipal Budget and Reporting Regulations)", "The regulations that set the formats of the budget and the in-year reports."),
    ("mfma", "MFMA (Municipal Finance Management Act)", "The law that governs how municipalities budget, spend, report and are held to account."),
    ("mm", "MM (municipal manager)", "The accounting officer of the municipality."),
    ("mpac", "MPAC (Municipal Public Accounts Committee)", "The council committee that oversees the annual report and irregular spending."),
    ("mscoa", "mSCOA (Municipal Standard Chart of Accounts)", "The national chart every municipality and municipal entity must use to classify every transaction, so that their figures can be added up and compared."),
    ("mtref", "MTREF (medium-term revenue and expenditure framework)", "The three-year budget: the budget year and the two years that follow."),
    ("nt-pt", "NT and PT (National Treasury and provincial treasury)", "National Treasury sets the rules; the provincial treasuries monitor the municipalities in their province."),
    ("orgb", "ORGB (original budget string)", "The data string of the budget council adopted."),
    ("paye-uif-sdl", "PAYE, UIF and SDL", "Pay-as-you-earn tax, the Unemployment Insurance Fund contribution and the Skills Development Levy: the payroll deductions and levies paid to SARS."),
    ("popia", "POPIA (Protection of Personal Information Act)", "Governs how anyone may collect and use personal information, including a municipality's payroll and customer data."),
    ("purchase-order", "Purchase order", "The municipality's official instruction to buy. Without one, a municipality cannot lawfully pay a supplier."),
    ("rfq", "RFQ (request for quotation)", "A municipality's request for written quotations for a smaller purchase."),
    ("s71-s72", "Section 71 and section 72", "MFMA sections for the monthly budget statement and the mid-year budget and performance assessment."),
    ("scm", "SCM (supply chain management)", "How a municipality buys goods and services, under its SCM policy and the SCM Regulations."),
    ("schedule", "Schedule", "A table in the prescribed budget or report format, such as A4 (revenue and expenditure) or A7 (cash flows), which Treasury builds from the data string."),
    ("sdbip", "SDBIP (service delivery and budget implementation plan)", "Turns the budget into quarterly service delivery targets."),
    ("segment", "Segment", "One of the angles from which mSCOA describes every amount: item, function, fund, project, regional and costing."),
    ("tabb", "TABB (tabled budget string)", "The data string of the draft budget put before council."),
    ("uifw", "UIFW expenditure", "Unauthorised, irregular, fruitless and wasteful expenditure: spending that broke the rules, which must be recorded, investigated and reported."),
    ("validation", "Validation", "Treasury's automatic check of an uploaded data string: format, codes that exist in the year's chart version, and allowed segment combinations. Passing it does not make the numbers credible."),
    ("valuation-roll", "Valuation roll", "The municipality's list of every property and its value, from which property rates are billed."),
    ("vote", "Vote", "A municipal department as used in the budget. The votes are how the reports are grouped."),
]
