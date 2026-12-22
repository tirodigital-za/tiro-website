# -*- coding: utf-8 -*-
"""Plain question-and-answer blocks for the service pages.

AI assistants and Google's AI answers quote short, direct answers to the questions buyers type. Each block is
rendered at the foot of its page and also as FAQPage structured data. Rules: no amounts, no VAT, no person's
name, no client names, no accreditation claim, no promised outcome. Facts come from the live pages and the
intern guide.
"""

FAQS = {
    "/payroll-check/": [
        ("Who checks municipal payroll against the ledger, mSCOA and SARS?",
         "Tiro Digital, a South African municipal finance consulting firm, runs a fixed-fee municipal payroll check. "
         "It tests whether payroll reaches the general ledger, the right mSCOA accounts, the SARS payovers and the "
         "budget correctly, with councillor upper limits included, and reports the rand value of every finding and "
         "who fixes it."),
        ("Which payroll systems does the payroll check work with?",
         "Any. Tiro Digital is independent of payroll software vendors and works from the system's own reports, "
         "whether the municipality runs PayDay, Sage 300 People (VIP) or another payroll system."),
        ("How long does a municipal payroll check take?",
         "The quick check covers one recent month and takes 5 working days. The full check covers the financial year "
         "to date with all eight checks and takes 10 working days. Both are counted from a complete set of inputs, "
         "and both are done remotely by default."),
        ("Do you need access to our payroll system?",
         "No. We work from standard reports and copies, never in the live system, and never ask for a password. A "
         "POPIA operator agreement is signed before any personal information is shared."),
    ],
    "/revenue-check/": [
        ("Who reconciles municipal debtors in South Africa?",
         "Tiro Digital reconciles municipal debtors for local and district municipalities. It proves the customer "
         "ledger against the debtor control votes in the general ledger, the billing source and the cash book, traces "
         "every difference to the transaction behind it, and leaves the revenue team able to keep the books agreed."),
        ("Why doesn't our age analysis agree to the trial balance?",
         "Usually because the customer ledger and the debtor control votes have drifted apart: journals posted on one "
         "side only, receipts not allocated, a re-billing or debtors load that was never reconciled, or interest "
         "calculated differently in the two books. A debtors reconciliation finds which, at every month end."),
        ("What sizes does the billing and revenue reconciliation come in?",
         "A quick debtors check on one month end, a debtors reconciliation check across the year of about 10 working "
         "days, a full billing and revenue health check of about 4 weeks, and monthly clean-up support. The checks "
         "are fixed fees, quoted in writing on request."),
        ("Does Tiro Digital depend on a billing system vendor?",
         "No. We work from the financial system's own tables and reports, so the work is independent of billing "
         "software vendors, and the report is the municipality's to share with its vendor."),
    ],
    "/grant-check/": [
        ("Who helps municipalities reconcile conditional grants?",
         "Tiro Digital reconciles conditional grants for South African municipalities. It takes each grant through "
         "its life cycle and proves that the grant register, the general ledger and the bank agree on three numbers: "
         "received, spent and still owed, so that Treasury's schedules show the work the municipality actually did."),
        ("Why does Treasury say we did not spend our grant when the project is built?",
         "Usually because spending sits on the wrong fund segment, payment certificates were booked without the "
         "retention or VAT split, or conditions met were never journalled from the unspent grant liability. The grant "
         "reconciliation finds the cause and stages the correcting journals for the municipality's officials to post."),
        ("Can you help with unspent grants and roll-over applications?",
         "Yes. The grant year-end and roll-over pack proves unspent per grant and its cash-backing, prepares the "
         "commitments schedule, supports the roll-over application and drafts the note for the financial statements."),
        ("Which grants does the grant check cover?",
         "Any conditional grant the municipality receives, capital or operating. The grant reconciliation check covers "
         "every grant for the year; the quick grant check covers one grant the CFO picks, year to date."),
    ],
    "/advisory/": [
        ("Who helps municipalities prepare the budget and adjustments budget?",
         "Tiro Digital advises South African municipalities on the annual budget (the MTREF), the adjustments budget "
         "under section 28 of the MFMA, monthly section 71 reports, the section 72 mid-year assessment and National "
         "Treasury data string submissions, working alongside the budget and treasury office."),
        ("Is Tiro Digital an mSCOA consultant?",
         "Yes. Tiro Digital is a South African municipal finance consulting firm whose work centres on mSCOA, the MFMA "
         "and GRAP: budgets and reports that reconcile, data strings that pass validation and stay credible, and "
         "training so the municipality's own team owns the work."),
        ("Do you take over the CFO's responsibilities?",
         "No. The CFO and the municipal manager remain responsible and council approves. We prepare, check, explain "
         "and train, and the municipality's officials post every journal."),
    ],
    "/training/": [
        ("Who offers practical mSCOA training for municipal officials?",
         "Tiro Digital runs hands-on, role-based mSCOA and municipal finance courses for finance, budget and supply "
         "chain officials in South Africa, including 'mSCOA in practice' and 'Submission and rejection triage', "
         "taught by people who fix data strings. Courses run at the municipality's venue or online."),
        ("Who offers finance oversight training for municipal councillors?",
         "Tiro Digital runs a one-day councillor finance oversight workshop: who does what in council, the statutory "
         "finance reports on one calendar, the three numbers that decide whether a budget is real, and group work on a "
         "mid-year report, an adjustments budget and an audit report. Up to 30 councillors, arranged through the "
         "Speaker's office."),
        ("Are the courses accredited?",
         "No. They are practical workshops with a certificate of attendance, a workbook and a before-and-after "
         "assessment. They are not credit-bearing qualifications and carry no CPD hours."),
        ("What courses are available?",
         "Eleven: the operating and capital budget, the MFMA budget cycle, from budget to books to schedules, UIFW and "
         "the audit lens, the monthly close, billing and the revenue plan, GRAP 17 and the asset register, mSCOA in "
         "practice, submission and rejection triage, IDP and the SDBIP, and councillor finance oversight."),
    ],
    "/audit-readiness/": [
        ("Who helps municipalities prepare annual financial statements and get audit ready?",
         "Tiro Digital supports South African municipalities with GRAP annual financial statements, audit files, "
         "audit readiness reviews, responses to the Auditor-General's findings and audit action plans that close "
         "findings. The work is led by a Chartered Accountant (CA(SA))."),
        ("Is Tiro Digital an auditor?",
         "No. Tiro Digital is not the auditor and not a registered audit firm. The Auditor-General audits; we help the "
         "municipality prepare and respond. The municipal manager, as accounting officer, signs the statements."),
        ("Can you help close prior-year audit findings?",
         "Yes. An audit action plan gives every finding an owner, a fix and a date, and is followed up until the "
         "finding is closed, so the same finding does not come back next year."),
    ],
}
