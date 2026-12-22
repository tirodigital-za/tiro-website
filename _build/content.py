"""Page content for the generated pages. Plain HTML fragments.

House rules for anything written here:
- Principle, not figures that change yearly: no chart version numbers, no thresholds,
  no Rand limits. Name the law; tell the reader to confirm the current circular.
- No client, municipality or employer names. No demarcation codes.
- Company voice ("we"), South African English, no founder name.
- Every article ends with a START plan (below): four steps a municipality can do itself in the
  next month. It is the free method; the health check is the paid next step. Keep the steps
  practical and in-house: no figures that change yearly, no promise of a result.
- Tie each new article to something current (a deadline in the MFMA calendar, a new Treasury
  circular, a new policy) and say so in the opening paragraph.
"""

ARTICLES = [
    {
        "slug": "seven-steps-of-a-conditional-grant",
        "topic": "Grants",
        "title": "The seven steps of a conditional grant, and where municipalities lose money",
        "h1": "The seven steps of a conditional grant, <span>and where municipalities lose money.</span>",
        "lede": "A conditional grant is not income when it arrives. The seven steps from allocation to roll-over, the four places money is lost, and the monthly habit that makes year end a formality.",
        "date": "2026-12-12",
        "minutes": 5,
        "cta": "grant",
        "body": """
<p>In January the section 72 mid-year assessment will compare each municipality's grant spending with its plan, and slow spenders get warned. Very often the spending is fine and the books are not. A conditional grant is not income when it arrives: it is money the municipality holds for the purpose it was given for, until the work is done. Most grant problems come from treating it as income too early, or from losing track of one of its steps.</p>

<h2>The seven steps</h2>
<ol>
<li><strong>Allocation.</strong> The Division of Revenue Act (DoRA) or the provincial gazette names the grant and the amount. Use the exact name: it is how Treasury and the auditor will look for it.</li>
<li><strong>Receipt.</strong> The national or provincial department pays a tranche. The cash goes into the bank, and the ledger records a <strong>liability</strong>, unspent conditional grants. No revenue yet.</li>
<li><strong>Spending.</strong> The contractor's work is certified, the project management unit (PMU) is paid, stipends are paid. Each cost goes on the grant's own fund: capital work on the capital fund, running costs on the operating fund.</li>
<li><strong>Conditions met.</strong> Each month, the spending that meets the grant's conditions moves the same amount from the liability to grant revenue. This is the step Treasury reads to see how much you spent.</li>
<li><strong>Retentions.</strong> Part of each certificate is held back until the work is complete. It is part of the cost on the day the work is certified, even though it is paid later.</li>
<li><strong>Year end.</strong> What is left (cash received less conditions met) is the unspent grant. It must be backed by cash in the bank.</li>
<li><strong>Roll-over or surrender.</strong> Unspent money can be kept only if National Treasury approves a roll-over, backed by commitments and cash. Otherwise it must be returned, usually by withholding it from the equitable share.</li>
</ol>

<h2>Where the money is lost</h2>
<ul>
<li><strong>Step 2 skipped:</strong> the whole allocation goes straight to revenue. The financial statements overstate income and understate what is owed, and a roll-over application has nothing to stand on.</li>
<li><strong>Step 4 missing or cleared:</strong> the work is done but Treasury's schedules show nil spent. Next year's allocation and any roll-over are at risk. (More in <a href="/insights/treasury-says-we-did-not-spend-our-grant/">why the schedule can show nil</a>.)</li>
<li><strong>Step 3 on the wrong fund:</strong> capital work on an operating fund, or stipends on the equitable share. The grant looks underspent and the equitable share looks overspent.</li>
<li><strong>Step 6 not cash-backed:</strong> the unspent money was used for something else. That is an audit finding, and often a refused roll-over.</li>
</ul>

<h2>A monthly habit beats a year-end rescue</h2>
<p>One reconciliation per grant per month (grant register, bank and ledger), one conditions-met journal, and a look at Treasury's grant schedules after every upload. Year end then becomes a formality.</p>
""",
    },
    {
        "slug": "treasury-says-we-did-not-spend-our-grant",
        "topic": "Grants",
        "title": "\"Treasury says we didn't spend our grant.\" Why the schedule can show nil when the work is done",
        "h1": "\"Treasury says we didn't spend our grant.\" <span>Why the schedule can show nil when the work is done.</span>",
        "lede": "The bridge is built, the contractor is paid, and Treasury's grant schedule says nil. Usually the spending is real and one ledger entry is missing. Three ways it goes missing, and the fix.",
        "date": "2026-12-12",
        "minutes": 4,
        "cta": "grant",
        "body": """
<p>It is one of the most frustrating messages a CFO can receive, and January, when the mid-year assessment compares grant spending with the plan, is when it hurts most: the bridge is built, the contractor is paid, and Treasury's grant schedule says the grant is unspent. Usually the spending is real. What is missing is one ledger entry.</p>

<h2>How Treasury reads "spent"</h2>
<p>In the monthly data string, the unspent grant liability has separate parts: money <strong>received</strong>, and money <strong>transferred to revenue</strong> as conditions are met. Treasury's grant expenditure schedule reads the second part. If it is empty, the grant shows nil spent, however much was paid to contractors.</p>

<h2>Three ways the transfer goes missing</h2>
<ol>
<li><strong>The grant went straight to revenue.</strong> The receipt was recorded as income on day one. The liability never existed, so nothing was ever "transferred to revenue".</li>
<li><strong>The liability was "tidied up".</strong> Someone posted a journal to bring the unspent balance to nil, clearing the transferred-to-revenue part along with it. The balance looks tidy and the schedule shows nil.</li>
<li><strong>Both parts point to the same line.</strong> In the mapping between the ledger and the mSCOA chart, the receipt account and the conditions-met account were linked to the same item. Receipt and spending cancel out.</li>
</ol>

<h2>The fix</h2>
<ul>
<li>Keep both parts of the liability, receipts and transferred to revenue. Never clear the account to nil.</li>
<li>Post one conditions-met journal per grant per month, equal to the certified spending.</li>
<li>Check the mapping: each part must reach its own item in the chart.</li>
<li>After each upload, compare grant revenue in the financial performance schedule (C4) with spending in the grant expenditure schedule (SC7), grant by grant. They should agree.</li>
</ul>

<h2>Why it matters</h2>
<p>Treasury uses this data to judge spending performance, decide roll-overs and, in the end, set future allocations. A municipality that spends well but reports nil is treated as one that doesn't spend. The <a href="/insights/seven-steps-of-a-conditional-grant/">seven steps of a conditional grant</a> show where this entry sits in the life of a grant.</p>
""",
    },
    {
        "slug": "certificates-retentions-and-vat",
        "topic": "Grants",
        "title": "Payment certificates, retentions and VAT: how an infrastructure grant project should reach the ledger",
        "h1": "Payment certificates, retentions and VAT: <span>how a grant project should reach the ledger.</span>",
        "lede": "Most infrastructure grant spending enters the books through one document, the engineer's payment certificate. How to book it, five checks before you pay, and why VAT makes the schedules differ.",
        "date": "2026-12-12",
        "minutes": 5,
        "cta": "grant",
        "body": """
<p>As the year moves towards June, certificates and retentions on infrastructure projects pile up, and most grant spending, from the Municipal Infrastructure Grant (MIG) and others, enters the books through one document: the engineer's payment certificate. Get each certificate right and the grant almost reconciles itself. Get it wrong and the error repeats in the asset register, the grant register, the financial statements and Treasury's schedules.</p>

<h2>What a certificate says</h2>
<p>A payment certificate shows the value of work done to date, less what earlier certificates already paid, less the <strong>retention</strong> held back (a percentage set in the contract), plus VAT. The contractor then invoices that amount.</p>

<h2>How it should be booked</h2>
<ul>
<li><strong>The full value of work certified this time</strong> goes to work in progress on the project, on the grant's <strong>capital fund</strong>, with the function of the asset being built (roads, halls, water), not wherever the budget happens to sit.</li>
<li><strong>VAT</strong> goes to the input VAT account used for capital spending, not the general VAT control.</li>
<li><strong>The retention</strong> is credited to retentions payable. It is part of the asset's cost now, even though it is paid later.</li>
<li><strong>The net amount</strong> is the creditor, paid from the grant's bank account.</li>
</ul>

<h2>Five checks before you pay</h2>
<ol>
<li>Does the certificate name the same project as the invoice and the booking? Read the certificate, not the register.</li>
<li>Is it booked once? A certificate captured both as an expense and against a liability is paid twice on paper.</li>
<li>Is it paid from the right grant's bank account?</li>
<li>Is the retention accrued?</li>
<li>Is the VAT on the capital input VAT account?</li>
</ol>

<h2>Retentions paid in a later year</h2>
<p>When a retention is released, the payment is cash going out this year, but the cost belonged to the year the work was certified. Don't count it as this year's grant spending in the register. It shows in the cash flow's capital payments, not in this year's conditions met.</p>

<h2>Why VAT makes the schedules look different</h2>
<p>Treasury's capital funding schedule (C5) shows the asset cost without VAT, while grant revenue in C4 often follows the grant programme's own reporting, which includes VAT. The two then differ by about the VAT. That is expected, as long as you can show it.</p>
""",
    },
    {
        "slug": "one-grant-six-schedules",
        "topic": "Grants",
        "title": "One grant, six schedules: making \"transfers and subsidies\" make sense",
        "h1": "One grant, six schedules: <span>making \"transfers and subsidies\" make sense.</span>",
        "lede": "A grant appears in at least six places in Treasury's monthly schedules. What each one measures, six tests a finance team can run, and the other \"transfers and subsidies\" line that catches people out.",
        "date": "2026-12-12",
        "minutes": 5,
        "cta": "grant",
        "body": """
<p>Every month the provincial treasury reviews each municipality's data string, and grants are among the most visible items in it. A grant appears in at least six places in the monthly schedules. When they disagree, reviewers ask questions, and every question costs the finance team a day. They agree when each schedule is read for what it actually measures.</p>

<h2>What each schedule measures</h2>
<table>
<tr><th>Schedule</th><th>What it shows for grants</th></tr>
<tr><td>C4, revenue: transfers and subsidies</td><td>Equitable share plus grants earned (conditions met), operating and capital separately</td></tr>
<tr><td>C5, capital funding: transfers recognised</td><td>Capital spending funded by grants, <strong>without VAT</strong></td></tr>
<tr><td>C6, financial position: unspent conditional grants</td><td>Cash received less conditions met</td></tr>
<tr><td>C7, cash flow: receipts</td><td>Cash actually received per type of grant</td></tr>
<tr><td>C7, cash flow: capital assets</td><td>Capital payments in cash, <strong>with VAT</strong>, including retentions released</td></tr>
<tr><td>SC6 and SC7</td><td>Receipts and spending per grant</td></tr>
</table>

<h2>Six tests a finance team can run</h2>
<ol>
<li><strong>C5:</strong> capital spending equals capital funding every month. A gap usually means a capital project sits on an operating fund.</li>
<li><strong>C4 capital transfers against C5 grant funding:</strong> they differ by about the VAT. Any other gap needs a reason.</li>
<li><strong>SC7 spending equals C4 grant revenue,</strong> per grant.</li>
<li><strong>C7 grant receipts equal SC6 and the grant register.</strong> If C7 shows more operating grants than were actually transferred, other receipts are being labelled as a grant (<a href="/insights/revenue-in-the-monthly-data-string/">more on that here</a>).</li>
<li><strong>C6 unspent equals received less conditions met,</strong> and the cash on grant funds covers it.</li>
<li><strong>C7 capital payments exceed C5 capital spending</strong> by roughly the VAT and the retentions paid.</li>
</ol>

<h2>The other "transfers and subsidies"</h2>
<p>C4 has a transfers and subsidies line on the <strong>expenditure</strong> side too. It is for money the municipality gives away: to households, organisations or a municipal entity. It has nothing to do with grants received. Staff costs, PMU costs or contracted services mapped there show as spending against a nil budget, which reads as unauthorised expenditure.</p>

<h2>Past months stay as submitted</h2>
<p>Treasury keeps each month as it was uploaded. Fixing a mapping fixes the future; past months need a one-off correction in the current upload, with a note to the reviewer explaining why this month looks unusual.</p>
""",
    },
    {
        "slug": "capital-or-operating-grant-spending",
        "topic": "Grants",
        "title": "Capital or operating? Funds, functions and PMU costs in grant spending",
        "h1": "Capital or operating? <span>Funds, functions and PMU costs in grant spending.</span>",
        "lede": "Many grants have a capital side and an operating side. Putting each cost on the right fund, function and project decides whether the schedules make sense, and the adjustments budget is the time to line them up.",
        "date": "2026-12-12",
        "minutes": 4,
        "cta": "grant",
        "body": """
<p>February's <a href="/insights/adjustments-budget-what-it-can-fix/">adjustments budget</a> is the chance to line the budget up with where grant spending actually sits. Many grants have two sides: capital, for building assets, and operating, for running the project. Infrastructure grants allow a small share for the project management unit (PMU), and disaster grants can fund repairs or new structures. Putting each cost on the right side, and the right function, decides whether the schedules make sense.</p>

<h2>Capital or operating fund</h2>
<ul>
<li><strong>Contractor certificates for assets</strong> go on the grant's <strong>capital</strong> fund. If they sit on the operating fund, the capital funding schedule shows capital spending with no source of funding.</li>
<li><strong>PMU salaries and running costs</strong> go on the grant's <strong>operating</strong> fund. They are operating spending, not capital, and never "transfers and subsidies".</li>
<li><strong>Stipends</strong> (for example under a public works programme) go on that grant's fund, up to the amount received. On the equitable share they make the grant look unspent.</li>
</ul>

<h2>The function follows the asset</h2>
<p>A road belongs to road transport, a hall to community halls, a sports ground to sport and recreation, even if the whole grant budget was placed under planning and development. Book to the true function, then move the budget the same way in the adjustments budget. Until then the schedules show variances by function. That is honest, and it is explainable.</p>

<h2>Projects from templates</h2>
<p>When grant projects are set up from a template, check the project code on every line. Spending can land on unrelated projects copied from the template, and nobody notices until year end.</p>

<h2>A quick monthly check</h2>
<p>For each grant, list this month's spending by fund, function and project. Every line should be on the grant's own fund, the asset's function and a registered project. Anything else is a question for that day, not for year end.</p>
""",
    },
    {
        "slug": "unspent-grants-and-roll-overs",
        "topic": "Grants",
        "title": "Unspent grants and roll-overs: what to have ready before year end",
        "h1": "Unspent grants and roll-overs: <span>what to have ready before year end.</span>",
        "lede": "Municipalities lose grant money they meant to spend because the unspent balance was wrong, the cash wasn't there or the commitments couldn't be proven. What a roll-over needs, and why to start in April.",
        "date": "2026-12-12",
        "minutes": 4,
        "cta": "grant",
        "body": """
<p>Every year some municipalities lose grant money they had every intention of spending. Not because the projects stopped, but because the unspent balance was wrong, it wasn't backed by cash, or the roll-over application couldn't prove the commitments. The work for a roll-over starts months before 30 June.</p>

<h2>Get the unspent number right</h2>
<p>Unspent is <strong>cash received less conditions met</strong>. Not the allocation less spending: a tranche not yet paid isn't unspent money. Measure it per grant from the ledger, and check it against the grant register and the bank.</p>
<p>Watch for spending that doesn't belong to this year:</p>
<ul>
<li>retentions and fees from last year's certificates, paid this year;</li>
<li>certificates captured twice;</li>
<li>costs booked to the wrong grant or the wrong project.</li>
</ul>

<h2>Make sure the cash is there</h2>
<p>Unspent grants must be cash-backed. If the bank balance on the grant's funds is below the unspent liability, the money was used for something else. That is an audit finding, and it weakens any roll-over request.</p>

<h2>Prepare the roll-over evidence early</h2>
<p>A roll-over application needs:</p>
<ul>
<li>the unspent amount per grant, reconciled;</li>
<li>the commitments: signed contracts, appointment letters and certificates showing the work under way;</li>
<li>proof that the cash is available;</li>
<li>the submission date Treasury requires (check the current Division of Revenue Act and Treasury's circular for the year).</li>
</ul>
<p>Start in April, not August. By then the certificates are in, the contracts are known, and there is time to fix the ledger.</p>

<h2>If it's refused</h2>
<p>Unspent money that isn't rolled over must be returned, usually by withholding it from the next equitable share transfer. Budget for that, and find out why the application failed before the next year end.</p>
""",
    },
    {
        "slug": "interest-on-arrears",
        "topic": "Revenue",
        "title": "Interest on arrears: the number auditors argue about most",
        "h1": "Interest on arrears: <span>the number auditors argue about most.</span>",
        "lede": "Interest is where the policy, the billing system and the debt book meet. Five questions your policy must answer, the warning signs to check, and the one-page memo that settles the argument.",
        "date": "2026-12-11",
        "minutes": 4,
        "cta": "revenue",
        "body": """
<p>Municipal councils review the credit control and debt collection policy every year, usually alongside next year's budget, so the next few months are when the interest rules for the coming year are set. They deserve the attention: a municipality can be told in one audit that interest on arrears was not charged as the policy requires, and in the next that it was overstated and wrongly calculated. Both findings can be fair. Interest is where the policy, the billing system and the debt book meet, and small choices compound.</p>

<h2>Five questions your policy must answer</h2>
<p>Interest is only defensible if the credit control and debt collection policy, and the by-law behind it, answer these for each financial year:</p>
<ol>
<li><strong>What rate?</strong> A fixed rate, prime, or prime plus a margin?</li>
<li><strong>Simple or compound?</strong> Is interest charged on earlier interest?</li>
<li><strong>When does it start?</strong> From the due date, or a set number of days after it?</li>
<li><strong>Who is excluded?</strong> Organs of state, indigent households, accounts under an arrangement?</li>
<li><strong>Is there a cap?</strong> The common-law <em>in duplum</em> rule generally stops arrear interest growing once it equals the unpaid capital, and a policy may set a lower cap. Take legal advice on how it applies to your accounts.</li>
</ol>
<p>If the system charges something the policy doesn't say, the auditor will find it.</p>

<h2>Warning signs you can check today</h2>
<ul>
<li><strong>Interest charged this year is higher than the rates billed this year.</strong> Possible, but it needs an explanation.</li>
<li><strong>Interest on accounts with a nil valuation or a nil tariff.</strong> That is usually a set-up error.</li>
<li><strong>Interest on organs of state</strong> when the policy excludes them, or none when it includes them.</li>
<li><strong>A rate that changed mid-year</strong> without a council resolution behind it.</li>
</ul>

<h2>The one-page memo</h2>
<p>The best defence costs a day. Write one page per year: the policy clause, the rate used, simple or compound, and the exclusions. Then recalculate two real accounts by hand, one ordinary and one with a long arrears history, and show that they agree with the system. Put the memo in the audit file before the auditor asks.</p>

<h2>Make it configuration, not habit</h2>
<p>Interest rules should live in the system as settings taken from that year's policy, kept year by year, and shown on the statement. When the policy changes, the setting changes. Nobody should have to remember.</p>
""",
    },
    {
        "slug": "revenue-in-the-monthly-data-string",
        "topic": "Revenue",
        "title": "Not every rand in your bank is a grant: revenue in the monthly data string",
        "h1": "Not every rand in your bank is a grant: <span>revenue in the monthly data string.</span>",
        "lede": "Treasury builds your monthly cash flow from the data string, not the bank statement. How a receipts account can label your own revenue as grant money, and the quick test that shows it.",
        "date": "2026-12-11",
        "minutes": 4,
        "cta": "revenue",
        "body": """
<p>In January the section 72 mid-year assessment will compare the first six months of the year with the budget, and the cash flow it uses comes from the monthly data strings already submitted. National Treasury builds a municipality's monthly cash flow from the data string, not from the bank statement, so how each receipt is classified in the string decides what the cash flow says. Revenue errors show up there in ways that look like grant errors.</p>

<h2>The receipts account that labels everything</h2>
<p>Many municipalities run one bank account for receipts. If that account is linked to a single grant's fund, every rand paid into it is reported as that grant: rates collections, VAT refunds from SARS, refunds from suppliers and deposits nobody has allocated yet. The cash flow then shows operating grants received far above what was actually transferred. Meanwhile the property rates collected, the very money the municipality is trying to grow, hardly appear.</p>
<p><strong>The fix:</strong> classify each receipt by what it really is (its contra account), and correct the link at the source so that next month is right without hand work.</p>

<h2>Moving money to an investment is not a cash flow</h2>
<p>Moving money from the bank to a call account, or back, is neither income nor spending. If both sides carry a grant's fund, the schedules read one side as a grant received and the other as a payment reversed. Linking investment transfers to the non-funding transactions fund stops it.</p>

<h2>Rates billed only at year end</h2>
<p>If rates reach the ledger once a year, the monthly schedules show nil property rates revenue for eleven months, and Treasury notices. Billing monthly from the valuation roll fixes it, and gives the CFO a real collection rate every month.</p>

<h2>Unallocated deposits</h2>
<p>An unallocated deposit is a ratepayer who paid but whose statement still shows the debt, and revenue the municipality can't report properly. Age them and clear them every week.</p>

<h2>A quick test</h2>
<p>Compare operating grants received in your cash flow, year to date, with the grant register. If the cash flow is higher, something else is being labelled as a grant, and it is very likely your own revenue.</p>
""",
    },
    {
        "slug": "property-category-and-the-afs-note",
        "topic": "Revenue",
        "title": "The total is right and the AFS note is wrong: why the property category matters",
        "h1": "The total is right and the AFS note is wrong: <span>why the property category matters.</span>",
        "lede": "A billing run can produce exactly the right total and still be wrong, when properties are billed under the wrong category. How it happens, and the check that catches it before the next billing run.",
        "date": "2026-12-11",
        "minutes": 4,
        "cta": "revenue",
        "body": """
<p>Next year's rates and tariffs are set with the budget in the coming months, and each rate applies to a property category. That makes this a good time to check that billing actually follows the categories on the valuation roll, because a billing run can produce exactly the right total and still be wrong. It happens when properties are billed under the wrong category.</p>

<h2>How the category flows through the books</h2>
<p>Every property on the valuation roll has a category: residential, business, agricultural, state-owned, vacant land and so on. In the billing system each category has its own transaction code, and each code posts to its own revenue account and debtor control. From there the category reaches:</p>
<ul>
<li>the property rates note in the annual financial statements;</li>
<li>the debtors by category, and the impairment;</li>
<li>the property rates tables in the budget and monthly schedules sent to National Treasury.</li>
</ul>
<p>If state-owned property is billed on the vacant-land code, all three are wrong, even though the total agrees.</p>

<h2>How it goes wrong</h2>
<p>The usual cause is a spreadsheet in the middle. Someone exports the roll, works out the rates, and maps each category to a transaction code by hand to build the import file. One wrong row in that mapping table repeats on every property in the category, every year it is used.</p>

<h2>How to prevent it</h2>
<ul>
<li><strong>Let the roll pick the code.</strong> The category on the valuation roll should choose the transaction code automatically, through one mapping table kept in the system and approved once.</li>
<li><strong>Test the mapping before every billing run.</strong> For each category, total the billing by transaction code. Each category should land on its own code only.</li>
<li><strong>Reconcile by category, not only in total,</strong> at year end: roll value times the rate, less rebates, per category, against revenue per category.</li>
</ul>

<h2>A quick check</h2>
<p>Take last year's billing and group it by valuation roll category and transaction code. Any category spread over more than one code, or any code holding more than one category, is worth a question.</p>
""",
    },
    {
        "slug": "rebilling-property-rates-eight-rules",
        "topic": "Revenue",
        "title": "Re-billing years of property rates: eight rules before you press import",
        "h1": "Re-billing years of property rates: <span>eight rules before you press import.</span>",
        "lede": "When the audit finds rates were billed wrongly for years, the honest fix is to reverse and bill again. It is also one of the riskiest things you can do to a ledger. The rules that keep it safe.",
        "date": "2026-12-11",
        "minutes": 5,
        "cta": "revenue",
        "body": """
<p>If the audit report that has just come out found that property rates were billed wrongly for several years, the honest response is to reverse the old billing and bill again from the valuation roll. It is also one of the riskiest things a finance department can do to its ledger. Tens of thousands of lines go in, balances going back years change, and one wrong file can undo a year of work.</p>
<p>These are the rules we use.</p>

<h2>1. Never work on the live database first</h2>
<p>Restore a recent backup under a new name, on a server running the same or a newer database version (backups only restore forward). Load the files there first, and only there.</p>

<h2>2. Agree the "before" figures</h2>
<p>Before loading anything, count the lines and total the ledger on the copy. If a vendor built the files, their "before" figures must match yours to the cent. If they don't, you are not working on the same data, and nothing after that can be trusted.</p>

<h2>3. Check every file is the file that was sent</h2>
<p>Ask the vendor for a list of file fingerprints (SHA-256 hashes) and check them. It proves no file was changed or cut short on the way.</p>

<h2>4. Every reversal must point at the line it reverses</h2>
<p>A reversal labelled only with a year can reverse the wrong year, or the same year twice. A reversal that names the exact line it cancels can't.</p>

<h2>5. Prove the deletes before you delete</h2>
<p>Check that every line to be removed exists, belongs to the right account, date and amount, and has an exact general ledger twin. Then list the lines you are keeping that were allocated against lines you are removing: those allocations will be orphaned, and someone has to decide what happens to them.</p>

<h2>6. Make sure every code exists, including its reversal</h2>
<p>An import that uses a transaction code the system doesn't have will fail halfway or, worse, post to a default account. Every billing code needs its reversal twin set up before the load.</p>

<h2>7. Correct in the open year, and know what else changes</h2>
<p>Post the corrections in the current open period, never into a closed, audited year. The effect on earlier years is shown in the financial statements as a correction of a prior-period error (GRAP 3), agreed with the auditor. A re-billing also moves revenue, the accumulated surplus, often VAT and the figures already reported to National Treasury. These are decisions for the CFO and, where the financial statements are under audit, for the auditor. List the effects before you load. Don't let anyone discover them afterwards.</p>

<h2>8. Go live only with written approval</h2>
<p>Run the whole load a second time on a fresh copy of live, just before go-live, to catch anything posted since the first backup. Then load live with a full backup taken, users off the system and the CFO's approval in writing.</p>

<h2>After the load</h2>
<p>Rebuild the customer balances in the system (most financial systems keep a stored balance per customer), then run the age analysis, the trial balance, a sample of statements, the VAT report and a test billing run for the next month. If the test billing run fails, you have found out on a copy, not in front of ratepayers.</p>
""",
    },
    {
        "slug": "four-books-that-must-agree",
        "topic": "Revenue",
        "title": "Four books that must agree before your revenue is believable",
        "h1": "Four books that must agree <span>before your revenue is believable.</span>",
        "lede": "Debtors that agree to the trial balance are not the same as debtors that agree to the customers. Where the four revenue books drift apart, and the monthly test that keeps them together.",
        "date": "2026-12-11",
        "minutes": 4,
        "cta": "revenue",
        "body": """
<p>The audit reports for the year that ended on 30 June are now out, and for many municipalities receivables (the debtors figure) appear among the findings again. The finding usually starts with one question.</p>
<p>Ask a municipal CFO whether the debtors figure in the annual financial statements is right, and the answer is usually yes: it agrees to the trial balance. Ask whether it agrees to the customers' accounts, month by month, to the cent, and the room goes quiet. That second question is where most receivables findings start.</p>

<h2>The four books</h2>
<p>A municipality's revenue sits in four places at once:</p>
<ol>
<li><strong>The customer ledger:</strong> every bill, receipt, interest charge and write-off, per account. This is what the ratepayer sees on the statement.</li>
<li><strong>The debtor control votes in the general ledger:</strong> the totals the financial statements and the Treasury schedules are built from.</li>
<li><strong>The billing source:</strong> the valuation roll, the services on each account, the meter readings and the tariffs council approved.</li>
<li><strong>The cash book:</strong> what actually came into the bank.</li>
</ol>
<p>Revenue is credible when all four agree. Almost every finding in this area is one pair of them disagreeing.</p>

<h2>Why they drift apart</h2>
<p>The books don't drift apart in one big event. They drift through small, ordinary postings:</p>
<ul>
<li>An adjustment journal posted straight to a debtor control vote, without touching any customer account.</li>
<li>A transaction code set up to move a balance from one debtor control to another, so the customer moves but the total doesn't.</li>
<li>A rebate code that posts the wrong way round for a whole year.</li>
<li>New customers saved without a customer group, so their balances belong to no control vote at all.</li>
</ul>
<p>Each one is small on the day. After a few years nobody can explain the difference line by line, and the auditor can't rely on the debtors figure.</p>

<h2>The test is simple</h2>
<p>At each month end, add up the customer ledger and add up the debtor control votes. They should be equal. If they aren't, the difference is made of specific transactions, and each one has a batch number, a posting date and a capture date. Find them, and you can fix them.</p>
<p>Once someone has written the query, the test takes an hour. Doing it every month is what keeps a municipality out of trouble. Doing it for the first time after five years is a project.</p>

<h2>Where to start</h2>
<p>Start with the last month end. If the two totals agree, check the year end before it. If they don't, list the general ledger journals posted straight to the control votes this year: that list often explains a large part of the difference on its own. Then make the test a habit, with one line on the month-end checklist signed by the revenue manager.</p>
""",
    },
    {
        "slug": "draft-budget-by-31-march",
        "topic": "Budgeting",
        "title": "Draft budget by 31 March: what to start in February",
        "h1": "Draft budget by 31 March: <span>what to start in February.</span>",
        "lede": "The draft budget is tabled in March, but it is built in February. Four things to get right first, and one test to run before the mayor tables it.",
        "date": "2026-12-11",
        "minutes": 5,
        "body": """
<p>Section 16 of the Municipal Finance Management Act (MFMA) requires the mayor to table the annual budget in council at least 90 days before the budget year starts on 1 July: in practice, by 31 March. For councils elected in November 2026, it is their first full budget, and it is built in the same weeks as the <a href="/insights/mid-year-assessment-timeline/">section 72 mid-year assessment</a> and the <a href="/insights/adjustments-budget-what-it-can-fix/">adjustments budget</a>.</p>
<p>That leaves February as the month when the draft is actually built. A budget that is assembled in the last two weeks of March usually shows it: last year's figures plus a percentage, a payroll that doesn't match the staff establishment, and capital projects that will not start on time. Here are four things to start now.</p>

<h2>1. A baseline from what actually happened</h2>
<p>Start from the first six months' actual figures, not from last year's budget. The mid-year assessment has already done the work: it shows which revenue sources are collecting below budget, which votes are overspending and which projects are behind.</p>
<p><strong>Check:</strong> for each major revenue source and expenditure item, compare the full-year forecast from the mid-year assessment with the draft. Where the draft is higher, write down why it will be different next year.</p>

<h2>2. Payroll costed post by post</h2>
<p>Employee costs are usually the largest item in the operating budget, and they are easy to get wrong with a single percentage. Cost every filled post from the current payroll, add only the vacancies that are funded and planned to be filled, and budget councillor remuneration within the current upper limits.</p>
<p><strong>Check:</strong> the number of posts in the budget agrees to the approved staff establishment, and the payroll ledger agrees to the payroll system. We wrote about <a href="/insights/payroll-before-it-reaches-the-ledger/">where payroll goes wrong before it reaches the ledger</a>.</p>

<h2>3. Tariffs that start with the cost of supply</h2>
<p>Tariffs and the budget-related policies are tabled with the draft budget and go out for public comment with it. If next year's tariffs are set by adding a percentage to this year's, nobody can say whether a service covers its cost.</p>
<p><strong>Check:</strong> for water, electricity, sanitation and refuse, list the cost of supply (bulk purchases, losses, maintenance, staff and depreciation) and compare it with the revenue the proposed tariff will raise at your actual collection rate.</p>

<h2>4. Capital projects that are ready</h2>
<p>Only budget a project if it is linked to the IDP, its funding is confirmed and it can realistically start in the year. A project with no design, no procurement plan or unconfirmed grant funding becomes next year's underspending.</p>
<p><strong>Check:</strong> for each project, record the IDP reference, the funding source and when it will start. Phase the spending by month to that plan, not in <a href="/insights/twelve-equal-months-is-a-trap/">twelve equal months</a>.</p>

<div class="callout">A draft that misses 31 March does not only break a deadline. It shortens public consultation and leaves less time to fix what National Treasury and the provincial treasury find.</div>

<h2>Before the mayor tables it: the funding test</h2>
<p>Section 18 of the MFMA requires the budget to be funded from revenue that is realistically expected to be collected and from cash-backed accumulated funds. A budget can balance on paper and still fail this test, because billing is not collection.</p>
<p>Run the cash flow budget at the rate you actually collect, using the first six months as evidence, and check that the year ends with enough cash to cover your commitments. Use the macroeconomic assumptions in National Treasury's current budget circulars rather than your own.</p>

<h2>After tabling</h2>
<p>Once tabled, the budget is made public, the community is invited to comment and the budget is sent to National Treasury and the provincial treasury, together with its data string. Council must consider approving the budget at least 30 days before the year starts, so by the end of May. The months between tabling and approval are for consultation and corrections, not for building the budget for the first time.</p>
""",
    },
    {
        "slug": "payroll-before-it-reaches-the-ledger",
        "topic": "Payroll",
        "title": "Five places municipal payroll goes wrong before it reaches the ledger",
        "h1": "Five places payroll goes wrong <span>before it reaches the ledger.</span>",
        "lede": "The payroll can run perfectly and still post the wrong numbers. Five places to look before the mid-year review, the new budget and the SARS reconciliation.",
        "date": "2026-12-07",
        "minutes": 5,
        "cta": "payroll",
        "body": """
<p>Employee costs are usually the largest item in a municipal operating budget, and they are under more pressure than usual right now. Councils elected in November 2026 have new office-bearers on the payroll, the mid-year assessment in January will show whether employee costs are running ahead of budget, and next year's budget will be built largely from the current payroll.</p>
<p>Most payroll problems are not calculation errors. The payslips are right. What goes wrong is the journey from the payroll system to the general ledger, and from there into the data string. Here are five places to look.</p>

<h2>1. Posting rules nobody has opened since go-live</h2>
<p>A payroll system posts to the ledger through a table of rules: for each pay code, and often for each department, one account is debited and another credited. The rules are set up when the system is implemented and are rarely reviewed after that.</p>
<p>When a new allowance is added, a department is restructured or the chart of accounts changes, a rule can end up pointing at the wrong mSCOA item, the wrong function or the wrong control account. The payroll still balances. The ledger quietly doesn't, and the error repeats every month until someone looks.</p>

<h2>2. Control accounts that never clear</h2>
<p>Salary control and the third-party controls (PAYE, UIF, SDL, pension, medical aid, union fees) should clear after each payover. A balance that grows month after month is usually a symptom of the first problem: a deduction credited to one control account and paid out of another.</p>
<p>These balances are easy to carry forward and hard to explain at audit time. The longer they run, the harder they are to unpick.</p>

<h2>3. SARS figures that don't agree</h2>
<p>PAYE, UIF and SDL should be the same number in three places: the payroll, the monthly EMP201 return and the ledger. When they differ, the gap tends to surface at the EMP501 reconciliation, when it is harder and more expensive to fix.</p>

<h2>4. Councillors on the wrong scale</h2>
<p>Councillor pay is capped. Each year the Minister responsible for local government publishes upper limits for the salaries, allowances and benefits of council members, by position and by the municipality's grade, under the Remuneration of Public Office Bearers Act. After an election, every new office-bearer has to be loaded on the right position and the right limit, and the yearly notice often arrives after the financial year has started, with back pay to work out.</p>
<p>The MFMA's definition of irregular expenditure specifically includes spending that does not follow that Act, so payments above the upper limit are not a small matter. They are among the things the auditors test every year.</p>
<div class="callout">The payslips can all be right while the ledger, SARS and the budget are all wrong.</div>

<h2>5. A budget built on last year's payroll</h2>
<p>Employee costs are usually budgeted from the payroll, so a posting error in the payroll becomes an error in the budget: the cost lands on the wrong vote or item, and the budget's staff-cost supporting tables don't match what the payroll actually pays.</p>
<p>The same goes for the leave liability at year-end. A provision taken from payroll figures, rather than from leave days and pay rates, can be badly wrong in either direction.</p>

<h2>None of this needs a new system</h2>
<p>Every one of these is found the same way: compare the payroll with the ledger, pay code by pay code, for a recent month, and read the posting rules. It is worth doing at least once a year, and before every budget.</p>
""",
    },
    {
        "slug": "adjustments-budget-what-it-can-fix",
        "topic": "Budgeting",
        "title": "The adjustments budget: what it can fix, and what it can't",
        "h1": "The adjustments budget: <span>what it can fix, and what it can't.</span>",
        "lede": "February's adjustments budget is not a chance to rewrite the year. Section 28 of the MFMA says exactly what it may change.",
        "date": "2026-12-06",
        "minutes": 5,
        "body": """
<p>Once the <a href="/insights/mid-year-assessment-timeline/">section 72 mid-year assessment</a> has been tabled, many municipalities move straight into an adjustments budget. It is often treated as a second chance to rebuild the budget around what actually happened. It isn't. Section 28 of the Municipal Finance Management Act (MFMA) lists what an adjustments budget may do, and the Municipal Budget and Reporting Regulations set when each kind may be tabled.</p>
<p>Only the mayor may table an adjustments budget, and the accounting officer prepares it. Here is what it can and can't fix.</p>

<h2>What an adjustments budget can do</h2>
<ul>
  <li><strong>Reduce revenue that will not be collected.</strong> Where revenue is materially under-collected, the adjustments budget <em>must</em> bring the revenue and expenditure estimates down. This is the only change section 28 makes compulsory.</li>
  <li><strong>Add revenue that has become available.</strong> But only to revise or accelerate spending programmes that are already in the budget. New money is not a licence for new projects.</li>
  <li><strong>Move projected savings between votes.</strong> Savings expected in one vote can fund spending in another.</li>
  <li><strong>Correct errors</strong> in the annual budget.</li>
  <li><strong>Appropriate unforeseeable and unavoidable expenditure</strong> that the mayor authorised in an emergency, within the prescribed framework.</li>
  <li><strong>Roll over funds</strong> left unspent at the end of the previous year, where the under-spending could not reasonably have been foreseen when the budget was approved.</li>
  <li><strong>Authorise unauthorised expenditure</strong>, as one of the routes section 32 allows.</li>
</ul>

<h2>What it can't do</h2>
<ul>
  <li><strong>Raise rates or tariffs mid-year.</strong> Municipal taxes and tariffs may not be increased during the financial year, except where a financial recovery plan requires it.</li>
  <li><strong>Leave the budget unfunded.</strong> The adjusted budget must still be funded by realistic revenue and cash. Keeping spending at the original level while cutting the revenue estimate fails that test.</li>
  <li><strong>Fund new projects from additional revenue.</strong> Additional revenue may only revise or accelerate programmes that are already budgeted for.</li>
</ul>

<div class="callout">The compulsory change is the one most often skipped. Cutting revenue that will not be collected is uncomfortable, but a budget built on income that won't arrive is not funded.</div>

<h2>When each kind may be tabled</h2>
<ul class="timeline">
  <li><b>Any time: revenue falling short</b>A downward adjustment for under-collected revenue is not tied to the February window.</li>
  <li><b>After the mid-year assessment, by 28 February: the main adjustments budget</b>Additional revenue, shifts of savings between votes and corrections of errors go into one adjustments budget a year, tabled after the mid-year assessment and no later than the end of February.</li>
  <li><b>Within 60 days: new national or provincial allocations</b>When a national or provincial adjustments budget gives the municipality more money, the mayor tables an adjustments budget at the next council meeting, within 60 days.</li>
  <li><b>Within 60 days: emergency spending</b>Unforeseeable and unavoidable expenditure the mayor authorised must be appropriated in an adjustments budget within 60 days, or it becomes unauthorised expenditure.</li>
  <li><b>By 25 August: roll-overs</b>Unspent funds from the year that has ended are rolled over in an adjustments budget after year end, approved by 25 August.</li>
</ul>

<h2>Three mistakes to avoid</h2>
<ol>
  <li><strong>Budgeting to match what was already spent.</strong> Moving budget to wherever the money went makes the variances disappear, but council loses the very information it needs. Explain the variance first; adjust only for the reasons section 28 allows.</li>
  <li><strong>Forgetting the SDBIP.</strong> If the adjustments budget changes what will be delivered, the service delivery and budget implementation plan (SDBIP) targets must be revised too, and council approves those changes after the adjustments budget.</li>
  <li><strong>A data string that doesn't match the council item.</strong> The adjustments budget is also submitted to National Treasury as an mSCOA data string. It should agree, line for line, to the adjustments budget tables council approved. Check both before uploading, not after a rejection.</li>
</ol>

<p>A good adjustments budget is short. It deals with the revenue that won't arrive, the money that has, and the errors that need fixing, and it leaves the rest of the budget council approved in place.</p>
""",
    },
    {
        "slug": "why-treasury-rejects-a-data-string",
        "topic": "mSCOA data strings",
        "title": "5 reasons Treasury rejects a data string, and how to avoid each one",
        "h1": "5 reasons Treasury rejects a data string, <span>and how to avoid each one.</span>",
        "lede": "Most rejections come from a handful of avoidable errors. A pre-check costs minutes; a rejection costs days.",
        "date": "2026-12-02",
        "minutes": 5,
        "body": """
<p>Every month, municipalities upload their mSCOA data strings to National Treasury. When a file is rejected, the finance team loses days: finding the error, correcting it in the ledger, regenerating the file and uploading again, often against a deadline. The frustrating part is that most rejections trace back to the same small set of causes.</p>
<p>Here are the five we see most often, and what to check before you upload.</p>

<h2>1. Segments that are not on the current chart version</h2>
<p>The mSCOA chart is updated from time to time. National Treasury validates every string against the version that applies to the period you are submitting. A segment code that was valid last year, or that exists in your ERP but was never part of the chart, will fail.</p>
<p><strong>Check:</strong> confirm which chart version applies to the period, and that your ERP's chart master was updated to it. Look for codes that were added locally or retired in the latest version.</p>

<h2>2. Posting at a non-posting level</h2>
<p>The chart is a hierarchy. Only the lowest, posting-level accounts may carry transactions. Posting to a parent or heading level is one of the most common causes of rejection, and it usually comes from a manual journal or a mapping set up years ago.</p>
<p><strong>Check:</strong> run a list of every account used in the period and flag any that are not at posting level. Fix the mapping, not just the transaction, or it will be back next month.</p>

<h2>3. A string that does not balance</h2>
<p>Debits must equal credits, overall and in the ways the validation rules expect. An imbalance is often caused by an incomplete extract, a suspense account left out of the file, or a journal posted after the extract was taken.</p>
<p><strong>Check:</strong> reconcile the file total to the general ledger trial balance for the same period before you upload. If the two do not agree, the file is wrong.</p>

<h2>4. The wrong period or file type</h2>
<p>Each submission must carry the right period and the right file type for what is being reported: budget, adjustments budget, monthly actuals, or audited figures. A file built for the wrong period, or labelled as the wrong type, is rejected regardless of how good the data inside it is.</p>
<p><strong>Check:</strong> make the period and file type part of a short sign-off checklist, confirmed by a second person before every upload.</p>

<h2>5. Opening balances that do not follow last year's closing</h2>
<p>This year's opening balances must agree to last year's closing balances, and after the audit, to the audited figures. Differences come from late audit adjustments that were never carried forward, or from balances moved between accounts at year end.</p>
<p><strong>Check:</strong> compare opening balances line by line to the prior year's audited closing balances, and document every difference with a reason.</p>

<div class="callout">Acceptance is not the same as credibility. A file can pass every validation rule and still not reconcile to your annual financial statements.</div>

<h2>A simple pre-upload routine</h2>
<ol>
  <li>Confirm the chart version, the period and the file type.</li>
  <li>Reconcile the file total to the trial balance.</li>
  <li>List accounts used and flag anything not at posting level.</li>
  <li>Compare opening balances to last year's audited closing.</li>
  <li>Keep the evidence of each check with the submission.</li>
</ol>
<p>None of these steps needs special software. They need a routine, an owner and a second pair of eyes.</p>
""",
    },
    {
        "slug": "mid-year-assessment-timeline",
        "topic": "MFMA reporting",
        "title": "The section 72 mid-year assessment, on one timeline",
        "h1": "The section 72 mid-year assessment, <span>on one timeline.</span>",
        "lede": "25 January comes fast. Close December cleanly and the mid-year assessment almost writes itself.",
        "date": "2026-12-02",
        "minutes": 4,
        "body": """
<p>Halfway through every financial year, the municipal accounting officer must assess how the municipality has performed in the first six months. It is one of the most important reports of the year: it tests whether the budget is still realistic and decides whether an adjustments budget is needed.</p>
<p>The deadlines are fixed in the Municipal Finance Management Act (MFMA), and they arrive straight after the December holidays. Here is the timeline on one page.</p>

<ul class="timeline">
  <li><b>December: close the first six months cleanly</b>Reconcile bank, debtors, creditors and the payroll. Post the accruals. Clear suspense accounts. Upload a December data string that reconciles to the ledger.</li>
  <li><b>By 25 January: the assessment is submitted</b>Under section 72 the accounting officer assesses the budget, service delivery performance and the past year's annual report, and submits the assessment to the mayor, National Treasury and the provincial treasury.</li>
  <li><b>By 31 January: tabled in council</b>The mayor must table the mid-year assessment in council.</li>
  <li><b>February: an adjustments budget, only if needed</b>If the assessment shows the budget needs to change, an adjustments budget follows. It is a consequence of the assessment, not an automatic step.</li>
</ul>

<h2>What the assessment must cover</h2>
<ul>
  <li><strong>Budget performance:</strong> revenue and expenditure against the budget for the first half, by vote, with the reasons for material variances.</li>
  <li><strong>Service delivery performance:</strong> progress against the targets in the service delivery and budget implementation plan (SDBIP).</li>
  <li><strong>The past year's annual report:</strong> progress on resolving the problems it identified, including audit findings.</li>
  <li><strong>Recommendations:</strong> whether an adjustments budget is needed, and whether projections or targets should be revised.</li>
</ul>

<div class="callout">The assessment is only as good as the December close. Every unreconciled balance becomes a variance you have to explain.</div>

<h2>Three things that make January easier</h2>
<ol>
  <li><strong>Phase the budget realistically.</strong> If the original budget was split into twelve equal months, the half-year comparison is full of "timing differences" that hide the real problems.</li>
  <li><strong>Agree the variance explanations early.</strong> Ask each budget holder for their explanations in the first week of January, not the night before submission.</li>
  <li><strong>Check the data string against the report.</strong> The figures in the assessment should agree to the data string you submitted for December. Treasury will compare them.</li>
</ol>
""",
    },
    {
        "slug": "twelve-equal-months-is-a-trap",
        "topic": "Budgeting",
        "title": "Twelve equal months is a trap: phase the budget to the plan",
        "h1": "Twelve equal months is a trap. <span>Phase the budget to the plan.</span>",
        "lede": "If the contractor starts in November, so should the money. Otherwise every month brings another timing difference.",
        "date": "2026-12-02",
        "minutes": 4,
        "body": """
<p>When the budget is loaded into the financial system, each line has to be split across the twelve months of the year. The quickest way is to divide by twelve. It is also one of the most expensive shortcuts in municipal finance, because it quietly breaks every monthly report that follows.</p>

<h2>Why equal months cause trouble</h2>
<p>Very little in a municipality happens evenly. Capital projects follow a procurement process: specification, tender, evaluation, appointment, then construction. Revenue has seasonal patterns. Some grants arrive in tranches. Bulk purchases follow consumption.</p>
<p>If the budget assumes one twelfth every month, the monthly section 71 reports show large underspending early in the year and overspending later. Each variance needs an explanation, and the explanation is nearly always the same: "timing". After a few months nobody reads the variances any more, and the real problems hide behind the noise.</p>

<div class="callout">A variance report that is always explained by "timing" is a report nobody can use.</div>

<h2>How to phase properly</h2>
<ul>
  <li><strong>Capital:</strong> phase each project to its procurement plan. If the contractor is expected on site in November, the spending starts in November.</li>
  <li><strong>Grants:</strong> phase spending to the conditions and the expected payment schedule, so under-spending is visible early enough to act on.</li>
  <li><strong>Revenue:</strong> use the pattern of previous years, adjusted for known changes such as tariff increases or new developments.</li>
  <li><strong>Operating expenditure:</strong> salaries are fairly even; repairs, bulk purchases and contracted services often are not.</li>
</ul>

<h2>Link it to the SDBIP</h2>
<p>The MFMA requires a service delivery and budget implementation plan (SDBIP) with monthly projections of revenue and expenditure. Those projections should be the same numbers loaded into the system. When the SDBIP and the system phasing disagree, the municipality is reporting against two different plans.</p>

<h2>The payoff</h2>
<p>With realistic phasing, a variance means something. Budget holders can be asked a real question in month three instead of month nine. The mid-year assessment becomes a check on a plan, not an exercise in explaining arithmetic, and any adjustments budget is based on evidence.</p>
""",
    },
    {
        "slug": "clean-audit-is-not-financial-health",
        "topic": "Oversight",
        "title": "A clean audit is not the same as good financial health",
        "h1": "A clean audit is not the same as <span>good financial health.</span>",
        "lede": "Compliance is the floor. Councils also need to know: is the budget cash-backed, are suppliers paid on time, is spending on track?",
        "date": "2026-12-02",
        "minutes": 4,
        "body": """
<p>A clean audit opinion is a real achievement. It means the financial statements are fairly presented, the performance information is useful and reliable, and there were no material findings on compliance with legislation. It deserves to be celebrated.</p>
<p>But an audit opinion looks backwards and asks whether the books tell the truth. It does not tell a council whether the municipality can pay its bills next quarter. A municipality can have a clean audit and still be in financial difficulty.</p>

<h2>Three questions every council should be able to answer</h2>

<h3>1. Is the budget cash-backed?</h3>
<p>The MFMA requires the budget to be funded from realistically anticipated revenue and cash. A budget can balance on paper, with revenue equal to expenditure, while the revenue that funds it is never collected. When collection falls short, the cash runs out before the year does.</p>
<p><strong>Ask:</strong> how much of the billed revenue are we actually collecting, and does the cash flow budget still work at that rate?</p>

<h3>2. Are suppliers paid within 30 days?</h3>
<p>The MFMA requires that money owed by the municipality is paid within 30 days of receiving the invoice, unless otherwise prescribed. Late payment is one of the earliest visible signs of cash stress, and it hurts local businesses directly.</p>
<p><strong>Ask:</strong> what share of invoices were paid within 30 days last month, and what is the value of creditors older than 30 days?</p>

<h3>3. Is spending on track?</h3>
<p>Under-spending on capital and conditional grants can be as serious as over-spending. Unspent grants may have to be returned, and delayed infrastructure means delayed services.</p>
<p><strong>Ask:</strong> how does year-to-date spending compare to the phased budget, and which projects are behind?</p>

<div class="callout">The audit opinion tells you whether the numbers are true. Financial health is about what the numbers say.</div>

<h2>Where to find the answers</h2>
<p>Most of this information is already in the monthly section 71 reports and the supporting schedules. The challenge is usually presentation: the figures are there, but not in a form a councillor can read in five minutes. A one-page monthly summary with the three questions above, and a trend for each, is often more useful to oversight than a long report.</p>
""",
    },
    {
        "slug": "audit-action-plans-that-work",
        "topic": "Audit",
        "title": "Audit findings don't fix themselves: building an action plan that works",
        "h1": "Audit findings don't fix themselves. <span>Build an action plan that works.</span>",
        "lede": "An owner for every finding, a real date, and evidence on file. Then track it monthly, not just before the next audit.",
        "date": "2026-12-02",
        "minutes": 4,
        "body": """
<p>Every year the Auditor-General's report lists findings, and every year municipalities prepare an audit action plan to address them. Yet many of the same findings appear again the following year. The plan existed; it just did not change anything.</p>
<p>The difference between an action plan that works and one that does not usually comes down to four things.</p>

<h2>1. An owner for every finding</h2>
<p>Not a department, a person. "Finance" cannot be held accountable; the manager responsible for the asset register can. Where a finding crosses departments, name one owner who co-ordinates the others.</p>

<h2>2. A date, not "ongoing"</h2>
<p>"Ongoing" means never. Each action needs a realistic completion date, and large actions should be broken into steps with their own dates. Plan to finish before the auditors arrive, with time to test the fix.</p>

<h2>3. Fix the cause, not the symptom</h2>
<p>If the finding is that payments were made without proper approval, correcting last year's files does not stop it happening again. Ask why it happened: a missing control, an unclear process, a system setting, a skills gap. The action should address that cause.</p>

<h2>4. Evidence on file</h2>
<p>An action is complete when there is evidence that it was done and that it works: a signed policy, a reconciliation with review sign-off, a system report, a training record linked to a changed result. Store the evidence with the plan so it is ready when the auditors ask.</p>

<div class="callout">Track the plan every month, at management level, with the same seriousness as the budget.</div>

<h2>Make it part of the monthly rhythm</h2>
<ul>
  <li>Review progress at a monthly management meeting, finding by finding.</li>
  <li>Report progress to the audit committee and to council's oversight structures.</li>
  <li>Have internal audit test selected "completed" actions before the external audit starts.</li>
  <li>Report on progress in the mid-year assessment, which must already cover issues raised in the annual report.</li>
</ul>
<p>The MFMA expects municipalities to address the issues raised by the Auditor-General. A plan that is tracked monthly, with real owners and evidence, is how that expectation becomes a better result.</p>
""",
    },
    {
        "slug": "ten-questions-for-councillors",
        "topic": "Councillors",
        "title": "10 questions every councillor should be able to ask the finance system",
        "h1": "10 questions every councillor should be able to <span>ask the finance system.</span>",
        "lede": "Good oversight starts with the right questions. Save this list for your next finance committee.",
        "date": "2026-12-02",
        "minutes": 5,
        "body": """
<p>Councillors carry the responsibility for oversight of municipal finances, often without a finance background. You do not need to be an accountant to ask good questions. You need to know which questions matter, and to expect clear answers.</p>
<p>Here are ten questions a well-run finance system should be able to answer quickly.</p>

<h2>Spending against the budget</h2>
<ol>
  <li><strong>Is any vote over its budget?</strong> Spending more than a vote's approved budget is unauthorised expenditure. It should be visible early, not discovered at year end.</li>
  <li><strong>Was anything spent without a budget?</strong> Spending on something council never budgeted for is also unauthorised. Ask whether the system blocks it or only reports it afterwards.</li>
  <li><strong>Is money being spent too fast?</strong> Compare year-to-date spending to the phased budget. Spending well ahead of plan can mean the money runs out before the year does.</li>
</ol>

<h2>Cash and creditors</h2>
<ol start="4">
  <li><strong>Is the budget cash-backed?</strong> A budget that balances on paper is not enough. Is the revenue that funds it actually being collected?</li>
  <li><strong>Are suppliers paid within 30 days?</strong> The MFMA expects payment within 30 days of receiving an invoice. Late payment is an early warning sign of cash stress.</li>
</ol>

<h2>Trust in the numbers</h2>
<ol start="6">
  <li><strong>Are these the raw figures, untouched?</strong> Reports should come straight from the financial system, not from a spreadsheet adjusted along the way.</li>
  <li><strong>Which ward got what?</strong> Capital spending should be traceable to where it was spent, so council can see how resources are shared.</li>
  <li><strong>Is the project built, not just paid?</strong> Payment certificates and physical progress should agree. Ask for both.</li>
  <li><strong>What does each service really cost?</strong> Knowing the full cost of water, electricity or refuse removal is the basis for fair tariffs and sound decisions.</li>
  <li><strong>Who approved, and who acted for whom?</strong> Every approval should be traceable to a person with the authority to give it, including when someone was acting in a role.</li>
</ol>

<div class="callout">If a question takes weeks to answer, that is itself an answer worth discussing.</div>

<h2>Using the list</h2>
<p>Bring two or three of these to each finance committee rather than all ten at once. Ask for the answer to be shown, not just stated, and for the same view to be included in the monthly report from then on. Over a term of office, those small requests change what the administration reports, and how well council can oversee it.</p>
""",
    },
]


# The free method at the end of each article: (heading, [(when, what), ...]).
START = {
    "seven-steps-of-a-conditional-grant": ("Start this month", [
        ("Week 1: the register", "List every grant for this year with its exact DoRA or gazette name, the allocation and the tranches received to date."),
        ("Week 2: three numbers", "For each grant, compare receipts in the register, the bank and the ledger, and write down any difference."),
        ("Week 3: conditions met", "Check that a conditions-met journal was posted every month this year, equal to the certified spending."),
        ("Week 4: the cash", "Compare each grant's unspent balance with the cash available to back it, and raise any shortfall with the CFO now."),
    ]),
    "treasury-says-we-did-not-spend-our-grant": ("Start this month", [
        ("Week 1: the schedule", "For each grant, compare spending in the latest SC7 with the certified spending in the grant register."),
        ("Week 2: the liability", "Check that the unspent grant liability still has its two parts, receipts and transferred to revenue, and that neither was cleared."),
        ("Week 3: the mapping", "Confirm the receipt and conditions-met accounts map to different items in the mSCOA chart."),
        ("Week 4: the habit", "Post the missing conditions-met journals in the current month and add the C4 to SC7 comparison to the checklist for every upload."),
    ]),
    "certificates-retentions-and-vat": ("Start this month", [
        ("Week 1: three certificates", "Take three recent certificates and trace each one to its invoice, booking, payment and retention."),
        ("Week 2: once only", "List the certificates captured both as an expense and against a liability, and the ones paid from the wrong grant's account."),
        ("Week 3: retentions and VAT", "Check that every retention is accrued and that VAT on capital certificates sits on the capital input VAT account."),
        ("Week 4: before payment", "Add the five checks to the payment approval for every certificate, signed by the person who approves it."),
    ]),
    "one-grant-six-schedules": ("Start this month", [
        ("Week 1: C5", "For the latest month, compare capital spending with capital funding in C5, and list the projects behind any gap."),
        ("Week 2: C4 and SC7", "Compare grant revenue in C4 with spending in SC7, grant by grant, and explain every difference other than VAT."),
        ("Week 3: receipts and unspent", "Agree C7 grant receipts to SC6 and the grant register, and C6 unspent to cash received less conditions met."),
        ("Week 4: the expenditure line", "Check what is mapped to transfers and subsidies on the expenditure side, and move anything that isn't money given away."),
    ]),
    "capital-or-operating-grant-spending": ("Start this month", [
        ("Week 1: by fund", "List this year's spending for each grant by fund, and find capital work on an operating fund or stipends on the equitable share."),
        ("Week 2: by function", "Compare the function each grant project is booked to with the asset it builds."),
        ("Week 3: by project", "Check the project code on every grant line, especially projects set up from a template."),
        ("Week 4: the adjustments budget", "Move the budget to the true fund and function in the adjustments budget, with a short note for council on why."),
    ]),
    "unspent-grants-and-roll-overs": ("Start this month", [
        ("Week 1: the number", "Calculate unspent per grant as cash received less conditions met, and agree it to the register and the bank."),
        ("Week 2: this year's spending only", "Remove last year's retentions and fees, double-captured certificates and costs on the wrong grant from this year's spending."),
        ("Week 3: the cash", "Compare the cash on each grant's funds with its unspent liability, and raise any shortfall with the CFO."),
        ("Week 4: the evidence file", "Start a roll-over file per grant: contracts, appointment letters, certificates and the cash proof, ready before year end."),
    ]),
    "interest-on-arrears": ("Start this month", [
        ("Week 1: the policy", "Read this year's credit control policy and by-law and write down the rate, simple or compound, the start date, the exclusions and any cap."),
        ("Week 2: the system", "Compare each of those answers with the interest settings in the billing system, and list every difference."),
        ("Week 3: two accounts by hand", "Recalculate interest on one ordinary account and one with a long arrears history, and check both against the system."),
        ("Week 4: the memo", "Write the one-page memo for the audit file, and raise any policy gaps for the review that goes to council with next year's budget."),
    ]),
    "revenue-in-the-monthly-data-string": ("Start this month", [
        ("Week 1: the quick test", "Compare operating grants received in the year-to-date cash flow with the grant register, and write down the difference."),
        ("Week 2: the receipts account", "Check which fund the receipts bank account is linked to, and list the kinds of receipt that pass through it."),
        ("Week 3: investments and deposits", "Check how transfers to and from investment accounts are classified, and age the unallocated deposits."),
        ("Week 4: fix at the source", "Correct the links in the system before the next month's string, so the fix doesn't depend on manual corrections."),
    ]),
    "property-category-and-the-afs-note": ("Start this month", [
        ("Week 1: the quick check", "Group last year's billing by valuation roll category and transaction code, and list any category on more than one code."),
        ("Week 2: the mapping", "Find where the category-to-code mapping lives, in the system or in a spreadsheet, and who last changed it."),
        ("Week 3: by category", "For each category, compare roll value times the rate, less rebates, with the revenue posted, and explain the differences."),
        ("Week 4: lock it in", "Move the mapping into the system, have it approved, and add the category test to the checklist for every billing run."),
    ]),
    "rebilling-property-rates-eight-rules": ("Start this month", [
        ("Week 1: the copy", "Restore a recent backup under a new name on a test server, and agree the line count and ledger total with whoever is building the files."),
        ("Week 2: the codes and the deletes", "Check every transaction code in the files exists with its reversal, and prove every line to be removed against the ledger."),
        ("Week 3: the effects", "Write down what the load changes: revenue, the accumulated surplus, VAT and the figures already reported, and agree the treatment with the CFO and the auditor."),
        ("Week 4: the rehearsal", "Run the full load on the copy, then the age analysis, trial balance, statements and a test billing run, before anyone asks for live."),
    ]),
    "four-books-that-must-agree": ("Start this month", [
        ("Week 1: the last month end", "Total the customer ledger and the debtor control votes at the last month end, and write down the difference, even if it is zero."),
        ("Week 2: the journals", "List every general ledger journal posted straight to a debtor control vote this year, with its batch number, date and who captured it."),
        ("Week 3: the customers with no home", "List customer accounts with no customer group, and the transaction codes that move balances between debtor controls."),
        ("Week 4: make it a habit", "Add the ledger-to-control test to the month-end checklist, signed by the revenue manager, with any difference explained."),
    ]),
    "draft-budget-by-31-march": ("Start this month", [
        ("Week 1: build the baseline", "Take the full-year forecast from the mid-year assessment for every major revenue source and expenditure item, and use it as the starting point for the draft."),
        ("Week 2: cost the payroll", "Cost every filled post from the payroll, add only funded vacancies, and agree the number of posts to the approved staff establishment."),
        ("Week 3: cost of supply", "For each trading service, list what it costs to supply and what the proposed tariff raises at your actual collection rate."),
        ("Week 4: projects and the funding test", "Keep only capital projects with an IDP link, confirmed funding and a start date, then run the cash flow budget at your actual collection rate."),
    ]),
    "payroll-before-it-reaches-the-ledger": ("Start this month", [
        ("Week 1: list the control accounts", "Pull the balances of salary control and every third-party control for the last three months. Mark any that don't clear."),
        ("Week 2: a three-way SARS check", "For last month, agree PAYE, UIF and SDL between the payroll, the EMP201 and the ledger."),
        ("Week 3: read the posting rules", "Print the payroll system's ledger set-up for your largest pay codes, and check each debit and credit account against your chart."),
        ("Week 4: councillors and the budget", "List each office-bearer position against the current upper limit, and compare year-to-date employee costs to the budget by vote."),
    ]),
    "adjustments-budget-what-it-can-fix": ("Start this month", [
        ("Week 1: find the revenue that won't arrive", "List the revenue lines collecting well below budget. Use cash received, not the billing report."),
        ("Week 2: give every change its ground", "Next to each proposed change, write which ground in section 28 it relies on. A change with no ground comes out."),
        ("Week 3: test that it is still funded", "Run the cash flow at the rate you are actually collecting, and list the SDBIP targets that will have to move."),
        ("Week 4: check the string against the tables", "Before upload, agree the adjustments data string line by line to the tables council will approve."),
    ]),
    "why-treasury-rejects-a-data-string": ("Start this month", [
        ("Week 1: count your repeats", "Pull the results of your recent submissions. List every rejection reason and how often it came back."),
        ("Week 2: fix the cause, with a name on it", "Give each repeat error an owner, and fix the mapping or chart master behind it, not only the transaction."),
        ("Week 3: write the routine down", "Turn the five pre-upload checks into a one-page checklist, signed by a second person."),
        ("Week 4: use it on the next upload", "Run the checklist on the next monthly string and file the evidence with the submission."),
    ]),
    "mid-year-assessment-timeline": ("Before 25 January", [
        ("This week: own the December close", "Agree the close checklist, and the person responsible for each reconciliation, before the office closes."),
        ("Before the holidays: ask for explanations", "Send every budget holder their half-year variances and the date their explanations are due."),
        ("First week of January: one template", "Collect SDBIP progress and progress on last year's audit findings in the same template."),
        ("Before submission: tie it to December", "Agree the figures in the draft assessment to the December data string you submitted."),
    ]),
    "twelve-equal-months-is-a-trap": ("Start this month", [
        ("Week 1: find the flat lines", "Run a report of every budget line split evenly over twelve months, and rank them by value."),
        ("Week 2: ask the project managers", "For each capital project, get the month the contractor is expected on site from the procurement plan."),
        ("Week 3: re-phase the big ones", "Re-phase the largest lines and the grants, and compare them to the SDBIP's monthly projections."),
        ("Week 4: make it the rule", "Agree which changes go into the SDBIP revision after the adjustments budget, and make realistic phasing a rule for next year's budget."),
    ]),
    "clean-audit-is-not-financial-health": ("Start this month", [
        ("Week 1: the collection rate", "Work out how much of last month's billing was actually collected in cash, and test the cash flow budget at that rate."),
        ("Week 2: the 30-day test", "Find the share of invoices paid within 30 days last month, and the value of creditors older than 30 days."),
        ("Week 3: spending against the plan", "Compare year-to-date capital and grant spending to the phased budget, and list the projects that are behind."),
        ("Week 4: one page for council", "Put the three answers on one page, each with a trend, and table it at the next finance committee."),
    ]),
    "audit-action-plans-that-work": ("Start this month", [
        ("Week 1: names and dates", "Check every finding in the plan has one named person and a real date. Replace every \"ongoing\"."),
        ("Week 2: the repeat findings", "For each finding that came back from last year, write its cause in one line and the action that removes it."),
        ("Week 3: decide the evidence", "For each action, decide what proves it is done and works, and where that evidence will be filed."),
        ("Week 4: put it on the agenda", "Add the plan to the monthly management meeting, and ask internal audit which completed actions they will test."),
    ]),
    "ten-questions-for-councillors": ("Before your next finance committee", [
        ("Pick two", "Choose two questions from the list that matter most in your municipality right now."),
        ("Ask in writing", "Send them to the committee secretary ahead of the meeting, so the answer can be prepared."),
        ("Ask to be shown", "At the meeting, ask for the answer to be shown from the financial system, not only stated."),
        ("Make it permanent", "Ask for the same view to be added to the monthly report from then on."),
    ]),
}

_FEE_NOTE = "One fixed fee, quoted and agreed in writing before we start. Not hourly: if the inputs are complete, the fee does not move."

HEALTH_CHECK = {
    "title": "mSCOA data string health check",
    "page_title": "mSCOA data string health check | Tiro Digital",
    "date": "2026-12-22",
    "lede": "A fixed-fee diagnostic that shows what National Treasury will reject, and what the auditors will find, in your mSCOA data string. Report in 10 working days.",
    "body": f"""  <section class="page-hero on-dark">
    <div class="wrap">
      <div class="eyebrow">Fixed-fee diagnostic</div>
      <h1>Accepted by Treasury <span>is not the same as credible.</span></h1>
      <p class="lead">Our data string health check measures the gap between a file that passes validation and data that reconciles, before the Auditor-General does. One clear report, a fix list with owners, in 10 working days.</p>
      <div class="ctas">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject=Data%20string%20health%20check">Book a health check</a>
        <a class="btn btn-ghost" href="#what-you-get">What you receive</a>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap grid2" style="align-items:start">
      <div class="prose">
        <div class="eyebrow">The problem</div>
        <h2 style="margin-top:12px">Your upload was accepted. So why don't the schedules tie?</h2>
        <p>National Treasury's validation checks format and segment rules. It does not check that your transaction chains are complete, that every item lands in a schedule, or that this year follows on from last year.</p>
        <p>That is why a municipality can have no rejections and still find that the cash flow statement doesn't balance, capital spending is missing from a schedule, or the debtors book won't tie to the financial statements. That gap is where audit findings start.</p>
      </div>
      <div class="box">
        <h3>Signs you need one</h3>
        <ul>
          <li>Repeated rejections, or the same error coming back each month</li>
          <li>Schedules that don't reconcile to the ledger or the AFS</li>
          <li>Opening balances that don't follow last year's audited closing</li>
          <li>A new ERP, a chart version change, or a new CFO or budget team</li>
          <li>An adjustments budget or annual audit coming up</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="what-you-get" class="mist">
    <div class="wrap">
      <div class="head">
        <div class="eyebrow">What you receive</div>
        <h2>One report, written for the CFO and usable by the team.</h2>
        <p>Every finding is ranked by severity, carries the Rand value at risk where it can be measured, and comes with a named correction.</p>
      </div>
      <div class="chapters">
        <div><div><h3>Executive summary</h3><p>Every finding on one page, ranked, with the value at risk.</p></div></div>
        <div><div><h3>Where your postings land</h3><p>How the string flows into the budget and reporting schedules, and which lines land nowhere.</p></div></div>
        <div><div><h3>Chains that stop short</h3><p>Salary, capital, revenue and VAT transactions that are recorded only halfway.</p></div></div>
        <div><div><h3>Segment misallocation</h3><p>Fund, function and item combinations that break the rules or tell the wrong story.</p></div></div>
        <div><div><h3>Prior-year reconciliation</h3><p>Opening balances, closing cash and movements, checked against last year's audited figures.</p></div></div>
        <div><div><h3>Fix list and walkthrough</h3><p>A correction for every finding, an owner for each, and a walkthrough call with your budget office.</p></div></div>
      </div>
      <div class="sev">
        <div class="r"><b>Rejection-grade</b><p>Treasury will catch this on a coming upload.</p></div>
        <div class="c"><b>Credibility</b><p>Treasury won't catch it. The auditors will.</p></div>
        <div class="a"><b>Advisory</b><p>Good practice that makes next year easier.</p></div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>What we need from you</h3>
        <ul>
          <li>The data string for the period you want checked</li>
          <li>The prior year's audited string, or the audited closing balances</li>
          <li>Your chart master and the mapping your ERP uses</li>
          <li>A debtors extract, if you want the debtors book tested</li>
        </ul>
        <p style="margin-top:12px">A missing input doesn't stop the work: the affected section is marked as not assessed, and the report says so plainly.</p>
      </div>
      <div class="box">
        <h3>How it runs</h3>
        <ul>
          <li><b>Days 1–2:</b> inputs received and checked</li>
          <li><b>Days 3–6:</b> analysis and manual review</li>
          <li><b>Days 7–8:</b> report drafted</li>
          <li><b>Day 9:</b> walkthrough with your budget office</li>
          <li><b>Day 10:</b> final report issued</li>
        </ul>
        <p style="margin-top:12px">10 working days from a complete set of inputs. <a href="/answers/health-check-process-and-timeline/">What happens on each day</a>.</p>
      </div>
    </div>
  </section>

  <section class="approach on-dark">
    <div class="wrap">
      <div class="head" style="margin-bottom:28px">
        <div class="eyebrow">Fee</div>
        <h2>Fixed price. Agreed upfront.</h2>
        <p>{_FEE_NOTE}</p>
      </div>
      <div class="steps">
        <div class="step"><b>QUICK</b><h3>Quick check</h3><p>A separate, smaller job: one period, done remotely. The ten largest findings with their rand value and fix, and a one-hour call. 5 working days. <a href="/answers/health-check-fee/#quick-check" style="color:#fff">What it covers</a>.</p></div>
        <div class="step"><b>LOCAL</b><h3>One municipality</h3><p>One municipality, one period.</p></div>
        <div class="step"><b>DISTRICT</b><h3>District and entities</h3><p>One district, one period, including entity consolidation.</p></div>
        <div class="step"><b>ONGOING</b><h3>Quarterly</h3><p>The check repeated each quarter, with support on provincial treasury queries and mid-year reporting.</p></div>
      </div>
      <p style="color:#C9D6E3;margin-top:36px;max-width:720px">The quick check leaves transaction chains, the provincial rules, this year against last year and the debtors book to the full health check, and says so in its findings note.</p>
      <p style="color:#C9D6E3;margin-top:14px;max-width:720px">The report is yours to keep, put in your audit file and share with your ERP vendor, whether or not you work with us afterwards.</p>
      <p style="color:#C9D6E3;margin-top:14px;max-width:720px">Tiro Digital is registered on National Treasury's Central Supplier Database (CSD), supplier number MAAA1799453. See <a href="/answers/how-to-appoint-tiro-digital/" style="color:#fff">how to appoint us</a> and the <a href="/answers/questions-to-ask-an-mscoa-consultant/" style="color:#fff">questions to ask any mSCOA consultant</a>.</p>
      <div class="ctas" style="display:flex;flex-wrap:wrap;gap:14px;margin-top:26px">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject=Data%20string%20health%20check%20quote">Ask for a quote</a>
        <a class="btn btn-ghost" href="/answers/health-check-fee/">How the fee works</a>
        <a class="btn btn-ghost" href="/insights/why-treasury-rejects-a-data-string/">Read: 5 reasons strings are rejected</a>
      </div>
    </div>
  </section>""",
}


PAYROLL_CHECK = {
    "title": "Municipal payroll check",
    "page_title": "Municipal payroll check | Tiro Digital",
    "date": "2026-12-07",
    "lede": "A fixed-fee check that your payroll reaches the ledger, the right mSCOA accounts, SARS and the budget correctly, whichever system runs it. Report in 5 or 10 working days.",
    "body": f"""  <section class="page-hero on-dark">
    <div class="wrap">
      <div class="eyebrow">Fixed-fee payroll check</div>
      <h1>Payroll is your biggest cost. <span>Is it landing in the right place?</span></h1>
      <p class="lead">Our payroll check tests whether your payroll reaches the ledger, the right mSCOA accounts, SARS and the budget, whichever system runs it. One clear report, with the Rand value of every finding and who fixes it.</p>
      <div class="ctas">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject=Payroll%20check">Book a payroll check</a>
        <a class="btn btn-ghost" href="#what-you-get">What we check</a>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap grid2" style="align-items:start">
      <div class="prose">
        <div class="eyebrow">The problem</div>
        <h2 style="margin-top:12px">The payroll ran. So why won't the control accounts clear?</h2>
        <p>Employee costs are usually a municipality's largest operating expense. Every rand passes through the payroll system's posting rules before it reaches the ledger and the data string.</p>
        <p>One wrong rule can post to the wrong mSCOA item or control account every month, for years, without anyone noticing. It shows up later: control accounts that never clear, a SARS reconciliation that won't balance, employee costs that don't match the budget, or an audit finding.</p>
      </div>
      <div class="box">
        <h3>Signs you need one</h3>
        <ul>
          <li>Salary or third-party control accounts that don't clear</li>
          <li>PAYE, UIF or SDL that differ between the payroll, the EMP201 and the ledger</li>
          <li>New office-bearers since the November 2026 elections</li>
          <li>Employee costs running ahead of the budget at mid-year</li>
          <li>A new payroll system, a chart version change or a new payroll administrator</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="what-you-get" class="mist">
    <div class="wrap">
      <div class="head">
        <div class="eyebrow">What we check</div>
        <h2>Eight checks. One report the CFO can act on.</h2>
        <p>Every finding carries its Rand value where it can be measured, the fix, and who applies it: your payroll office, your payroll vendor or the finance team.</p>
      </div>
      <div class="chapters">
        <div><div><h3>Payroll to ledger</h3><p>Payroll totals tied to the ledger by month and pay code, and control accounts that clear.</p></div></div>
        <div><div><h3>The posting map</h3><p>Every pay code to the right mSCOA item, fund, function and control account.</p></div></div>
        <div><div><h3>mSCOA segments</h3><p>Postings on valid segments for your chart version, with councillors and senior managers on their own items.</p></div></div>
        <div><div><h3>SARS payovers</h3><p>PAYE, UIF and SDL agreed across the payroll, your EMP201s and the ledger.</p></div></div>
        <div><div><h3>Councillor upper limits</h3><p>Each office-bearer's package against the upper limit for your municipality's grade.</p></div></div>
        <div><div><h3>Overtime and acting allowances</h3><p>Tested against council policy and the staff regulations.</p></div></div>
        <div><div><h3>Payroll against the budget</h3><p>Actual employee costs against the adopted budget by vote, and your employee cost ratio.</p></div></div>
        <div><div><h3>Leave liability</h3><p>How the leave provision is worked out, and whether it ties to the leave records.</p></div></div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>What you receive</h3>
        <ul>
          <li>A findings report, every finding ranked, with its Rand value</li>
          <li>Correction journals prepared for the CFO to approve and post</li>
          <li>A corrected posting map for your payroll office or vendor to load</li>
          <li>A one-page summary for the audit committee or MPAC</li>
          <li>A walkthrough call with the CFO and the payroll office</li>
        </ul>
      </div>
      <div class="box">
        <h3>What we need from you</h3>
        <ul>
          <li>Payroll totals by month, pay code and department, from your system's standard reports</li>
          <li>The payroll system's general ledger set-up report</li>
          <li>The ledger's payroll journals and control account balances</li>
          <li>Your EMP201s and the adopted budget</li>
        </ul>
        <p style="margin-top:12px">A missing input doesn't stop the work: the affected check is marked as not assessed, and the report says so plainly.</p>
      </div>
    </div>
  </section>

  <section class="mist">
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>How we protect your staff's information</h3>
        <ul>
          <li>A POPIA operator agreement is signed before any data moves</li>
          <li>We work from totals: names, ID numbers and bank details stay with you</li>
          <li>Any exceptions are listed by employee number only</li>
          <li>Read-only: we never change your payroll system or post a journal</li>
          <li>Your data is deleted 90 days after the final report</li>
        </ul>
      </div>
      <div class="box">
        <h3>How it runs</h3>
        <ul>
          <li><b>Days 1–2:</b> inputs received and checked</li>
          <li><b>Next days:</b> payroll tied to the ledger, posting map and SARS tested</li>
          <li><b>Full check:</b> councillors, allowances, budget and leave liability added</li>
          <li><b>Last two days:</b> report drafted, walkthrough held, final report issued</li>
        </ul>
        <p style="margin-top:12px">Remote by default. 5 working days for the quick check, 10 for the full check, from a complete set of inputs.</p>
      </div>
    </div>
  </section>

  <section class="approach on-dark">
    <div class="wrap">
      <div class="head" style="margin-bottom:28px">
        <div class="eyebrow">Fee</div>
        <h2>Fixed price. Agreed upfront.</h2>
        <p>{_FEE_NOTE}</p>
      </div>
      <div class="steps" style="grid-template-columns:repeat(2,1fr)">
        <div class="step"><b>QUICK</b><h3>Quick check</h3><p>One recent month: payroll to ledger, the posting map and SARS payovers. 5 working days.</p></div>
        <div class="step"><b>FULL</b><h3>Full check</h3><p>The financial year to date, all eight checks. 10 working days.</p></div>
      </div>
      <p style="color:#C9D6E3;margin-top:36px;max-width:720px">The report is yours to keep, put in your audit file and share with your payroll vendor, whether or not you work with us afterwards. Tiro Digital is independent of payroll software vendors: we work from your system's own reports, whether it runs on PayDay, Sage 300 People (VIP) or another system.</p>
      <div class="ctas" style="display:flex;flex-wrap:wrap;gap:14px;margin-top:26px">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject=Payroll%20check%20quote">Ask for a quote</a>
        <a class="btn btn-ghost" href="/insights/payroll-before-it-reaches-the-ledger/">Read: where payroll goes wrong</a>
      </div>
    </div>
  </section>""",
}


REVENUE_CHECK = {
    "title": "Municipal billing and revenue reconciliation",
    "page_title": "Billing and revenue reconciliation | Tiro Digital",
    "date": "2026-12-22",
    "lede": "We prove your customer ledger, debtor control votes, billing source and cash book against each other, trace every difference to the transaction behind it, and leave your revenue team able to keep them agreed.",
    "body": """  <section class="page-hero on-dark">
    <div class="wrap">
      <div class="eyebrow">Billing &amp; revenue reconciliation</div>
      <h1>Your debtors say one thing. <span>Does the ledger agree?</span></h1>
      <p class="lead">We prove your revenue books against each other, find the exact transaction or set-up behind every difference, and leave your revenue team able to keep them agreed every month. Findings come with the batch, the date and the account, not a general impression.</p>
      <div class="ctas">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject=Debtors%20reconciliation%20check">Book a debtors reconciliation check</a>
        <a class="btn btn-ghost" href="/Tiro-Digital-Revenue-Self-Check.pdf" download>Free self-check (PDF)</a>
      </div>
      <p style="color:#C9D6E3;margin-top:18px;font-size:15px">Not sure yet? Our free one-page self-check asks six questions your revenue team can answer in an hour from its own reports. Two or more worrying answers, and the books are probably drifting apart.</p>
    </div>
  </section>

  <section>
    <div class="wrap grid2" style="align-items:start">
      <div class="prose">
        <div class="eyebrow">The problem</div>
        <h2 style="margin-top:12px">Four books that must agree</h2>
        <p>Revenue is believable when four books tell the same story: the <b>customer ledger</b> (what the statements say), the <b>debtor control votes</b> in the general ledger, the <b>billing source</b> (valuation roll, services, meters and tariffs) and the <b>cash book</b>.</p>
        <p>When they drift apart, it rarely shows in one place. It shows as an age analysis that doesn't agree to the trial balance, an audit finding on receivables, revenue in the wrong line of Treasury's schedules, or a re-billing that nobody trusts afterwards.</p>
      </div>
      <div class="box">
        <h3>Signs you need one</h3>
        <ul>
          <li>The age analysis doesn't agree to the trial balance</li>
          <li>Audit findings on receivables or property rates, year after year</li>
          <li>A re-billing or debtors load, and nobody trusts the debtors since</li>
          <li>Interest on arrears flagged by the auditors: too low one year, too high the next</li>
          <li>Rates revenue that looks wrong, or nil, in Treasury's monthly reports</li>
          <li>Large unallocated deposits that never seem to clear</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="what-you-get" class="mist">
    <div class="wrap">
      <div class="head">
        <div class="eyebrow">What we check</div>
        <h2>Nine proofs. One fix list with owners.</h2>
        <p>Each difference is traced to the batch or set-up that caused it, ranked by its effect, and given an owner: your revenue office, your billing vendor or the finance team.</p>
      </div>
      <div class="chapters">
        <div><div><h3>Ledger to control votes</h3><p>The customer ledger agreed to the debtor control votes at every month end, to the cent.</p></div></div>
        <div><div><h3>Transaction codes</h3><p>Every billing, receipt, rebate and journal code tested for the accounts it posts to, and the direction.</p></div></div>
        <div><div><h3>Customer classes</h3><p>Every account in a customer group, and each group posting to the right control vote.</p></div></div>
        <div><div><h3>Billing completeness</h3><p>Properties on the valuation roll, and connected services, billed every month.</p></div></div>
        <div><div><h3>Property categories</h3><p>The category billed agreed to the valuation roll, so the rates and the AFS note are both right.</p></div></div>
        <div><div><h3>Interest on arrears</h3><p>Interest charged tested against the policy that applied in each year.</p></div></div>
        <div><div><h3>Receipts allocation</h3><p>Unallocated deposits explained, and receipts posted to the right accounts and periods.</p></div></div>
        <div><div><h3>Period integrity</h3><p>No postings into closed months, audited years or months already reported to Treasury.</p></div></div>
        <div><div><h3>Write-off authority</h3><p>Every write-off and reinstatement traced to a council or delegated decision.</p></div></div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>What you receive</h3>
        <ul>
          <li>Every difference between the books traced to its batch, date and account</li>
          <li>A ranked fix list, with an owner for each item</li>
          <li>Correcting journals staged and proven for your officials to approve and post</li>
          <li>Where it applies, the effect on Treasury's schedules (rates, receipts and aged debtors)</li>
          <li>A one-hour briefing for the CFO</li>
        </ul>
      </div>
      <div class="box">
        <h3>What we need from you</h3>
        <ul>
          <li>Read-only access to a copy of the financial system database, or our read-only scripts run by your team</li>
          <li>Month-end age analyses and trial balances for the period</li>
          <li>The valuation roll and the tariff schedules</li>
          <li>The credit control, debt collection and tariff policies for each year in scope</li>
        </ul>
        <p style="margin-top:12px">A missing input doesn't stop the work: the affected proof is marked as not assessed, and the report says so plainly.</p>
      </div>
    </div>
  </section>

  <section class="mist">
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>What we never do</h3>
        <ul>
          <li>Post to your live ledger: your officials post, we stage and prove</li>
          <li>Agree a journal amount in a meeting before it is proven on a copy</li>
          <li>Change audited years, or months already reported to Treasury, without the CFO's written decision</li>
          <li>Ask for passwords: you sign us in, or run the read-only scripts we provide</li>
        </ul>
        <p style="margin-top:12px">A POPIA operator agreement is signed before any customer data moves.</p>
      </div>
      <div class="box">
        <h3>Why it fits with the rest of our work</h3>
        <ul>
          <li>Revenue errors are among the most visible <a href="/health-check/" style="color:var(--teal-dark);font-weight:600">data string</a> errors: we fix them at the source, not only in the schedules</li>
          <li>Receivables, impairment and restatements are audit-readiness questions</li>
          <li>The same "prove the sub-ledger against the ledger" method as our <a href="/payroll-check/" style="color:var(--teal-dark);font-weight:600">payroll check</a></li>
        </ul>
      </div>
    </div>
  </section>

  <section class="approach on-dark">
    <div class="wrap">
      <div class="head" style="margin-bottom:28px">
        <div class="eyebrow">Fee</div>
        <h2>Start small. Fixed price, agreed upfront.</h2>
        <p>The quick debtors check, the debtors reconciliation check and the full health check are fixed fees, quoted and agreed in writing before we start. Clean-up support is quoted per month, on scope.</p>
      </div>
      <div class="steps">
        <div class="step"><b>QUICK</b><h3>Quick debtors check</h3><p>One month end, done remotely: the customer ledger against each debtor control vote and the age analysis, service by service, with the largest differences sized and described, and a one-hour call. 5 working days.</p></div>
        <div class="step"><b>CHECK</b><h3>Debtors reconciliation check</h3><p>Customer ledger against the control votes at every month end of the year, every difference traced, a ranked fix list and a CFO briefing. About 10 working days.</p></div>
        <div class="step"><b>FULL</b><h3>Billing and revenue health check</h3><p>All nine proofs, including categories against the valuation roll, billing completeness, interest per year and the effect on Treasury's schedules. About 4 weeks.</p></div>
        <div class="step"><b>SUPPORT</b><h3>Revenue clean-up support</h3><p>Staging correcting journals, proving a re-billing or debtors load on a test copy before it goes live, a monthly revenue checklist and training for the revenue team.</p></div>
      </div>
      <p style="color:#C9D6E3;margin-top:36px;max-width:720px">The quick check works from totals and batch lists only, with no customer names. Tracing each difference to its batch, the other month ends and the fix list stay with the debtors reconciliation check, and its findings note says so.</p>
      <p style="color:#C9D6E3;margin-top:14px;max-width:720px">The report is yours to keep, put in your audit file and share with your billing vendor, whether or not you work with us afterwards. We work from your financial system's own tables, so we are independent of billing software vendors.</p>
      <div class="ctas" style="display:flex;flex-wrap:wrap;gap:14px;margin-top:26px">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject=Billing%20and%20revenue%20reconciliation%20quote">Ask for a quote</a>
        <a class="btn btn-ghost" href="/Tiro-Digital-Revenue-Self-Check.pdf" download>Download the free self-check (PDF)</a>
      </div>
    </div>
  </section>""",
}


GRANT_CHECK = {
    "title": "Municipal grant management and reconciliation",
    "page_title": "Grant management and reconciliation | Tiro Digital",
    "date": "2026-12-22",
    "lede": "We take each conditional grant through its whole life cycle, prove the grant register, the ledger and the bank agree, and make Treasury's schedules show the work you actually did.",
    "body": """  <section class="page-hero on-dark">
    <div class="wrap">
      <div class="eyebrow">Grant management &amp; reconciliation</div>
      <h1>The work is done. <span>Does Treasury see it?</span></h1>
      <p class="lead">We take each conditional grant through its whole life cycle, from allocation to roll-over, and prove that the grant register, the ledger and the bank give the same three numbers: received, spent and still owed. Then we make Treasury's schedules tell the same story.</p>
      <div class="ctas">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject=Grant%20reconciliation%20check">Book a grant reconciliation check</a>
        <a class="btn btn-ghost" href="/Tiro-Digital-Grant-Self-Check.pdf" download>Free self-check (PDF)</a>
      </div>
      <p style="color:#C9D6E3;margin-top:18px;font-size:15px">Not sure yet? Our free one-page self-check asks seven questions your finance team can answer from its own reports. Two or more worrying answers, and the grant books probably don't agree.</p>
    </div>
  </section>

  <section>
    <div class="wrap grid2" style="align-items:start">
      <div class="prose">
        <div class="eyebrow">The problem</div>
        <h2 style="margin-top:12px">Seven steps, three numbers</h2>
        <p>A conditional grant passes through <a href="/insights/seven-steps-of-a-conditional-grant/" style="color:var(--teal-dark);font-weight:600">seven steps</a>: allocation, receipt, spending, conditions met, retentions, year end and roll-over or surrender. At every step, the grant register, the ledger and the bank should agree on what was received, what was spent and what is still owed.</p>
        <p>When they don't, it shows as a grant Treasury says you didn't spend, an audit finding on unspent grants, a capital funding schedule that doesn't balance, or a roll-over that is refused and withheld from the equitable share.</p>
      </div>
      <div class="box">
        <h3>Signs you need one</h3>
        <ul>
          <li>Treasury's grant schedule shows nil or low spending while projects are visibly built</li>
          <li>An audit finding on unspent conditional grants or cash-backing</li>
          <li>The grant register never agrees to the ledger</li>
          <li>Capital spending and its funding don't agree in the monthly schedules</li>
          <li>Nobody is sure how retentions and VAT on certificates should be booked</li>
          <li>A roll-over refused, or nobody sure the next one will be approved</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="what-you-get" class="mist">
    <div class="wrap">
      <div class="head">
        <div class="eyebrow">What we check</div>
        <h2>Every grant, every step. One fix list with owners.</h2>
        <p>Each difference is traced to the receipt, certificate or journal behind it, ranked by its effect, and given an owner: your budget and treasury office, the PMU or the finance team.</p>
      </div>
      <div class="chapters">
        <div><div><h3>Receipts</h3><p>Every tranche agreed to the allocation, the bank and the grant register, per grant.</p></div></div>
        <div><div><h3>Certificates</h3><p>Every payment certificate walked from engineer to invoice, booking and payment, once only.</p></div></div>
        <div><div><h3>Retentions</h3><p>Retentions accrued when the work is certified, and releases kept out of this year's spending.</p></div></div>
        <div><div><h3>VAT</h3><p>VAT on capital certificates on the right account, and the VAT difference between the schedules explained.</p></div></div>
        <div><div><h3>Conditions met</h3><p>Grant revenue recognised every month, equal to the certified spending, never cleared to nil.</p></div></div>
        <div><div><h3>Fund, function, project</h3><p>Capital work on capital funds, PMU costs on operating funds, and every cost on the asset's function.</p></div></div>
        <div><div><h3>Unspent and cash</h3><p>Unspent equal to cash received less conditions met, and backed by cash on the grant's funds.</p></div></div>
        <div><div><h3>Treasury's schedules</h3><p>C4, C5, C6, C7, SC6 and SC7 tested to tell one story for every grant.</p></div></div>
        <div><div><h3>Roll-over evidence</h3><p>Commitments, contracts and certificates ready for the roll-over application before year end.</p></div></div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>What you receive</h3>
        <ul>
          <li>For every grant: received, spent and owed, agreed across the register, ledger and bank</li>
          <li>A ranked fix list, with an owner for each item</li>
          <li>Correcting journals staged and proven for your officials to approve and post</li>
          <li>The effect on Treasury's grant schedules, month by month</li>
          <li>A one-hour briefing for the CFO</li>
        </ul>
      </div>
      <div class="box">
        <h3>What we need from you</h3>
        <ul>
          <li>Read-only access to a copy of the financial system database, or our read-only scripts run by your team</li>
          <li>The grant register and the bank statements for the grant accounts</li>
          <li>Payment certificates, invoices and contracts for the grant projects</li>
          <li>The data strings submitted for the year</li>
        </ul>
        <p style="margin-top:12px">A missing input doesn't stop the work: the affected check is marked as not assessed, and the report says so plainly.</p>
      </div>
    </div>
  </section>

  <section class="mist">
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>What we never do</h3>
        <ul>
          <li>Post to your live ledger: your officials post, we stage and prove</li>
          <li>Recognise grant revenue we can't trace to certified work</li>
          <li>Clear the unspent grant liability to nil "to tidy it up"</li>
          <li>Change an audited year without the CFO's written decision, and the auditor's during an audit</li>
          <li>Ask for passwords: you sign us in, or run the read-only scripts we provide</li>
        </ul>
      </div>
      <div class="box">
        <h3>Why it fits with the rest of our work</h3>
        <ul>
          <li>Grants are among the most visible <a href="/health-check/" style="color:var(--teal-dark);font-weight:600">data string</a> errors: we fix them at the source, not only in the schedules</li>
          <li>Unspent grants, cash-backing and roll-overs are audit-readiness questions</li>
          <li>PMU salaries and public works stipends belong on the grant's own fund, which our <a href="/payroll-check/" style="color:var(--teal-dark);font-weight:600">payroll check</a> tests</li>
          <li>Receipts wrongly labelled as a grant are a <a href="/revenue-check/" style="color:var(--teal-dark);font-weight:600">revenue</a> problem as much as a grant one</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="approach on-dark">
    <div class="wrap">
      <div class="head" style="margin-bottom:28px">
        <div class="eyebrow">Fee</div>
        <h2>Start small. Fixed price, agreed upfront.</h2>
        <p>The quick grant check, the grant reconciliation check and the year-end and roll-over pack are fixed fees, quoted and agreed in writing before we start. Monthly grant support is quoted per month, on scope.</p>
      </div>
      <div class="steps">
        <div class="step"><b>QUICK</b><h3>Quick grant check</h3><p>One grant you pick, year to date, done remotely: receipts against the allocation and the bank, the three largest payment certificates walked, unspent against cash, and where the grant shows in C5, C6 and C7. A one-hour call. 5 working days.</p></div>
        <div class="step"><b>CHECK</b><h3>Grant reconciliation check</h3><p>Every grant this year: receipts, every certificate, retentions, VAT, conditions met, unspent against cash, and Treasury's schedules. A fix list with journals staged and a CFO briefing. About 10 working days.</p></div>
        <div class="step"><b>YEAR END</b><h3>Grant year-end and roll-over pack</h3><p>Unspent per grant, proof of cash-backing, the commitments schedule, support for the roll-over application, the note for the financial statements and the audit file.</p></div>
        <div class="step"><b>SUPPORT</b><h3>Monthly grant support</h3><p>The monthly grant register reconciliation, conditions-met journals staged, certificate checks before payment, and the schedule tests before every upload.</p></div>
      </div>
      <p style="color:#C9D6E3;margin-top:36px;max-width:720px">Every other grant, every certificate and the fix list with draft journals stay with the grant reconciliation check, and the quick check's findings note says so.</p>
      <p style="color:#C9D6E3;margin-top:14px;max-width:720px">The report is yours to keep, put in your audit file and share with your PMU and consulting engineers, whether or not you work with us afterwards.</p>
      <div class="ctas" style="display:flex;flex-wrap:wrap;gap:14px;margin-top:26px">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject=Grant%20management%20quote">Ask for a quote</a>
        <a class="btn btn-ghost" href="/Tiro-Digital-Grant-Self-Check.pdf" download>Download the free self-check (PDF)</a>
      </div>
    </div>
  </section>""",
}
