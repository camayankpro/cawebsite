"""
TaxAMC - 5-silo site map (single source of truth)
=================================================
Edit THIS file to add / move / rename pages. Everything else
(breadcrumbs, cards, upward links, sitemap) is generated from it.

Structure:   HUB  ->  PILLAR  ->  SPOKE      (e.g. /gst/registration/ecommerce-sellers/)
             Industries is a hub that has spokes directly (no pillar level).

Fields
  slug     folder name in the URL
  label    short name used in cards / breadcrumbs / link text
  anchor   (pillars) commercial anchor text spokes use to link UP to the pillar
  intro    short intro paragraph (used on hubs and on pillars that have no source)
  source   existing page whose body we reuse (path inside the repo)
           None  -> page is NEW; it is only built when content/<hub>/<pillar>/<spoke>.html exists
  lateral  list of node ids ("hub/pillar/spoke") for allowed cross-silo links (max 2 shown)
"""

A = "articles/"

HUBS = [
 # ------------------------------------------------------------------ GST
 dict(slug="gst", label="GST", title="GST Services in India - Registration, Returns, Litigation",
  intro="Complete GST support from Chartered Accountants: registration, monthly and annual returns, "
        "e-invoicing, refunds, notices and audits.",
  pillars=[
   dict(slug="registration", label="GST Registration", anchor="GST registration services",
        source=A+"gst/article-gst-registration.html",
        spokes=[
         dict(slug="ecommerce-sellers", label="GST for E-commerce Sellers", source=A+"gst/article-ecommerce-gst.html",
              lateral=["business-setup/private-limited"]),
         dict(slug="amazon-sellers", label="GST for Amazon Sellers", source=A+"gst/article-gst-amazon-seller.html"),
         dict(slug="flipkart-sellers", label="GST for Flipkart Sellers", source=A+"gst/article-gst-flipkart-seller.html"),
         dict(slug="service-exporters-lut", label="LUT Filing for Exporters", source=A+"gst/article-lut-filing.html"),
         dict(slug="composition-scheme", label="GST Composition Scheme", source=A+"gst/article-gst-composition-scheme.html"),
         dict(slug="cancellation", label="GST Cancellation", source=A+"gst/article-gst-cancellation.html"),
         dict(slug="virtual-office-apob", label="GST Registration with Virtual Office / Additional Place of Business", source=None),
         dict(slug="amendment", label="GST Registration Amendment", source=None),
         dict(slug="documents-required-for-gst-registration", label="Documents Required for GST Registration: Checklist by Business Type", source=None),
        ]),
   dict(slug="returns-and-compliance", label="GST Returns & Compliance", anchor="GST return filing and compliance services",
        source=A+"gst/article-gst-returns.html",
        spokes=[
         dict(slug="e-invoicing", label="E-invoicing", source=A+"gst/article-e-invoicing.html"),
         dict(slug="e-way-bill", label="E-way Bill", source=A+"gst/article-eway-bill.html"),
         dict(slug="input-tax-credit", label="Input Tax Credit & Reconciliation", source=A+"gst/article-input-tax-credit.html"),
         dict(slug="hsn-code", label="HSN Code under GST", source=A+"gst/article-gst-hsn-code.html"),
         dict(slug="itc-02-transfer", label="GST ITC-02 Transfer of Credit", source=None),
         dict(slug="refund", label="GST Refund", source=A+"gst/article-gst-refund.html"),
         dict(slug="180-day-payment-rule", label="180-Day Supplier Payment Rule (Rule 37 ITC Reversal)", source=None),
         dict(slug="gstr-9-annual-return", label="Annual Return GSTR-9 and GSTR-9C", source=None),
         dict(slug="gst-on-commercial-rent", label="GST on Rent of Commercial Property (Forward and Reverse Charge)", source=None),
         dict(slug="gst-invoice-format", label="GST Invoice Format: Mandatory Fields under Rule 46", source=None),
        ]),
   dict(slug="litigation", label="GST Notices & Litigation", anchor="GST notice reply and litigation services",
        source=A+"gst/article-gst-notice.html",
        spokes=[
         dict(slug="asmt-10-reply-guide", label="ASMT-10 Reply (Scrutiny Notice)", source=None),
         dict(slug="drc-01-defense", label="DRC-01 & DRC-01A Show Cause Notice Defence", source=None),
         dict(slug="drc-03-voluntary-payment", label="DRC-03 Voluntary GST Payment", source=None),
         dict(slug="revocation-cancelled-gst", label="Revocation of Cancelled GST Registration (REG-21)", source=None),
         dict(slug="highway-vehicle-seizure", label="Goods Vehicle Detention & Seizure (Section 129)", source=None),
        ]),
   dict(slug="audit", label="GST Audit", anchor="GST audit services", source=A+"audit/article-gst-audit.html", spokes=[]),
  ]),

 # ----------------------------------------------------------- DIRECT TAX
 dict(slug="direct-tax", label="Direct Tax", title="Income Tax Services in India - ITR, Audit, TDS, Notices",
  intro="Income tax support for individuals, professionals, businesses and NRIs: return filing, tax audit, "
        "TDS compliance, notices and assessments.",
  pillars=[
   dict(slug="itr", label="Income Tax Return Filing", anchor="income tax return filing services",
        source=A+"itr/article-individual-itr-filing.html",
        spokes=[
         dict(slug="salaried", label="ITR for Salaried Persons", source=A+"itr/article-itr-salaried.html"),
         dict(slug="business", label="ITR for Business Owners", source=A+"itr/article-itr-business.html"),
         dict(slug="nri", label="ITR for NRIs", source=A+"itr/article-itr-nri.html"),
         dict(slug="nri-taxation", label="NRI Taxation in India", source=A+"itr/article-nri-taxation.html"),
         dict(slug="huf-taxation", label="HUF Taxation", source=A+"itr/article-huf-taxation.html"),
         dict(slug="income-tax-slab", label="Income Tax Slabs", source=A+"itr/article-income-tax-slab.html"),
         dict(slug="new-vs-old-tax-regime", label="New vs Old Tax Regime", source=A+"itr/article-new-vs-old-tax-regime.html"),
         dict(slug="section-80c", label="Section 80C Deductions", source=A+"itr/article-section-80c.html"),
         dict(slug="last-date", label="ITR Due Dates", source=None),
         dict(slug="advance-tax-planning", label="Advance Tax Planning", source=A+"other/article-advance-tax-planning.html"),
         dict(slug="section-44ad-presumptive", label="Section 44AD Presumptive Scheme for Business", source=None),
         dict(slug="section-44ada-professionals", label="Section 44ADA for Professionals, Doctors & Consultants", source=None),
         dict(slug="hra-exemption", label="HRA Exemption: Rules, Metro Cities and Calculation", source=None),
         dict(slug="itr-2-vs-itr-3", label="ITR-2 vs ITR-3: Which Form to File", source=None),
         dict(slug="revised-itr-return", label="Revised ITR: How to Correct a Filed Return", source=None),
         dict(slug="rental-income-tax", label="Tax on Rental Income from House Property", source=None),
         dict(slug="documents-required-for-itr", label="Documents Required for ITR Filing: Checklist", source=None),
        ]),
   dict(slug="capital-gains", label="Capital Gains & Property Tax", anchor="capital gains tax advisory services",
        source=A+"itr/article-capital-gains-tax.html",
        spokes=[
         dict(slug="real-estate-taxation", label="Real Estate Taxation", source=A+"loans/article-real-estate-taxation.html"),
         dict(slug="nri-property-sale-tds", label="TDS on NRI Property Sale", source=None),
         dict(slug="section-54-property-exemption", label="Saving Tax on Property Sale (Section 54 / 54F)", source=None),
         dict(slug="1-percent-property-tds-26qb", label="1% TDS on Property Purchase (Form 26QB)", source=None),
         dict(slug="shares-and-crypto", label="Tax on Shares, Mutual Funds & Crypto", source=None),
         dict(slug="gifts-from-relatives", label="Tax on Gifts - Section 56(2)(x)", source=None),
        ]),
   dict(slug="audits", label="Tax Audit & Assurance", anchor="Section 44AB tax audit and assurance services",
        source=A+"audit/article-tax-audit.html",
        spokes=[
         dict(slug="msme-43b-h-rules", label="MSME 45-Day Payment Rule (Section 43B(h))", source=None,
              lateral=["schemes-and-finance/msme/samadhaan-payment-recovery"]),
         dict(slug="section-44ab-turnover-limits", label="Tax Audit Turnover Limits (Rs 1 Crore vs Rs 10 Crore)", source=None,
              lateral=["direct-tax/audits/msme-43b-h-rules"]),
         dict(slug="non-corporate-balance-sheets", label="Balance Sheet & Financial Statements for Non-Corporate Entities", source=None),
         dict(slug="section-271b-penalty", label="Late Tax Audit Penalty (Section 271B)", source=None),
         dict(slug="statutory-audit", label="Statutory Audit", source=A+"audit/article-statutory-audit.html"),
         dict(slug="bank-audit", label="Bank Audit", source=A+"audit/article-bank-audit.html"),
         dict(slug="stock-audit", label="Stock Audit", source=A+"audit/article-stock-audit.html"),
         dict(slug="internal-audit", label="Internal Audit", source=A+"audit/article-internal-audit.html"),
         dict(slug="management-audit", label="Management Audit", source=A+"audit/article-management-audit.html"),
        ]),
   dict(slug="tds", label="TDS & TCS", anchor="TDS and TCS compliance services",
        source=A+"tds/article-tds-compliance.html",
        spokes=[
         dict(slug="tds-on-salary", label="TDS on Salary", source=A+"tds/article-tds-on-salary.html"),
         dict(slug="tds-returns", label="TDS Return Filing", source=A+"tds/article-tds-returns.html"),
         dict(slug="traces-default-resolution", label="TDS Defaults on TRACES", source=None),
         dict(slug="tan-registration", label="TAN Registration and Correction", source=None),
         dict(slug="tds-tcs-compliance", label="TDS & TCS Compliance Calendar", source=A+"tds/article-tds-tcs-compliance.html"),
        ]),
   dict(slug="litigation", label="Income Tax Notices, Scrutiny & Appeals", anchor="income tax notice reply and litigation services",
        source=A+"itr/article-income-tax-notice.html",
        spokes=[
         dict(slug="scrutiny-assessment", label="Income Tax Scrutiny Assessment & Notice Reply", source=A+"other/article-scrutiny-assessment.html"),
         dict(slug="section-148-reassessment-defense", label="Section 148 & 148A Reopening Notice Defence", source=None),
         dict(slug="faceless-assessment-144b", label="Faceless Assessment (Section 144B) Submissions", source=None),
         dict(slug="cash-deposit-sft-notice", label="Cash Deposit Notice in Bank Account", source=None),
         dict(slug="unsecured-loans-defense", label="Unsecured Loans & Section 68 / 115BBE Defence", source=None),
         dict(slug="defective-return-139-9", label="Defective Return Notice (Section 139(9))", source=None),
         dict(slug="rectification-154", label="Income Tax Rectification (Section 154)", source=None),
        ]),
   dict(slug="corporate-tax", label="Corporate & Business Tax Returns", anchor="corporate tax filing services",
        source=A+"other/article-corporate-tax-filing.html",
        spokes=[
         dict(slug="business-tax-returns", label="Business Tax Returns", source=A+"other/article-business-tax-returns.html"),
        ]),
  ]),

 # -------------------------------------------------------- BUSINESS SETUP
 dict(slug="business-setup", label="Business Setup", title="Business Registration & Setup in India",
  intro="Start your business the right way: company, LLP, partnership and proprietorship registration, "
        "licences, trademarks and startup recognition.",
  pillars=[
   dict(slug="private-limited", label="Private Limited Company", anchor="private limited company registration services",
        source=A+"company/article-private-limited-company.html",
        spokes=[
         dict(slug="opc-registration", label="One Person Company (OPC)", source=A+"company/article-opc-registration.html"),
         dict(slug="moa-aoa-drafting", label="MOA & AOA Drafting", source=A+"company/article-moa-aoa-drafting.html"),
         dict(slug="din-application", label="DIN Application", source=A+"company/article-din-application.html"),
         dict(slug="digital-signature", label="Digital Signature Certificate", source=A+"company/article-digital-signature.html"),
         dict(slug="spice-plus-filing", label="SPICe+ Part A & B Filing Guide", source=None),
         dict(slug="documents-required-private-limited", label="Documents Required for Private Limited Company Registration", source=None),
         dict(slug="foreign-subsidiary", label="Foreign Subsidiary in India", source=None),
        ]),
   dict(slug="llp", label="LLP Registration", anchor="LLP registration services",
        source=A+"company/article-llp-registration.html",
        spokes=[
         dict(slug="agreement-drafting", label="LLP Agreement Drafting", source=None),
         dict(slug="change-partner", label="Change of LLP Partner", source="services/service-llp-change-partner.html"),
         dict(slug="llp-to-pvt-ltd", label="Convert LLP to Private Limited", source="services/service-llp-to-pvt-ltd.html"),
         dict(slug="llp-vs-firm-comparison", label="Partnership Firm vs LLP Comparison", source=None),
         dict(slug="firm-to-llp-conversion", label="Convert Partnership Firm to LLP", source=None),
         dict(slug="documents-required-llp", label="Documents Required for LLP Registration", source=None),
        ]),
   dict(slug="partnership-and-proprietorship", label="Partnership & Proprietorship",
        anchor="partnership firm registration services", source=A+"company/article-partnership-firm.html",
        spokes=[
         dict(slug="proprietorship-registration", label="Proprietorship Registration", source=A+"company/article-proprietorship-registration.html"),
         dict(slug="huf-setup", label="Hindu Undivided Family (HUF) Setup", source=None),
         dict(slug="partnership-deed-format", label="Partnership Deed: Format, Clauses and Tax Rules", source=None),
        ]),
   dict(slug="section-8-company", label="Section 8 Company (NGO)", anchor="Section 8 company registration services",
        source=A+"company/article-section8-company.html", spokes=[]),
   dict(slug="licenses-and-registrations", label="Licences & Registrations", anchor="business licence and registration services",
        source=None,
        intro="Government registrations most businesses need after incorporation: Udyam (MSME), FSSAI, "
              "Import Export Code, shop licences, PAN, ISO and Startup India recognition.",
        spokes=[
         dict(slug="udyam-registration", label="Udyam (MSME) Registration", source=A+"company/article-msme-udyam-registration.html"),
         dict(slug="fssai-registration", label="FSSAI Registration", source=A+"company/article-fssai-registration.html"),
         dict(slug="fssai-documents-required", label="FSSAI Registration and Licence: Documents Required", source=None),
         dict(slug="import-export-code", label="Import Export Code (IEC)", source=A+"company/article-import-export-code.html"),
         dict(slug="icegate-registration", label="ICEGATE Registration", source=None),
         dict(slug="ad-code-registration", label="AD Code Registration", source=None),
         dict(slug="trade-license-shop-act", label="Trade Licence & Shop Act", source=A+"company/article-trade-license-shop-act.html"),
         dict(slug="startup-india", label="Startup India Recognition", source=A+"company/article-startup-india.html"),
         dict(slug="pan-card", label="PAN Card", source=A+"loans/article-pan-card.html"),
         dict(slug="iso-certification", label="ISO Certification", source=A+"company/article-iso-certification.html"),
        ]),
   dict(slug="trademark-and-ip", label="Trademark & Intellectual Property", anchor="trademark and IP registration services",
        source=None,
        intro="Protect your brand and creations: trademark registration, replies to trademark objections, "
              "copyright and patent advisory.",
        spokes=[
         dict(slug="trademark-registration", label="Trademark Registration", source=A+"company/article-trademark-registration.html"),
         dict(slug="trademark-documents-required", label="Documents Required for Trademark Registration", source=None),
         dict(slug="trademark-objection-reply", label="Trademark Objection Reply", source=A+"company/article-trademark-objection-reply.html"),
         dict(slug="copyright-registration", label="Copyright Registration", source=A+"company/article-copyright-registration.html"),
         dict(slug="patent-advisory", label="Patent Advisory", source=A+"company/article-patent-advisory.html"),
        ]),
  ]),

 # ------------------------------------------------- CORPORATE COMPLIANCE
 dict(slug="corporate-compliance", label="Corporate Compliance", title="Company Law, ROC & Accounting Compliance",
  intro="Keep your company compliant after incorporation: ROC annual filings, director changes, share "
        "transactions, accounting, payroll and company closure.",
  pillars=[
   dict(slug="roc-annual-compliance", label="ROC Annual Compliance", anchor="ROC annual compliance services",
        source=A+"company/article-roc-annual-compliance.html",
        spokes=[
         dict(slug="director-appointment", label="Director Appointment", source=A+"company/article-director-appointment.html"),
         dict(slug="director-kyc", label="Director KYC (DIR-3 KYC)", source=A+"company/article-director-kyc.html"),
         dict(slug="registered-office-change", label="Registered Office Change", source=A+"company/article-registered-office-change.html"),
         dict(slug="company-name-change", label="Company Name Change", source=A+"company/article-company-name-change.html"),
         dict(slug="share-transfer-allotment", label="Share Transfer & Allotment", source=A+"company/article-share-transfer-allotment.html"),
         dict(slug="charge-registration", label="Charge Registration", source=A+"company/article-charge-registration.html"),
         dict(slug="board-resolutions-registers", label="Board Resolutions & Statutory Registers", source=A+"company/article-board-resolutions-registers.html"),
         dict(slug="capital-increase", label="Increase in Authorised Capital", source=A+"other/article-capital-increase.html"),
         dict(slug="ccfs-2026", label="CCFS-2026 Scheme", source=A+"company/article-ccfs-2026.html"),
         dict(slug="pvt-ltd-aoc4-mgt7", label="Private Limited Annual Filing (AOC-4 & MGT-7)", source=None),
         dict(slug="llp-form-11-form-8", label="LLP Annual Filing (Form 11 & Form 8)", source=None),
         dict(slug="dpt-3-msme-1", label="DPT-3 and MSME-1 Returns", source=None),
         dict(slug="auditor-resignation-adt-3", label="Auditor Resignation (ADT-3)", source=None),
         dict(slug="inc-20a-commencement", label="Commencement of Business (Form INC-20A)", source=None),
        ]),
   dict(slug="company-closure", label="Company Closure & Winding Up", anchor="company closure and winding up services",
        source=A+"company/article-company-winding-up.html",
        spokes=[
         dict(slug="closure-filings-done", label="Company Closure - Filings Up to Date", source="services/service-company-closure-filed.html"),
         dict(slug="closure-filings-pending", label="Company Closure - Filings Pending", source="services/service-company-closure-not-filed.html"),
         dict(slug="closure-not-commenced", label="Company Closure - Business Not Commenced", source="services/service-company-closure-not-commenced.html"),
         dict(slug="company-strike-off-stk2", label="Striking Off Inactive Companies (STK-2)", source=None),
         dict(slug="llp-strike-off-form-24", label="LLP Strike-Off (Form 24)", source=None),
         dict(slug="fast-track-mergers", label="Fast-Track Merger of Small Companies", source=None),
        ]),
   dict(slug="accounting", label="Accounting & Bookkeeping", anchor="accounting and bookkeeping services",
        source=A+"accounting/article-regular-bookkeeping.html",
        spokes=[
         dict(slug="bank-reconciliation", label="Bank Reconciliation", source=A+"accounting/article-bank-reconciliation.html"),
         dict(slug="financial-statements", label="Financial Statements", source=A+"accounting/article-financial-statements.html"),
         dict(slug="accounts-finalization", label="Accounts Finalisation", source=A+"accounting/article-accounts-finalization.html"),
         dict(slug="outsourced-accounting", label="Outsourced Accounting", source=A+"company/article-outsourced-accounting.html"),
         dict(slug="form-15ca-15cb", label="Form 15CA / 15CB", source=A+"accounting/article-form-15ca-15cb.html"),
        ]),
   dict(slug="payroll", label="Payroll & Labour Compliance", anchor="payroll management services",
        source=A+"payroll/article-payroll-management.html",
        spokes=[
         dict(slug="pf-esi-compliance", label="PF & ESI Compliance", source=A+"payroll/article-pf-esi-compliance.html"),
         dict(slug="professional-tax", label="Professional Tax", source=A+"payroll/article-professional-tax.html"),
         dict(slug="gratuity", label="Gratuity", source=A+"payroll/article-gratuity.html"),
         dict(slug="salary-slips", label="Salary Slips", source=A+"payroll/article-salary-slips.html"),
        ]),
   dict(slug="legal-agreements", label="Legal Agreements", anchor="legal agreement drafting services",
        source=A+"loans/article-legal-agreements.html", spokes=[]),
  ]),

 # ----------------------------------------------------- SCHEMES & FINANCE
 dict(slug="schemes-and-finance", label="Schemes & Finance", title="MSME Schemes, Business Loans & Financial Planning",
  intro="Funding and financial planning support: MSME schemes, business loans, project reports, "
        "fund raising, valuation and virtual CFO services.",
  pillars=[
   dict(slug="msme", label="MSME Schemes & Recovery", anchor="MSME advisory services", source=None,
        intro="Practical guidance on MSME benefits and your rights as an MSME supplier, including recovery of delayed payments.",
        spokes=[
         dict(slug="samadhaan-payment-recovery", label="MSME Samadhaan Delayed Payment Recovery", source=None),
         dict(slug="industrial-subsidies", label="State Industrial Capital Investment Subsidies", source=None),
        ]),
   dict(slug="ngos-and-trusts", label="Charitable Trusts & NGOs", anchor="NGO and trust compliance services", source=None,
        intro="Registration, tax exemption and annual compliance for charitable trusts, societies and NGOs.",
        spokes=[
         dict(slug="12ab-80g-exemption", label="Section 12AB & 80G Approvals", source=None),
         dict(slug="12ab-80g-documents-required", label="Documents Required for 12AB and 80G Registration", source=None),
         dict(slug="form-10bd-donations", label="Form 10BD Donation Statement", source=None),
         dict(slug="trust-registration", label="Public Charitable Trust Deed & Registration", source=None),
        ]),
   dict(slug="loans", label="Business Loans & Project Reports", anchor="business loan consultancy services",
        source=A+"loans/article-loan-consultancy.html",
        spokes=[
         dict(slug="project-report-cma", label="Project Report & CMA Data", source=A+"other/article-project-report-cma.html"),
         dict(slug="turnover-certificate", label="CA Turnover Certificate", source=None),
         dict(slug="machinery-loan-project-reports", label="Detailed Project Reports (DPR) for Machinery Loans", source=None),
         dict(slug="unsecured-loan-eligibility", label="Improving Balance Sheet Ratios for Unsecured Loans", source=None),
         dict(slug="business-loan-documents-required", label="Documents Required for a Business Loan", source=None),
         dict(slug="net-worth-certificate-format", label="Net Worth Certificate: Format, Uses and Documents", source=None),
        ]),
   dict(slug="funding-and-planning", label="Funding & Financial Planning", anchor="financial planning and virtual CFO services",
        source=None,
        intro="Raise capital, value your business and plan your cash flow with the help of Chartered Accountants.",
        spokes=[
         dict(slug="fund-raising", label="Fund Raising", source=A+"company/article-fund-raising.html"),
         dict(slug="business-valuation", label="Business Valuation", source=A+"company/article-business-valuation.html"),
         dict(slug="cash-flow-planning", label="Cash Flow Planning", source=A+"accounting/article-cash-flow-planning.html"),
         dict(slug="working-capital", label="Working Capital Management", source=A+"accounting/article-working-capital.html"),
         dict(slug="projected-financials", label="Projected Financials", source=A+"accounting/article-projected-financials.html"),
         dict(slug="virtual-cfo", label="Virtual CFO", source=A+"accounting/article-virtual-cfo.html"),
         dict(slug="mis-reporting", label="MIS Reporting", source=A+"accounting/article-mis-reporting.html"),
        ]),
  ]),

 # ------------------------------------------------- FREELANCERS, CREATORS, GIG
 dict(slug="freelancers-creators", label="Freelancers, Creators & Gig Workers", title="Tax and Registration for Freelancers, Creators and Gig Workers",
  intro="Tax, GST and business setup for freelancers, influencers, YouTubers, gig and platform workers, and online sellers.",
  pillars=[
   dict(slug="gst", label="GST for Freelancers and Creators", anchor="GST for freelancers and creators",
        intro="When freelancers and creators must register for GST, how exports of services work, and how foreign platform income is treated.", source=None,
        spokes=[dict(slug="freelancer-gst-registration", label="Freelancer GST Registration: Threshold and Exports", source=None),
                dict(slug="digital-services-foreign-income", label="GST on Digital Services and Foreign Platform Income", source=None)]),
   dict(slug="income-tax", label="Income Tax for Creators", anchor="income tax for creators",
        intro="How brand deals, AdSense and sponsorship income is taxed, and what records to keep.", source=None,
        spokes=[dict(slug="influencer-youtuber-income-tax", label="Influencer and YouTuber Income Tax", source=None),
                dict(slug="sponsorship-brand-deal-gst-tds", label="Sponsorship and Brand Deals: GST and TDS", source=None)]),
   dict(slug="gig-workers", label="Gig and Platform Workers", anchor="tax for gig and platform workers",
        intro="Tax and GST for delivery, cab and home-service workers who earn through an app or aggregator.", source=None,
        spokes=[dict(slug="gig-platform-workers-tax", label="Gig and Platform Workers: Tax and Registration", source=None)]),
   dict(slug="online-sellers", label="Online Sellers", anchor="GST and income tax for online sellers",
        intro="GST and income tax for sellers on Shopify, Etsy, Meesho, Flipkart and other marketplaces.", source=None,
        spokes=[dict(slug="online-sellers-gst-income-tax", label="Online Sellers: GST and Income Tax on Shopify, Etsy and Meesho", source=None)]),
   dict(slug="business-setup", label="Freelancer Business Setup", anchor="business setup for freelancers",
        intro="Whether a freelancer should work as a proprietor or set up an LLP, and what each option requires.", source=None,
        spokes=[dict(slug="freelancer-business-setup", label="Freelancer Business Setup: Proprietorship or LLP", source=None)]),
  ]),

 # ------------------------------------------- EXPORT AND INTERNATIONAL SERVICES
 dict(slug="export-international", label="Export and International Services", title="Export of Services and International Work: GST, FEMA and Company Setup",
  intro="GST, export and FEMA rules for service exporters, and company set-up for businesses that work with clients abroad, including US staffing firms.",
  pillars=[
   dict(slug="us-staffing", label="US Staffing Companies", anchor="services for US staffing companies",
        intro="GST, export and registration for Indian businesses that provide staffing and recruitment services to US clients.", source=None,
        spokes=[dict(slug="us-staffing-gst-export-lut", label="US Staffing Services: GST, Export and LUT", source=None),
                dict(slug="us-staffing-company-registration", label="Company Registration for US Staffing Services", source=None)]),
  ]),
]

# ---- Industries: a hub whose pages hang directly under it (no pillar level)
import os as _os
_IND = []
_IND_DIR = next((d for d in ("articles/industry", "_legacy/articles/industry") if _os.path.isdir(d)), None)
for _f in sorted(_os.listdir(_IND_DIR)) if _IND_DIR else []:
    if _f.startswith("article-industry-") and _f.endswith(".html"):
        _s = _f[len("article-industry-"):-5]
        _IND.append(dict(slug=_s, label=_s.replace("-", " ").title(), source="articles/industry/"+_f))

INDUSTRIES = dict(slug="industries", label="Industries", title="CA Services for Industries and Manufacturers",
  intro="Industry-specific tax, GST and compliance support for manufacturers, traders and service businesses.",
  spokes=_IND)


# ---- Old service pages -> new page. Used ONLY to rewrite links (homepage, reused articles). Format: old path -> node id
LEGACY_ALIASES = {
  "services/service-gst.html": "gst",
  "services/service-gst-returns.html": "gst/returns-and-compliance",
  "services/service-gst-notice-reply.html": "gst/litigation",
  "services/service-gst-eway-bill.html": "gst/returns-and-compliance/e-way-bill",
  "services/service-gst-itc-reconciliation.html": "gst/returns-and-compliance/input-tax-credit",
  "services/service-gst-lut-export.html": "gst/registration/service-exporters-lut",
  "services/service-income-tax.html": "direct-tax",
  "services/service-audit.html": "direct-tax/audits",
  "services/service-business-setup.html": "business-setup",
  "services/service-roc.html": "corporate-compliance/roc-annual-compliance",
  "services/service-accounting.html": "corporate-compliance/accounting",
  "services/service-payroll.html": "corporate-compliance/payroll",
  "services/service-financial.html": "schemes-and-finance",
  "services/service-industry.html": "industries",
  "services/service-legal.html": "business-setup/trademark-and-ip",
  "services/service-startup.html": "business-setup/licenses-and-registrations/startup-india",
  "services/service-digital.html": "business-setup/private-limited/digital-signature",
  "main/ca-in-hapur.html": None,   # kept as a normal page under main/
}

# Specialised menu and section: add a new specialised service here and run the build; the menu updates itself.
SPECIALISED = [
    dict(label="Close a Company Not Commenced", url="corporate-compliance/company-closure/closure-not-commenced/", desc="Strike-off for companies that never started business."),
    dict(label="Close a Company with Unfiled Forms", url="corporate-compliance/company-closure/closure-filings-pending/", desc="Catch-up filings, then strike-off with the ROC."),
    dict(label="Close a Pvt Ltd Company", url="corporate-compliance/company-closure/closure-filings-done/", desc="Strike-off for companies that have filed all forms."),
    dict(label="LLP Change of Partner", url="business-setup/llp/change-partner/", desc="Change of partner in an LLP, with the required filings."),
    dict(label="LLP to Pvt Ltd Conversion", url="business-setup/llp/llp-to-pvt-ltd/", desc="Convert your LLP into a private limited company."),
]
