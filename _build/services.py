# -*- coding: utf-8 -*-
"""Service pages for the three services that had no page of their own: advisory, training, and
financial statements and audit readiness. Facts: the Tiro intern guide, sections 7, 9 and 10.

Rules: no amounts, no VAT, no person's name, no client names, no accreditation claim, no promised
outcome. Examples use the made-up municipality Motsweding LM.
"""

# Budget clinic dates are in emails from January 2027; founder to decide whether they go on the site.
SHOW_CLINIC_DATES = False

_CLINIC_DATES = """<li><b>Clinic 1, 9 and 10 February 2027:</b> the adjustments budget and the ADJB data string.</li>
          <li><b>Clinic 2, 9 and 10 March 2027:</b> tabling the 2027/28 budget and the TABB data string.</li>"""
_CLINIC_PLAIN = """<li><b>Clinic 1:</b> the adjustments budget and the ADJB data string, before the February deadline.</li>
          <li><b>Clinic 2:</b> tabling next year's budget and the TABB data string, before the March deadline.</li>"""


def _hero(eyebrow, h1, span, lead, subject, anchor, anchor_label):
    return f"""  <section class="page-hero on-dark">
    <div class="wrap">
      <div class="eyebrow">{eyebrow}</div>
      <h1>{h1} <span>{span}</span></h1>
      <p class="lead">{lead}</p>
      <div class="ctas">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject={subject}">Talk to us</a>
        <a class="btn btn-ghost" href="#{anchor}">{anchor_label}</a>
      </div>
    </div>
  </section>"""


_HOW_TO_BUY = """  <section class="approach on-dark">
    <div class="wrap">
      <div class="head" style="margin-bottom:20px">
        <div class="eyebrow">How to start</div>
        <h2>A written quotation first. No work before your order.</h2>
        <p>{scope} We send a written quotation with the scope, the fixed fee, what we need from you and the timeline. Work starts when your official purchase order arrives.</p>
      </div>
      <p style="color:#C9D6E3;max-width:720px">Tiro Digital is registered on National Treasury's Central Supplier Database (CSD), supplier number MAAA1799453. See <a href="/answers/how-to-appoint-tiro-digital/" style="color:#fff">how to appoint us</a>.</p>
      <div class="ctas" style="display:flex;flex-wrap:wrap;gap:14px;margin-top:26px">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject={subject}">Ask for a quotation</a>
        {extra}
      </div>
    </div>
  </section>"""


SERVICES = [
    # ------------------------------------------------------------------ advisory
    {
        "slug": "advisory",
        "nav": "advisory",
        "title": "Municipal finance advisory and compliance",
        "page_title": "Municipal finance advisory: budgets, MFMA reporting and mSCOA | Tiro Digital",
        "service_type": "Municipal finance advisory and compliance",
        "date": "2026-12-22",
        "lede": "Practical mSCOA, MFMA and GRAP advice for the budget and treasury office: budgets and adjustments budgets, monthly and mid-year reports, Treasury submissions and audit support, done with your team.",
        "body": _hero("Advisory &amp; compliance", "Budgets and reports that reconcile,", "and submit cleanly.",
                      "Practical mSCOA, MFMA and GRAP advice for the budget and treasury office. We work alongside your team through the budget, the adjustments budget, the monthly and mid-year reports and the Treasury submissions, so each one balances and each one is understood.",
                      "Advisory%20and%20compliance", "what-we-do", "What we help with") + """

  <section id="what-we-do">
    <div class="wrap">
      <div class="head">
        <div class="eyebrow">What we help with</div>
        <h2>The whole reporting year, one step at a time.</h2>
      </div>
      <div class="chapters">
        <div><div><h3>Budget preparation</h3><p>The three-year budget (MTREF) with your budget office: A-schedules that balance, the funded-budget test (can the cash actually pay for what the budget promises?), and data strings that pass validation first time.</p></div></div>
        <div><div><h3>Adjustments budgets</h3><p>What section 28 of the MFMA allows and what it doesn't, the B-schedules, and the council report and resolution.</p></div></div>
        <div><div><h3>Monthly and mid-year reporting</h3><p>Section 71 monthly reports and the section 72 mid-year assessment, reconciled to the ledger and to the data string.</p></div></div>
        <div><div><h3>Treasury submissions</h3><p>Each data string through validation, and clear answers to National Treasury's and the provincial treasury's queries.</p></div></div>
        <div><div><h3>Audit support</h3><p>Preparing for, and responding to, what the Auditor-General asks. See <a href="/audit-readiness/">financial statements and audit readiness</a>.</p></div></div>
        <div><div><h3>Skills that stay behind</h3><p>Every piece of work ends with your team able to do it: walkthroughs, working notes and a fix list with an owner for every item.</p></div></div>
      </div>
    </div>
  </section>

  <section class="mist">
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>How it usually starts</h3>
        <p>Most often with a diagnostic. The <a href="/health-check/">data string health check</a> shows what is wrong; the advisory work then fixes it with your team. It can be one fixed piece of work, such as preparing the adjustments budget pack with the budget office, or monthly support through the reporting cycle.</p>
      </div>
      <div class="box">
        <h3>What we don't do</h3>
        <ul>
          <li>Take over anyone's legal role. The CFO and the municipal manager stay responsible, and council approves.</li>
          <li>Make decisions for officials or tell council how to vote.</li>
          <li>Post in your live system. Your officials post; we prepare and prove every journal.</li>
          <li>Promise an outcome such as "no rejections" or "a clean audit". We promise the work and the deliverable.</li>
        </ul>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap prose">
      <div class="eyebrow">Read first</div>
      <ul>
        <li><a href="/insights/draft-budget-by-31-march/">Draft budget by 31 March: what to start in February</a></li>
        <li><a href="/insights/adjustments-budget-what-it-can-fix/">The adjustments budget: what it can fix, and what it can't</a></li>
        <li><a href="/insights/mid-year-assessment-timeline/">The section 72 mid-year assessment, on one timeline</a></li>
      </ul>
    </div>
  </section>

""" + _HOW_TO_BUY.format(scope="Advisory work is quoted on scope, after a short conversation about the problem.",
                         subject="Advisory%20quotation",
                         extra='<a class="btn btn-ghost" href="/health-check/">Start with a health check</a>'),
    },
    # ------------------------------------------------------------------ training
    {
        "slug": "training",
        "nav": "training",
        "title": "Municipal finance training for officials and councillors",
        "page_title": "mSCOA and municipal finance training for officials and councillors | Tiro Digital",
        "service_type": "Municipal finance training",
        "date": "2026-12-22",
        "lede": "Hands-on, role-based courses for finance, budget and supply chain officials, and a one-day finance oversight workshop for councillors. Real exercises on a made-up municipality, a workbook to keep, not just an attendance register.",
        "body": _hero("Training &amp; capacity building", "Training that shows up", "in the data.",
                      "Hands-on, role-based courses for finance, budget and supply chain officials, and a finance oversight workshop for councillors. Real exercises, not just an attendance register.",
                      "Training", "courses", "See the courses") + """

  <section id="courses">
    <div class="wrap">
      <div class="head">
        <div class="eyebrow">The courses</div>
        <h2>Eleven practical courses, each with a workbook to keep.</h2>
        <p>Every course has a facilitator deck, a materials pack and a delegate workbook. Courses run at your venue or online.</p>
      </div>
      <div class="prose">
        <ol>
          <li>Building the operating and capital budget <em>(2 days)</em></li>
          <li>The MFMA budget cycle, end to end <em>(2 days)</em></li>
          <li>From budget to books to schedules <em>(2 days)</em></li>
          <li>UIFW, controls and the audit lens <em>(1 day)</em></li>
          <li>The monthly close and cash discipline <em>(1 day)</em></li>
          <li>Billing, collection and the revenue plan <em>(2 days)</em></li>
          <li>GRAP 17 lifecycle and the asset register <em>(2 days)</em></li>
          <li><strong>mSCOA in practice</strong> <em>(2 days)</em></li>
          <li><strong>Submission and rejection triage</strong> <em>(1 day)</em></li>
          <li>IDP, SDBIP and the performance chain <em>(2 days)</em></li>
          <li>Councillor finance oversight: asking the right questions <em>(1 day)</em></li>
        </ol>
        <p>Courses 8 and 9 are our specialist area: data strings and Treasury rejections, taught by people who fix them.</p>
      </div>
    </div>
  </section>

  <section class="mist">
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>For councillors: finance oversight in one day</h3>
        <p>New councillors vote on the budget and receive monthly and mid-year reports within months of taking office. The workshop:</p>
        <ul>
          <li>maps who does what: council, the mayor, the municipal manager, MPAC, the finance committee and the audit committee, and the line between oversight and interference;</li>
          <li>puts every statutory finance report on one calendar, with council's job for each;</li>
          <li>shows the three numbers that decide whether a budget is real;</li>
          <li>works through a mid-year report, an adjustments budget and an audit report in groups;</li>
          <li>leaves every councillor with a question bank and a personal action plan.</li>
        </ul>
        <p style="margin-top:12px">One day at your venue for up to 30 councillors, in plain language. Arranged through the Speaker's office.</p>
      </div>
      <div class="box">
        <h3>The 2027 budget clinics</h3>
        <p>Two practical two-day clinics, online, timed to the deadlines:</p>
        <ul>
          {clinics}
        </ul>
        <p style="margin-top:12px">Day 1 covers the process and the schedules; day 2 builds and checks the data string.</p>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>How every course works</h3>
        <ul>
          <li>Every exercise uses a made-up municipality, never a real budget or report.</li>
          <li>No figures that change every year on the slides: we show the current source in the room.</li>
          <li>The course teaches; it doesn't sell. No product pitch in the room.</li>
          <li>Delegates keep their workbook.</li>
        </ul>
      </div>
      <div class="box">
        <h3>What you receive</h3>
        <ul>
          <li>The course, at your venue or online</li>
          <li>A workbook for every delegate</li>
          <li>A before-and-after assessment and a signed attendance register</li>
          <li>A certificate of attendance for every delegate</li>
          <li>A short training report to the organiser within five working days</li>
        </ul>
        <p style="margin-top:12px">These are practical workshops. They are not credit-bearing qualifications and carry no CPD hours.</p>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap prose">
      <div class="eyebrow">Read first</div>
      <ul>
        <li><a href="/insights/ten-questions-for-councillors/">10 questions every councillor should be able to ask the finance system</a></li>
        <li><a href="/insights/why-treasury-rejects-a-data-string/">5 reasons Treasury rejects a data string, and how to avoid each one</a></li>
        <li><a href="/answers/mscoa-glossary/">mSCOA and municipal finance glossary</a></li>
      </ul>
    </div>
  </section>

""" + _HOW_TO_BUY.format(scope="Training is quoted per course and group size.",
                         subject="Training%20quotation", extra=""),
    },
    # ------------------------------------------------------------------ audit readiness
    {
        "slug": "audit-readiness",
        "nav": "audit",
        "title": "Financial statements and audit readiness for municipalities",
        "page_title": "Municipal annual financial statements and audit readiness, CA(SA)-led | Tiro Digital",
        "service_type": "Municipal financial statements and audit readiness",
        "date": "2026-12-22",
        "lede": "CA(SA)-led support for municipal annual financial statements, audit files, audit responses and action plans that close findings, so the audit confirms the work instead of finding it.",
        "body": _hero("Financial statements &amp; audit readiness", "So the audit confirms the work", "instead of finding it.",
                      "A Chartered Accountant (CA(SA)) leads our annual financial statements and audit readiness work. We help your team prepare statements, files and answers the auditors can follow, then close the findings that remain.",
                      "Audit%20readiness", "what-we-do", "What we do") + """

  <section id="what-we-do">
    <div class="wrap">
      <div class="head">
        <div class="eyebrow">What we do</div>
        <h2>From the trial balance to the closed finding.</h2>
      </div>
      <div class="chapters">
        <div><div><h3>Annual financial statements support</h3><p>GRAP-compliant statements from a reconciled trial balance: disclosure checks, notes that agree to the ledger, and a pre-audit (PAUD) data string that matches.</p></div></div>
        <div><div><h3>The audit file</h3><p>A cross-referenced file of the evidence behind every number, so an auditor can follow each figure back to its source.</p></div></div>
        <div><div><h3>Audit readiness reviews</h3><p>Pre-audit and internal-control reviews before the auditors arrive, including the registers of unauthorised, irregular, fruitless and wasteful expenditure.</p></div></div>
        <div><div><h3>Audit response</h3><p>Managing the auditors' requests and communications of findings during the audit, with answers built on evidence.</p></div></div>
        <div><div><h3>Audit action plans</h3><p>After the audit, a plan that gives every finding an owner, a fix and a date, followed up until the finding is closed.</p></div></div>
        <div><div><h3>Skills that stay behind</h3><p>Each year your team prepares more of the statements itself, with less help.</p></div></div>
      </div>
    </div>
  </section>

  <section class="mist">
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>Why CA(SA)-led matters</h3>
        <p>Our audit readiness work is led by a chartered accountant with an auditing background. Knowing how auditors test a number means our advice on the budget, the data string and the statements lines up with what the audit will look at.</p>
      </div>
      <div class="box">
        <h3>What we are not</h3>
        <ul>
          <li>We are not your auditor, and not registered auditors. The Auditor-General audits; we help you prepare and respond.</li>
          <li>We don't sign the statements. The municipal manager, as accounting officer, does.</li>
          <li>We never promise an audit outcome. We promise the work and the evidence behind it.</li>
        </ul>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap prose">
      <div class="eyebrow">Read first</div>
      <ul>
        <li><a href="/insights/audit-action-plans-that-work/">Audit findings don't fix themselves: building an action plan that works</a></li>
        <li><a href="/insights/clean-audit-is-not-financial-health/">A clean audit is not the same as good financial health</a></li>
      </ul>
    </div>
  </section>

""" + _HOW_TO_BUY.format(scope="Financial statements and audit work is quoted on scope.",
                         subject="Audit%20readiness%20quotation",
                         extra='<a class="btn btn-ghost" href="/health-check/">Start with a health check</a>'),
    },
]
