"""Homepage content (edit here, then run: python scripts/build_silo.py --legacy _legacy).
Links are node ids from silo_map.py. A link is shown only if its page is built."""

MODE = "legacy"   # "legacy" = keep the original homepage design and add SEO/AEO/GEO blocks; "template" = the simple new template (templates/silo/home.html)
TITLE = "CA Services in India | GST, Income Tax, Company Registration | TaxAMC"
DESCRIPTION = ("TaxAMC (Agarwal Mayank & Company) is a Chartered Accountant firm in Hapur, Uttar Pradesh serving India online: "
               "GST, income tax, tax audit, company and LLP registration, ROC compliance and MSME finance.")

# (node id, link text) - the "Find help for your situation" chips
SITUATIONS = [
 ("gst/registration", "I need GST registration"),
 ("gst/registration/ecommerce-sellers", "I sell on Amazon or Flipkart"),
 ("gst/registration/service-exporters-lut", "I export services and need an LUT"),
 ("gst/registration/virtual-office-apob", "GST registration on a virtual office"),
 ("gst/litigation/asmt-10-reply-guide", "I received a GST scrutiny notice (ASMT-10)"),
 ("gst/litigation/drc-01-defense", "I received a GST demand notice (DRC-01)"),
 ("gst/litigation/revocation-cancelled-gst", "My GST registration was cancelled"),
 ("gst/litigation/highway-vehicle-seizure", "My goods vehicle was detained"),
 ("direct-tax/audits/section-44ab-turnover-limits", "Is a tax audit applicable to me?"),
 ("direct-tax/audits/msme-43b-h-rules", "MSME 45-day payment rule (43B(h))"),
 ("schemes-and-finance/msme/samadhaan-payment-recovery", "My MSME payment is stuck"),
 ("direct-tax/litigation/scrutiny-assessment", "I received an income tax scrutiny notice"),
 ("direct-tax/litigation/section-148-reassessment-defense", "I received a Section 148 income tax notice"),
 ("direct-tax/itr", "File my income tax return"),
 ("business-setup/private-limited", "Start a private limited company"),
 ("business-setup/private-limited/spice-plus-filing", "SPICe+ incorporation steps"),
 ("business-setup/llp", "Register an LLP"),
 ("corporate-compliance/roc-annual-compliance", "ROC annual filings for my company"),
]

FAQS = [
 ("What services does TaxAMC offer?",
  "TaxAMC, the online practice of Agarwal Mayank &amp; Company, offers GST registration, returns and notice handling; income tax returns, tax audit and notices; company, LLP and partnership registration; ROC compliance, accounting and payroll; and MSME, loan and funding support."),
 ("Do you work with clients outside Hapur?",
  "Yes. Most work is done online, so we serve clients across India. Our office is in Hapur, Uttar Pradesh, and we also support clients in Ghaziabad, Meerut, Noida and Delhi NCR."),
 ("How do I get started?",
  "Send a short message on WhatsApp at +91-9045222870 describing what you need. A Chartered Accountant reviews it, confirms the documents and scope, and shares a quote before work begins."),
 ("How are your fees decided?",
  "Fees depend on the work involved, such as the type of entity, the number of registrations, the volume of transactions and the complexity of the matter. We give a clear quote after a short review, before any work starts."),
 ("Can GST and company registration be done fully online?",
  "Most steps are online. GST and company registrations are filed on the government portals with digital documents, Aadhaar authentication and a digital signature where required. In some cases the department may ask for additional verification."),
 ("What should I do first if I receive a GST notice?",
  "Do not ignore it. Note the type of notice and the reply deadline, which is often short, gather the related returns and records, and get it reviewed. Our guides cover the ASMT-10 scrutiny notice, the DRC-01 show cause notice and goods detention under Section 129."),
 ("Is a tax audit mandatory for my business?",
  "It depends on turnover and on whether you use the presumptive scheme. For a business the usual limit is Rs 1 crore of turnover, rising to Rs 10 crore where cash transactions are within 5%. For professionals it is Rs 50 lakh of gross receipts. See our tax audit turnover limits guide for the details."),
 ("Which income tax law applies now?",
  "The Income-tax Act, 2025 applies from 1 April 2026, that is from Tax Year 2026-27. Income of FY 2025-26 is still governed by the Income-tax Act, 1961. Section numbers differ between the two Acts, so check which one applies to your year."),
]
