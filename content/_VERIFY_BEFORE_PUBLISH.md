# Verify before publishing (9 new pages)

"OK" = checked against current sources while writing. "CHECK" = confirm on the portal or in the bare Act before publishing.

## All pages
- No fees or rates are mentioned and there are no "guaranteed" claims. Keep it that way (ICAI advertising rules).
- Internal links such as "/gst/..." are root-based. They work on the local server and on the live domain.

## direct-tax/audits/msme-43b-h-rules
- OK: Section 43B(h) up to FY 2025-26 (Income-tax Act 1961); Section 37(2)(g) from Tax Year 2026-27 (Income-tax Act 2025). Confirmed by the Rajya Sabha reply of 21 July 2026.
- OK: 15 days (no written agreement) and agreed period capped at 45 days; medium enterprises are not covered.
- OK: Worked example: 18,00,000 x 30% = 5,40,000 + 4% cess 21,600 = 5,61,600 (firm/LLP rate, no surcharge up to Rs 1 crore).
- CHECK: the "pure trader" row (traders not covered by 43B(h)) is a general view. Confirm against your own practice.
- CHECK: the Form 3CD clause number used for MSME reporting. The page deliberately does not quote a clause number.

## direct-tax/audits/section-44ab-turnover-limits
- OK: 44AB is Section 63 of the Income-tax Act 2025; report is Form 26 (Rule 47, Income-tax Rules 2026) from Tax Year 2026-27; FY 2025-26 stays on Forms 3CA/3CB/3CD.
- OK: presumptive schemes 44AD/44ADA/44AE are Section 58; books of account (44AA) are Section 62.
- CHECK: the exact audit-trigger table in Section 63 (presumptive and low-profit cases). It is new, so compare with the final text.
- CHECK: 44AD (Rs 2 crore / Rs 3 crore) and 44ADA (Rs 50 lakh / Rs 75 lakh) limits and the 271B penalty (0.5% / Rs 1.5 lakh). Correct for FY 2025-26; the 2025 Act has a different late-fee regime.

## gst/litigation/drc-01-defense
- OK: Section 74A from FY 2024-25; notice within 42 months; order within 12 months; non-fraud penalty is the higher of 10% or Rs 10,000.
- CHECK: DRC-06 reply in 30 days and APL-01 appeal in 3 months. Confirm with the notice or order. The pre-deposit amount is deliberately not stated.

## gst/litigation/asmt-10-reply-guide
- OK: Section 61, Rule 99; ASMT-11 reply in 30 days; ASMT-12 closure.

## gst/litigation/revocation-cancelled-gst
- RESOLVED 2026-12-19: REG-21 must be filed within 90 days of service of the cancellation order (Section 30 as amended, effective 1 October 2023). The Commissioner or an authorised officer (not below Additional/Joint Commissioner) may extend by up to 180 days. The 30 + 30 + 30 sequence was the 2021 amnesty window and no longer applies. Page wording (90 + 180) is correct. Sources: GST Council 49th meeting recommendation, taxguru (Notification 38/2023-CT), GST portal user guide.

## gst/litigation/highway-vehicle-seizure
- OK: Sections 129 and 130 separate since 1 January 2022; MOV-07 within 7 days and MOV-09 within 7 days after it; penalty 200% of tax / 50% of value, etc. (ICMAI material).
- CHECK: appeal within 3 months and the pre-deposit. The amount is not stated; read Section 107.

## gst/registration/virtual-office-apob
- CHECK: the address-proof list and the REG-14 process for adding an additional place of business, against the current GST portal flow. Biometric or physical verification practice differs by state.

## business-setup/private-limited/spice-plus-filing
- CHECK: form numbers INC-33, INC-34 and INC-35 (AGILE-PRO-S), ADT-1 within 30 days, and INC-20A within 180 days, on the MCA portal.

## schemes-and-finance/msme/samadhaan-payment-recovery
- OK (from the Act): Section 15 (45/15 days), Section 16 (3x bank rate, compounded monthly), Section 18 (MSEFC), Section 19 (75% deposit).
- CHECK: the current filing flow on the Samadhaan portal, since portals change often.

## BIG FLAG: the existing 118 articles
The older articles (ITR, 80C, tax audit, 43B and so on) quote Income-tax Act 1961 section numbers.
The Income-tax Act 2025 applies from 1 April 2026: FY 2025-26 is under the old Act, Tax Year 2026-27 onwards under the new Act.
Each of those articles should get a short "old Act / new Act" note after review. This is the next recommended task.

## direct-tax/litigation/scrutiny-assessment (replaces the old article)
- OK: scrutiny notice under 143(2) within 3 months of the end of the financial year of filing (returns filed on or after 1 April 2021); order within 12 months of the end of the assessment year (Section 153); faceless assessment under Section 144B; appeal to CIT(A) within 30 days under the 1961 Act.
- CHECK: 2025 Act mapping. The page says scrutiny is Section 271 (assessment provisions Sections 268 to 272), faceless assessment is Section 273 with Rule 176 of the Income-tax Rules 2026, and the notice window is 3 months from the end of the tax year. Sources disagree on some details (one cites Section 532 for the faceless mandate). Confirm against the Income-tax Act 2025 text.
- CHECK: the appeal period and forum under the 2025 Act before adding any 2025 appeal details.
- Selection criteria are described in general terms only (no claim about the department's internal CASS rules).

## Homepage (original design + additions)
- CHECK: foundingDate in the business schema is set to 2013 to match the "2013 Establishment Year" shown on the page. The old schema said 2020. Confirm the correct year and keep page and schema identical.
- CHECK: the page shows "5 star Google Reviews". No review-rating schema was added, because Google needs the real review count and URL. Add aggregateRating only with real numbers.
- Changed: all JSON-LD replaced by one consistent set (business entity with @id /#business, WebSite, FAQPage); removed the self-referencing sameAs, the SearchAction that pointed to a page without search, and the invalid twitter:site_name tag. Add real profile URLs (Google Business Profile, LinkedIn, X) to sameAs when available.

## direct-tax/litigation/section-148-reassessment-defense
- OK: 148A(b) show cause, 148A(d) order, Section 148 notice with Section 151 sanction; 3 years 3 months / 5 years 3 months for notices from 1 September 2024 (Finance (No. 2) Act 2024); 148A notice within 3 / 5 years; threshold Rs 50 lakh; 7 to 30 day reply window; return in response to the notice.
- CHECK: 2025 Act mapping (Sections 279 to 286; 280 notice, 281 show cause, 282 time limits) and the wider 4 / 6 year windows come from one secondary source. Confirm in the Act text.
- CHECK: the exact time given to file the return after a Section 148 notice (stated in the notice; the page does not quote a number).

## BATCH 1 (5 pages written 2026-11-19)

### direct-tax/itr/section-44ad-presumptive
- OK: FY 2025-26 under Section 44AD (1961 Act): 8% / 6% digital, Rs 2 crore / Rs 3 crore (cash within 5%), 5-year lock-in, advance tax in one instalment.
- PARTLY RESOLVED 2026-12-19: Section 58 mapping confirmed (44AD = Table Sl. 1, 44AE = Sl. 2, 44ADA = Sl. 3; Sections 62 and 63 for books and audit). Five-year lock-in after opt-out is Section 58(7). STILL OPEN: sources disagree on whether the lock-in runs from the original opt-out year or only from Tax Year 2026-27. Check the bare Act text before adding any lock-in dates to the page. Until then, state the five-year rule without start dates.
- CHECK: the ITR-4 eligibility conditions for the year (income ceiling and other conditions).

### direct-tax/itr/section-44ada-professionals
- OK: 50% rule, Rs 50 lakh / Rs 75 lakh (cash within 5%), individual or firm other than LLP, listed Section 44AA(1) professions.
- CHECK: Section 58 treatment of deductions and losses for professionals (one CA commentary flags open questions). The page does not quote a Sl. No.

### direct-tax/capital-gains/section-54-property-exemption
- OK: 54 = Section 82, 54EC = Section 85, 54F = Section 86, charge = Section 67 (Business Standard, TaxGuru, ICAI-linked mapping tables).
- OK: 1961 Act conditions (1 year before / 2 years after / 3 years construction; Rs 10 crore cap; 3-year lock-in; 54F one-house condition).
- CHECK: the CGAS transition rule for deposits made before 1 April 2026 and the new Act's CGAS wording. The page does not state tax rates; add the 12.5% / 20% choice only after checking the latest text.
- CHECK: the "two houses once in a lifetime" point (gain up to Rs 2 crore) under Section 82.

### direct-tax/capital-gains/1-percent-property-tds-26qb
- OK (Department FAQs via secondary sources): 194-IA = Section 393(1) Table Sl. No. 3(i); Form 141 replaces 26QB/26QC/26QD/26QE; Form 132 replaces Form 16B; Rs 50 lakh threshold; resident seller.
- CHECK: the TDS base (consideration paid vs higher of consideration and stamp duty value). Sources differ. The page says to confirm.
- CHECK: the deposit due date under Form 141 (page says 30 days from the end of the month) and how joint buyers or joint sellers are reported in Form 141.
- CHECK: TAN exemption for resident-seller purchases (cited as Section 397(1)(c)(i)); the page does not quote the section.

### corporate-compliance/roc-annual-compliance/pvt-ltd-aoc4-mgt7
- OK: AOC-4 within 30 days of AGM (Section 137); MGT-7/7A within 60 days of AGM (Section 92); AGM within 6 months of year-end; OPC AOC-4 within 180 days of year-end; Rs 100/day per form late fee (amount not quoted on the page).
- CONFIRMED by many sources 2026-11-21: MCA General Circular 05/2026 dated 24 October 2026 allows AOC-4 (all variants) up to 31 December 2026 and MGT-7/7A up to 31 January 2027 without additional fee. The waiver covers the additional fee only; the AGM date and statutory timelines are unchanged, and after the window the fee runs from the original due date. Not yet read on mca.gov.in itself: open the circular PDF before adding a dated relief note. Prefer a dated news note over evergreen page text.
- CHECK: current small-company limits (paid-up capital and turnover) for MGT-7A and the MGT-8 and XBRL thresholds. The page does not quote numbers.

## BATCH 2 (5 pages written 2026-11-20)

### gst/returns-and-compliance/180-day-payment-rule
- OK: second proviso to Section 16(2) + Rule 37; reversal in GSTR-3B Table 4(B)(2); re-claim in Table 4(A)(5); no Section 16(4) time bar on re-claim; proportionate reversal for part payment.
- CHECK: interest basis (Section 50(1) vs 50(3), and the start date) since the 2022 rule change; sources differ and one older source quotes 18% p.a. The page states no rate.
- CHECK: status of the Gujarat High Court petition on validity (Priya Blue Industries Pvt. Ltd. v. Union of India); page says only "pending". Update if decided.
- CHECK: whether any Finance Act 2026 / GST Council change touched Section 16(2) second proviso.

### direct-tax/litigation/cash-deposit-sft-notice
- OK: 69A = Section 104, 68 = Section 102, 115BBE = Section 195 (Taxmann, TaxGuru, TaxClue mapping).
- RESOLVED 2026-11-21: Finance Act 2026 cut the Section 195 base rate from 60% to 30% from 1 April 2026 (Tax Year 2026-27); Taxmann puts the effective rate with surcharge and cess at 39% (was 78%). FY 2025-26 and earlier stay at 60% under 115BBE. Pages now state the base rates by period. STILL CHECK: penalty position (Section 443 repeal, misreporting under Section 439(11)) in the final Act text; pages say only that penalty provisions changed.
- CHECK: SFT cash deposit reporting thresholds (Rule 114E) and the 2025 Act equivalent. The page says "prescribed limits" and gives no figures.

### direct-tax/litigation/faceless-assessment-144b
- OK: Section 144B = Section 273 with Rule 176 (Income-tax Rules, 2026). Procedure steps from the Department's faceless-assessment page.
- CHECK: one source says Section 532 gives the statutory power for faceless schemes. The page notes this and asks readers to confirm. Verify against the Act text.
- CHECK: any fixed reply period for a show cause notice under Section 273 / Rule 176. The page says "time stated in the notice". Do not add "15 days" unless confirmed.
- CHECK: Finance Bill 2026 proposed Section 147A (reassessment by jurisdictional officer, not NFAC). Not discussed on this page; consider a note on the Section 148 page.
- Case-law statements are general (no case names). Add named citations only after reading the judgments.

### direct-tax/litigation/unsecured-loans-defense
- OK: 68 = Section 102, 69 = 103, 69A = 104, 69C = 105, 69D = 106, 115BBE = Section 195 (several mapping tables agree).
- CHECK: the page says Section 102 makes the share-capital source requirement explicit in the main text (one source). Confirm from the Act text.
- RESOLVED 2026-11-21: special rate now stated (60% for FY 2025-26 and earlier, 30% from Tax Year 2026-27). Penalty wording stays general (see cash deposit page).
- Worked example is illustrative only.

### schemes-and-finance/ngos-and-trusts/12ab-80g-exemption
- OK: 12A/12AB = Section 332, 80G(5) = Section 354 (Taxmann); 10-year validity for income not above Rs 5 crore in each of two preceding years (Finance Act 2025; Section 332(5) per commentary); 80G stays 5 years; provisional 3 years.
- RESOLVED 2026-12-19: Form 104 replaces Form 10A and Form 105 replaces Form 10AB from 1 April 2026 (Income-tax Rules 2026). Source: Income Tax Department form mapping guide (incometax.gov.in). Page 12ab-80g-exemption already uses 104/105/106 and shows the old forms only in the comparison row. Still to check separately: the provisional-to-regular conversion timing under Section 332 (listed as its own CHECK).
- CHECK: the timing rule for converting provisional to regular registration (6 months before expiry or 6 months from commencement, whichever is earlier) under Section 332.
- CHECK: the page says old-regime donors can claim 80G; confirm how Section 354 deductions interact with the new tax regime under the 2025 Act.

## BATCH 3 (5 pages written 2026-11-20)

### gst/returns-and-compliance/gstr-9-annual-return
- OK: due 31 Dec 2026; GSTR-9 optional up to Rs 2 crore (Notification 15/2025-Central Tax); GSTR-9C above Rs 5 crore, self-certified since FY 2020-21; 30 Nov 2026 ITC cut-off (Section 16(4)); no revision after filing.
- CHECK: composition taxpayers' annual return route (the page says they follow their own route and do not file GSTR-9; GSTR-4 annual, GSTR-9A was reportedly discontinued) and the list of persons outside GSTR-9.
- CHECK: late fee slabs and caps under the current notification (page quotes none). One source mentions new tables 6A1 and 8H1 for FY 2025-26; not mentioned on the page, verify if you want to cover table changes.
- CHECK: whether CBIC has notified any extension of the 31 Dec 2026 date (today is 20 Nov 2026; the date is close).

### corporate-compliance/roc-annual-compliance/llp-form-11-form-8
- OK: Form 11 within 60 days of year end (30 May); Form 8 within 30 days after six months (30 October); audit above Rs 40 lakh turnover or Rs 25 lakh contribution.
- RESOLVED 2026-12-19: LLP Form 8 and Form 11 late fee is no longer Rs 100 per day. From 1 April 2022 (LLP (Amendment) Rules, 2022) it is a multiple of the normal fee by delay slab (1x up to 15 days ... 10x for 90-180 days, 15x for 180-360 days), plus Rs 10/day (small) or Rs 20/day (other) beyond 360 days. Small LLPs pay half the multiple. Source: LLP (Amendment) Rules 2022 text (taxguru), and the MCA table. Many commercial blogs still quote Rs 100/day; do not use them. DONE 2026-12-19: corporate-compliance/roc-annual-compliance Form 11 and Form 8 rows now say 'Late fee applies; see MCA for current slab' (built HTML; no generator source). company-closure general line now reads 'amount depends on form and category; check MCA portal' (DONE 2026-12-19). Company AOC-4/MGT-7 fee rules still to verify; corporate-compliance/company-closure (general Rs 100/day line). Company AOC-4/MGT-7 fees are a separate rule and need their own check.
- CHECK: DIR-3 KYC schedule for designated partners and the ITR-5 due date for FY 2025-26.

### corporate-compliance/roc-annual-compliance/inc-20a-commencement
- OK (many sources agree): Section 10A; companies with share capital incorporated on or after 2 November 2018; 180 days; Rs 50,000 on company; Rs 1,000 per day on each officer in default up to Rs 1,00,000; bank proof of subscription; INC-22 within 30 days.
- CHECK: the page says a practising CA, CS or cost accountant certifies the form (portal requirement quoted by several sources). Confirm on the MCA V3 portal.
- Worked example (47 days late) is illustrative; penalty is by adjudication.

### direct-tax/audits/section-271b-penalty
- OK: lower of 0.5% of turnover and Rs 1,50,000; Section 273B reasonable cause; 271B = Section 446 (several mapping tables); 44AB = Section 63; Form 26.
- PARTLY RESOLVED 2026-12-19: Finance Act 2026 s.101 substituted Section 446 (effective 1 April 2026) with the crypto-asset reporting penalty (Rs 200 per day). The audit-failure penalty moved out of 446: the Finance Bill explanatory memo proposes converting it into a graded fee under proposed Section 428(c). Reasonable-cause relief for that fee: the Bill proposes removing it (taxscan), but the enacted text is not confirmed. General reasonable-cause relief exists in Section 470 for penalties under 467/468. STILL OPEN: confirm the enacted Section 428(c) wording and the fee slabs from the bare Act before the page states any audit-fee amount or relief. Do not cite Section 446 for audit defaults.
- CHECK: audit report due date for FY 2025-26 (the page says one month before the return due date; 30 September for most non-corporates). Confirm the ITR due date for the year.
- Tribunal examples are described in general terms with no case names.

### schemes-and-finance/loans/machinery-loan-project-reports
- Generic professional content; the cost and finance table is illustrative. No scheme names, rates, or margin percentages are quoted. Do not add CGTMSE or subsidy specifics without checking current eligibility.

## BATCH 4 (5 pages written 2026-11-20)

### direct-tax/capital-gains/gifts-from-relatives
- OK: 56(2)(x) = Section 92(2)(m); exemptions = Section 92(3); relative definition = Section 92(5)(g) (TaxScan, TaxGuru, calcguru, nriinformation agree). Rs 50,000 yearly limit; SDV rule; 10% / Rs 50,000 tolerance for property bought for less than SDV.
- CHECK: relatives list wording against Section 92(5)(g) and the list of other exempt donors (local authority, approved trusts, specified funds). The page lists relatives from the 1961 definition.
- CHECK: clubbing section number in the 2025 Act (Section 64 of 1961 Act; one table says Section 99). The page does not quote it.
- CHECK: any Finance Act 2026 change to the Rs 50,000 limit or the property tolerance (sources say unchanged).

### direct-tax/capital-gains/shares-and-crypto
- OK for rates: listed equity STCG 20%, LTCG 12.5% above Rs 1.25 lakh, holding 12 months; unlisted 24 months; crypto 30% with no set-off (Sections 111A, 112A, 115BBH); several sources say Finance Act 2026 left rates unchanged for Tax Year 2026-27.
- PARTLY RESOLVED 2026-12-19: Official Income Tax Department page for 2025 Act Section 198 confirms the LTCG rate of 12.5% above Rs 1,25,000 (matches 112A). Budget 2026 secondary article maps 111A to Section 196 and 112A to Section 198 (not yet confirmed on the official 111A page). 115BBH (VDA, 30%): 2025 Act number NOT found in sources. STILL OPEN: confirm 196 and 115BBH's new number from the bare Act. Also note: ITAT rulings are split on whether Section 87A rebate applies to 111A/112A income under the new regime; do not state a view on the page.
- CHECK: TDS 194S threshold and its 2025 Act placement (Section 393 table). The page says "prescribed threshold".
- CHECK: treatment of debt funds and "specified mutual funds" for units bought before and after 1 April 2023 and 1 April 2025. The page keeps this general.
- CHECK: ITR-1 eligibility for LTCG up to Rs 1.25 lakh (not stated on the page).

### schemes-and-finance/ngos-and-trusts/form-10bd-donations
- OK: Form 10BD / 10BE due 31 May; late fee Rs 200 per day (Section 234G), capped at the donation amount; penalty Rs 10,000 to Rs 1,00,000 (Section 271K).
- RESOLVED 2026-12-19: Form 113 (donee statement, Section 354(1)(e)/(f), Rule 190(2)) replaces Form 10BD and Form 114 (donor certificate, Section 354(1)(g), Rule 190(7)) replaces Form 10BE, for tax year 2026-27 onward. Source: Income Tax Department FAQ and Rule 190. FY 2025-26 still uses 10BD/10BE (due 31 May 2026). Due date for Form 113 for 2026-27 reported as 31 May 2027 (secondary sources; confirm on portal). DONE 2026-12-19: four pages updated to name both forms (Form 113 from 2026-27; 10BD for 2025-26; same for 114/10BE). Pages: schemes-and-finance/ngos-and-trusts/12ab-80g-documents-required, trust-registration, 12ab-80g-exemption, index hub. form-10bd-donations already mentions 113/114.
- CHECK: the Rs 2,000 cash donation rule (Section 80G(5D)) and whether it continues under the 2025 Act.

### schemes-and-finance/ngos-and-trusts/trust-registration
- General guidance; no stamp duty figures or State-specific procedure. CHECK: UP-specific registration practice before adding any local detail (the firm is in Hapur, UP).
- CHECK: the "at least two or three trustees" statement is a practice point, not a legal rule; the page says the legal minimum depends on the State.

### direct-tax/audits/non-corporate-balance-sheets
- General guidance. CHECK: current ICAI criteria for Level I/II/III classification of non-company entities and which standards apply; the page deliberately gives no thresholds.

## BATCH 5 (9 pages written 2026-11-20) - the last pages of the original list

### business-setup/private-limited/foreign-subsidiary
- OK: FC-GPR within 30 days of allotment, FC-TRS within 60 days, FLA return by 15 July (FIRMS and FLAIR portals); one resident director (182 days); shares allotted within 60 days of receiving remittance (commonly stated).
- RESOLVED 2026-12-19 (wording): Press Note 2 of 2026 does NOT replace Press Note 3 of 2020. It amends para 3.1.1 of the Consolidated FDI Policy 2020, defines beneficial ownership by reference to PMLA Rule 9(3) (10% plus control tests), and adds an automatic-route relaxation for non-controlling LBC ownership up to 10%. Sources: Taxmann, Khaitan FAQs (Nov 2026), CMS, King Stubb & Kasiva. STILL OPEN: the date. Sources give 10 March 2026 (Cabinet), 15 March 2026 (PN2 date) and 1 May 2026 (NDI amendment). The page uses 15 March 2026. Check the DPIIT press note date before publishing. Also check the 2 May 2026 date in the log.
- CHECK: the FEMA Foreign Investment Rules 2026 mentioned in one source as "proposed"; confirm whether notified and whether the FC-GPR / FIRMS process changed.
- CHECK: the list of foreign director documents (apostille / notarisation) with the current SPICe+ requirements.

### business-setup/llp/agreement-drafting
- OK: Form 3 within 30 days of incorporation and of each change; two designated partners, one resident.
- CHECK: stamp duty requirement for LLP agreements in UP (page says "by the State", no figure).
- CHECK: partner remuneration and interest limits under Section 40(b) / 2025 Act equivalent (page says "within what the tax law allows").

### business-setup/llp/llp-vs-firm-comparison
- General comparison. CHECK: whether alternate minimum tax still applies to LLPs under the 2025 Act (the page says "can apply"); LLP audit limits (Rs 40 lakh / Rs 25 lakh) matched with the LLP Form 8 page.

### business-setup/llp/firm-to-llp-conversion
- OK: Section 55 and the Second Schedule of the LLP Act, 2008 (firm conversion); FiLLiP with Form 17; Form 3 within 30 days; vesting of assets by law; all partners of the firm must become partners.
- PARTLY RESOLVED (2026-11-20): TAX NEUTRALITY. Section 47(xiiib) is for COMPANY to LLP only (taxguru, Lexology, taxgarden, calcguru agree). For FIRM to LLP, an analysis of the 2025 Act says there is no clause in Section 70 (it lists (zd) firm to company, (ze) company to LLP, (zf) proprietorship to company) and none existed in Section 47 of the 1961 Act; the position rests on the Government's reported 2009 view (no tax if partners' rights and obligations are unchanged and no asset or liability is transferred). Several firm-conversion guides (taxclue, incorpx process pages, Patron) wrongly apply the Rs 60 lakh turnover limit. The page now says this. STILL CHECK: read the 2009 Government statement or CBDT clarification and any case law, and the 2025 Act Section 70 text, before publishing; keep the "get a written tax opinion" line.
- CHECK: the timeline for intimation to the Registrar of Firms (one source says 15 days from the LLP certificate). The page says "within the time allowed".

### business-setup/partnership-and-proprietorship/huf-setup
- OK: separate taxable person; PAN; bank account; Section 64(2) clubbing of income from property converted into HUF property (1961 Act).
- CHECK: the 2025 Act section number for the clubbing rule (page says "new number").
- CHECK: who can form an HUF (the couple-without-child point) and whether Sikhs, Jains and Buddhists are treated as Hindus for this purpose (page says so; confirm wording).
- CHECK: regime choice for HUFs (old vs new regime) for Tax Year 2026-27.

### corporate-compliance/company-closure/company-strike-off-stk2
- OK: Section 248(2); STK-2 with STK-3, STK-4, STK-8 (CA statement not older than 30 days), special resolution or 75% consent with MGT-14; Section 248(7) continuing liability.
- CONFIRMED 2026-11-21: normal government fee for STK-2 is Rs 10,000 (many sources). CCFS-2026 offered 25% (Rs 2,500) as a limited-period offer; sources give the end as 31 August 2026 (one earlier note said 15 September), so it is over either way. Confirm Rs 10,000 on the MCA fee schedule before dropping "reported as".
- CHECK: a Corporate Laws (Amendment) Bill, 2026 is said (single source) to propose changes to Section 248. Verify status.
- CHECK: eligibility wording on "not commenced within one year" and the dormant-status exclusion.

### corporate-compliance/company-closure/fast-track-mergers
- OK: Section 233 + Rule 25; 90% members and 9/10 value of creditors; CAA-9, CAA-10, CAA-11, CAA-12, MGT-14, INC-28; CAA-11 time extended from 7 to 15 days (amended rules).
- PARTLY RESOLVED 2026-12-19: Companies (CAA) Amendment Rules, 2025 (effective 4 September 2025) widened fast-track mergers under Section 233. Added: unlisted companies meeting prescribed conditions; holding and subsidiary (not necessarily wholly owned, unlisted transferor); fellow subsidiaries; small company with start-up; foreign holding company with Indian WOS (Rule 25A(5)). Sources: Khaitan ERGO (9 Sep 2025), Nishith Desai (11 Sep 2025), Taxmann, Aurtus. DONE 2026-12-19: fast-track-mergers page now names the classes (holding/subsidiary incl. not wholly owned with unlisted transferor, fellow subsidiaries, foreign holding with Indian WOS, unlisted companies on prescribed conditions, small with start-up). Thresholds left as 'check current limits'. STILL OPEN: the revised small-company thresholds (one source: paid-up up to Rs 10 crore and turnover up to Rs 100 crore from 1 December 2025); confirm in the MCA notification before stating numbers.
- CHECK: tax-neutral amalgamation conditions (Section 2(1B) of the 1961 Act and the 2025 Act equivalent). The page says "plan this before filing".

### schemes-and-finance/msme/industrial-subsidies
- No subsidy percentages are quoted on purpose. UP MSME Promotion Policy 2022 (DIC online application; divisional committee) and UP IIEPP 2022 (capital subsidy / net SGST / PLI top-up) are mentioned as reported by InvestUP and secondary sources.
- CHECK: whether both UP policies were extended or replaced (notified 2022 for five years), and the Haryana "Progressive MSME and Export Promotion Policy 2026" (reported as effective 29 July 2026; single secondary source).
- CHECK: Rs 4 crore cap and 10% / 25% figures seen in sources are NOT on the page; add only after reading the policy documents.

### schemes-and-finance/loans/unsecured-loan-eligibility
- General guidance; no lender thresholds or rates are quoted.

## SECTION GUIDE on older articles (added 2026-11-20)
- scripts/section_map_2025.py feeds an automatic "Section guide for Tax Year 2026-27 onwards" table under the Law update box on 44 older pages. It lists only sections that appear in the page text, and only mappings that at least two published correlation tables agree on.
- Included: 44AB=63, 44AD/44ADA/44AE=58, 44AA=62, 54=82, 54EC=85, 54F=86, 45=67, 68=102, 69=103, 69A=104, 69C=105, 115BBE=195, 80C=123, 80D=126, 80E=129, 80G=354 (approval and reporting), 87A=156, 115BAC=202, 139=263, 192=392, 194-series=393, 234A/B/C=423/424/425, 234F=428, 234G=429, 271B=446, 271K=464, 12A/12AB=332, 43B(h)=37(2)(g), 143=270/271, 148=279 to 286.
- Left out on purpose (sources conflict or only one source): 24 (Section 20 vs 22), 144B (273 vs 532), 111A, 112A (198, one source), 115BBH, 195 (393(2), one source), 40A, 54B, 50C. Resolve these in the Act text, then add them to MAP.
- CHECK: 80G = 354 only covers approval and reporting; one source puts the donor deduction itself at Section 133. The guide's topic text says "check sub-section".
- CHECK: 234A/234B/234C: one source lists 430/434/435; four sources list 423/424/425. The majority is used.
- The older articles' running text still quotes 1961 section numbers. The guide table is the dual reference; rewriting the text article by article is still open.


## Added 2026-11-21 (keyword-driven pages: HRA, ITR-2 vs ITR-3, revised ITR, rental income tax, partnership deed, GST on commercial rent, plus FAQs on e-way bill, GST cancellation, advance tax)

Checked the same day against sources (status in brackets):

- [CONFIRMED, official] Revised ITR: Finance Act 2026 (Act No. 4 of 2026) substituted Section 139(5) (revise before the end of the assessment year or completion of assessment) and inserted Section 234-I w.e.f. 1 March 2026 (fee Rs 1,000 if total income up to Rs 5 lakh, else Rs 5,000). The Act text says "nine months from the end of the relevant assessment year"; the Income Tax Department's own FAQ and the Memorandum apply it as nine months from the end of the financial year, so after 31 December 2026 for AY 2026-27. The page follows the department's reading. 2025 Act: Section 263(5), fee in Section 428 (Gazette text). A return filed in reply to a 142(1) notice cannot be revised (official). AY 2026-27 dates on the page expire after 31 March 2027: review then.
- [CONFIRMED, official] Section 194T: inserted by the Finance (No. 2) Act, 2024, from 1 April 2025, 10%, over Rs 20,000 a year, applies to firms and LLPs (Income Tax Department TDS rate chart and section page). TDS on the full amount once over the limit; not on capital withdrawals.
- [CONFIRMED, official + many sources] Section 40(b)(v) remuneration limits (higher of Rs 3 lakh or 90% on first Rs 6 lakh of book profit, 60% on the balance) came from the Finance (No. 2) Act, 2024. EFFECTIVE YEAR CONFLICT: sources say AY 2025-26 onwards (TaxGuru, Taxmann, a state government form), but the Finance Bill memorandum and some firms say 1 April 2025 (AY 2026-27). The page does not state the year and says earlier years had lower limits. Read the Act text before writing a start year. Interest limit 12% simple unchanged.
- [CONFIRMED, official + several sources] GST rent, composition tenants: Notification 07/2025-Central Tax (Rate), 16 January 2025, excluded composition taxpayers from entry 5AB; Circular 245/02/2025-GST (28 January 2025) regularised earlier payments. Page updated. One source (TaxGuru) also mentions Notification 04/2026-Central Tax (26 October 2026): e-invoicing extended to self-invoices for RCM supplies from unregistered persons from 1 January 2027. Not on the page; check the notification before adding.
- [CORRECTED] Rental income page: under the new regime a house property loss can be neither set off against other heads nor carried forward (Income Tax Department booklet; page had said carry-forward was allowed). Old regime: set-off up to Rs 2 lakh, carry forward 8 years against house property income only. Both fixed.
- [CONFIRMED, many secondary sources; official rule text not opened] HRA: Income-tax Rules, 2026 (notified 20 March 2026, in force 1 April 2026), Rule 279: eight metro cities at 50%. The page now names Rule 279. One source adds that the Rules require disclosing the landlord-tenant relationship, and another mentions a new form for the declaration; both are single-source and are NOT on the page. Read Rule 279 and the related form before adding. Section of the 2025 Act (reported as section 11 read with Schedule II) is not named on the page.
- [CONFIRMED, official] Partnership: maximum 50 partners (Section 464 Companies Act 2013 with Rule 10 Companies (Miscellaneous) Rules 2014; named on page). Section 184 not re-read separately; page states it in general terms only.
- [CONFIRMED, official + many sources] GST registration limit for a services-only supplier: Rs 20 lakh; Rs 10 lakh in Manipur, Mizoram, Nagaland and Tripura (CBIC "GST An Update", Section 22 first proviso). Page now names the four states.
- [CONFIRMED, official] E-way bill FAQs: cancel only within 24 hours and not if verified in transit (Rule 138 text); extension window 8 hours before or after expiry (several sources, not read in the rule text); Rs 50,000 limit (intra-state limits differ by state; UP is Rs 50,000); the recipient causes movement where an unregistered supplier sends to a registered recipient (rule text).
- [CONFIRMED, official] Advance tax FAQs: instalments 15/45/75/100%, presumptive 44AD/44ADA by 15 March, tax paid by 31 March counts as advance tax, senior citizens without business income exempt, 234B/234C (Income Tax Department pages).
- [CONFIRMED, official + sources] GST cancellation: GSTR-10 within three months of the cancellation date or order, whichever is later (CBIC circular and GST Council flyer). REG-21 limit raised from 30 to 90 days from 1 October 2023, extendable (GST Council 49th meeting note; Busy summary cites Notification 38/2023-Central Tax, not opened). The old REG-21 item on this list is resolved; the FAQ now states 90 days. The 30-day period for the REG-19 order (Rule 20(2)) was not re-read today.
- [STILL OPEN] Two single-source HRA points left off the page (landlord relationship disclosure; a new declaration form). Notification 04/2026 (e-invoicing for RCM self-invoices from 1 January 2027): single source, not on the page.


## Older items checked 2026-11-22
- [CORRECTED, official] Section 446 / 271B (page: Section 271B penalty). The Finance Act 2026 replaced the 2025 Act penalty with a fixed fee under Section 428(c): Rs 75,000 for a delay up to one month, Rs 1,50,000 after that, from Tax Year 2026-27 (text of Section 428 on the Income Tax Department site; Finance Bill 2026 clause 87; Explanatory Memorandum). The page had said the amount stays the same: wrong, now fixed. 271B maps to 428 in section_map_2025.py. Not confirmed: whether any reasonable-cause relief applies to the fee (the page says so). Also seen, single sources: CBDT Circular 07/2026 extended the FY 2025-26 audit report date to 21 October 2026 and the return date to 21 November 2026; the page says only that CBDT has extended dates in some years.
- [CONFIRMED, PIB + many law-firm sources] Press Note 2 (2026 Series), 15 March 2026, amends Para 3.1.1 of the FDI Policy: non-controlling beneficial ownership up to 10% from a land-border country goes under the automatic route with reporting; above 10% or with control still needs government approval (PMLA Rule 9(3) beneficial-owner test). The "from 2 May 2026" date in the older note is dropped; the FEMA (NDI) Amendment Rules 2026 and the DPIIT procedure of 4 May 2026 are reported, not read. FDI page updated.
- [CONFIRMED, many 2026 sources] Section 44AD / 44ADA limits and rates carry forward unchanged into Section 58; 44AD keeps the five-year lock-in (reported as Section 58(7)); 44ADA has no lock-in. The earlier note that the Finance Act 2026 raised a threshold is not supported by any other source. Pages updated; still read the Act text for Section 58(7) before quoting the sub-section as law.
- [CONFIRMED] Haryana Progressive MSME and Export Promotion Policy 2026: notified 29 July 2026 (Gazette Extraordinary), five years, supersedes the 2019 MSME policy and HEEP 2020. Schemes reported notified later; page says so. Rs 4 crore and the 10%/25% figures are still NOT on the page.
- [STILL OPEN] Uttar Pradesh MSME Promotion Policy 2022 and Industrial Investment and Employment Promotion Policy 2022: no source found on extension or replacement; page keeps "as reported".
- [STILL OPEN, sources split] LLP Form 8 / Form 11 late fee: some sources say Rs 100 a day with no cap; others say the additional fee has been a slab multiple of the normal fee since 1 April 2022 (LLP (Amendment) Act 2021 and 2022 Rules), with Rs 100 a day, capped at Rs 1,00,000 (LLP) and Rs 50,000 (each designated partner), as a separate statutory penalty. The page quotes no amount. Read the MCA fee schedule before adding one.

## 2025 Act section numbers added 2026-11-22 (section_map_2025.py)
- ADDED, official text: 24 -> 22 (deductions from house property; Section 22(1)(a) is 30% of the annual value under Section 21; Income Tax Department page and Indian Kanoon text). The earlier note "Section 20 vs 22" is resolved: Section 22. The other table that said 30-35 is wrong.
- ADDED, ICAI tabular mapping (Gazette corrigendum) plus three tables: 144B -> 273 (faceless assessment). Section 532 is the schemes provision, not the same thing.
- ADDED, 3+ tables: 112A -> 198; 206C -> 394 (TCS).
- ALREADY IN THE GUIDE TABLE, now confirmed by many tables and a CBDT FAQ / a Rajya Sabha reply reported on 21 July 2026: 43B -> 37 and 43B(h) -> 37(2)(g); 148 -> 280 (notice), 143 -> 270.
- NOT ADDED (single table or tables disagree): 37 -> 34, 40 -> 35, 40A -> 36 (one table, which itself warns that tables disagree); 35 -> 45 or 135 (tables disagree); 148A -> 281 (one source); 144 -> 268 (one source, another gives a range); 92 -> 163 to 171 and 111/111A/112 -> 196 to 198 (ranges only); 195 -> 393(2); 115BBH; 54B; 50C. 56 stays unmapped inline (56(2)(x) -> 92(2)(m), but 56(2)(viib) has no counterpart).
- INLINE: on older direct-tax articles, the first bare mention of each verified section now reads, for example, "Section 54 (Section 82 of the 2025 Act)". Mentions with a sub-section, anything in headings or links, and 80G, 12A/12AB, 271B, 271K and 234G (partial or fee-based counterparts) are not changed inline; they stay in the guide table. 23 pages affected.
- Proposal-era wording on the income tax slab article ("will replace ... from FY 2026-27") rewritten in the past tense; no other such sentence found in the older articles.

## More older items checked 2026-11-22 (second pass)
- [CONFIRMED, official FAQ and section list] 234A -> 423, 234B -> 424, 234C -> 425, 234F -> 428, 234E -> 427, 234G -> 429 (Income Tax Department FAQ on Sections 423-426 and Form 66 FAQ; ICAI list of Chapter XIX). The source quoting 430/434/435 is wrong. 115JB -> 206(1) (Form 66 FAQ); 115BAA -> 200, 115BAB -> 201; 143(1) -> 270(1); 148 notice -> 280 (official FAQ). All added to section_map_2025.py.
- [CONFIRMED, 6+ sources; Rule 181 of the Income-tax Rules 2026 cited] Form 104 replaces Form 10A, Form 105 replaces Form 10AB, Form 106 replaces Form 10AC; Form 113 replaces 10BD and Form 114 replaces 10BE; registration in Section 332, approval and reporting in Section 354, the donor's deduction in Section 133 (133(1)(b)(ii)). Provisional registration is three tax years, regular five (ten for smaller organisations, Section 332(5)); Form 113 due 31 May. Cash donations above Rs 2,000 still get no deduction. Pages updated (NGO registration, Form 10BD). 80G guide text now says the donor deduction is Section 133. Not read in the Rules themselves.
- [CONFIRMED 2026-11-22] GSTR-9 / GSTR-9C for FY 2025-26: due date 31 December 2026; the GST portal has opened filing and shows that date; no extension found as of 22 November 2026 (several sources, none official). The page still says "unless extended". Recheck on the day you publish. The Section 16(4) ITC cut-off for FY 2025-26 is 30 November 2026 (earlier of that date and the annual return filing date), which is eight days away: publish the GSTR-9 page before then if you want it to be useful. Late fee (Rs 200 a day, capped at 0.25% of turnover in the commonly quoted slab) is not stated on the page; the capped slabs differ by turnover, so read the notification first.
- [CORRECTED] The older article on tax audit (direct-tax/audits hub excerpt and the article page) said the tax audit report is due 31 October. The report is due one month before the return due date: 30 September, with the return due 31 October (30 November and a 31 October report for transfer pricing cases). Fixed through the SANITIZE list. CBDT has extended these dates in some years (reported extension to 21 October 2026 for FY 2025-26; single sources); the article now says so without a date.
- [STILL OPEN] Everything else still marked CHECK above is either an item the page already hedges ("confirm the current rule") or a number the page does not quote.

## ITR due dates (2026-11-22)
- [CONFIRMED, official statements + many sources] AY 2026-27: ITR-1/ITR-2 31 July 2026; non-audit ITR-3/ITR-4 31 August 2026 (Section 139(1) as amended by the Finance Act 2026; the Income Tax Department itself posted the 31 August date); audit cases 31 October extended to 21 November 2026 and the audit report 30 September extended to 21 October 2026 (CBDT press release 28 September 2026; a formal notification was to follow, not read); transfer pricing cases 30 November 2026, report 31 October; belated 31 December 2026; revised 31 March 2027 (Finance Act 2026); ITR-U 48 months, additional tax 25/50/60/70% (Income Tax Department page and tutorial).
- [FIXED] The ITR due dates page (direct-tax/itr/last-date) had: audit cases 31 October (extended), non-audit business 31 July (now 31 August), revised return 31 December (now 31 March 2027), ITR-U 31 March 2029 (now 31 March 2031) and a placeholder WhatsApp number (wa.me/919999999999, the only one in the site). Rewritten as a hand-written page (tools/pages_batch7.py) with a status box "as on 29 November 2026": UPDATE THAT BOX when you republish. ~80 table rows in older articles ("31st July or 31st October 2026" etc.) corrected through the SANITIZE list.
- [DROPPED] Old claim of "higher TDS at 20% for non-filers" removed with the old page; not re-verified (Section 206AB was reported omitted from 1 April 2025).

## Scan of older pages for stale dates and claims (2026-11-25)
- [FIXED] Salaried and business ITR articles still said the 2025 Act "will be applicable" and that HRA and the 44AD equivalent were "expected" to continue. Now in the past tense, with the 2025 section numbers where verified and links to the HRA and Section 44AD pages (SANITIZE list).
- [CHECKED, no action] All 570 WhatsApp links use 919045222870, every page uses +919045222870 and contact@taxamc.com; the only external domains linked are wa.me, taxamc.com, Google Fonts and one www.icai.org link. 3,879 internal links and assets checked, 0 broken.
- [FLAGGED, owner decision] The word "expert" appears in the standard call-to-action text of about 50 pages ("expert CA services", "expert, industry-specific tax and compliance support") and on the homepage. It is the same kind of claim as the fee claims already removed. Left as is until the owner decides.
- [NOTE] Today is 25 November 2026. The ITR due dates page has a status box dated 25 November 2026: update it on publishing day. The Section 16(4) ITC cut-off for FY 2025-26 is 30 November 2026 and the transfer pricing ITR date is also 30 November 2026.

## "Expert" wording (2026-11-29)
- [DONE, owner decision] The word "expert" is removed everywhere at build time (neutralise_claims in scripts/build_silo.py, applied to every written page and llms.txt): "expert CA services" -> "CA services", "consult our experts" -> "consult us", "expert, industry-specific" -> "industry-specific", and any other "expert X" -> "X". No "expert" is left in the built site.
- [NOT CHANGED] "expertise" appears twice, on the virtual CFO and outsourced accounting pages ("deep tax and compliance expertise", "CA-level expertise"). The word is part of a general description, not a TaxAMC claim, but "deep ... expertise" on the outsourced accounting page could be softened if you want to be strict.
- [STATUS BOX] The ITR due dates page now says "Status as on 29 November 2026" (transfer pricing ITR date 30 November; belated 31 December). Update it again when you publish.

## Conversion features (1 December 2026)
- [NEW PAGE] main/privacy-policy.html is a general draft (source: content/_static/privacy-policy.html). It describes the WhatsApp-only enquiry form, GA4 and Google Fonts. Please read it once and confirm the wording matches how the firm handles client data; add any retention period or grievance contact the firm wants to state. It is noindex, like the disclaimer.
- [GA4 SETUP] In GA4 Admin > Custom definitions, register the event parameters `location`, `hub`, `page_type`, `service` and `percent_scrolled` as custom dimensions, or they will not appear in reports. Mark `generate_lead` as a key event.
- [GA4 NOTE] `scroll_depth` (50, 90) is a custom event; GA4's built-in `scroll` event (90%) may also appear if Enhanced Measurement is on. Name, mobile number and message are never sent to analytics.
- [BEHAVIOUR] Phone validation accepts 10 digits starting 6 to 9 (after removing +91, 91 or a leading 0). The exit-intent popup was removed from silo pages; the old popup markup is still injected (hidden) by common.js on all pages.
- [STATUS BOX] ITR due-dates page status box now reads "as on 1 December 2026"; the transfer pricing line now says the 30 November date has ended. Update again on deployment day.
- [TEST ON PHONE] Check once on a real Android and iPhone: WhatsApp opens from the lead box, the sticky bar hides on scroll down and returns on scroll up, and it hides while the keyboard is open.

## Document checklist pages (2 December 2026)
- [GST REGISTRATION DOCUMENTS] Checklists follow CBIC Circular No. 257/03/2026-GST and Notification No. 05/2026-Central Tax (both 26 October 2026, new REG-01 from 1 November 2026). Read from secondary summaries (TaxGuru, Upstox, BusinessToday); open the circular on cbic-gst.gov.in and compare Annexures II and III before publishing. Also confirm the 30-day bank account rule (rule 10A) is quoted correctly.
- [GST INVOICE FORMAT] Rule 46 fields checked against CBIC rule text and summaries. The HSN digits line (4 digits up to Rs 5 crore, 6 above) is stated as "the notified position" and should be checked against the current notification. CGST (Amendment) Rules 2026 were not reviewed for invoice changes. Section 31 time limits (30 days for services) from general knowledge: confirm.
- [ITR DOCUMENTS] General checklist, no section numbers used. The Rs 1,00,000 rent threshold for landlord PAN is from the 1961 Act practice; confirm it carries over to the 2025 Act and Rules 2026 for tax year 2026-27.
- [PVT LTD DOCUMENTS] Sources: MCA SPICe+ instructions via secondary summaries. INC-9 and DIR-2 are listed as part of the SPICe+ package; secondary sources differ on whether DIR-2 is separate. Confirm on mca.gov.in. The 182-day residency test is the Companies Act definition.
- [LLP DOCUMENTS] Written from the LLP Act 2008 and FiLLiP practice, without a fresh search. Confirm: two designated partners, one resident; Form 3 within 30 days; registered office proof; any change in FiLLiP attachments.
- [FSSAI] Turnover limits (registration up to Rs 1.5 crore; State above Rs 1.5 crore to Rs 50 crore; Central above Rs 50 crore, from 1 April 2026) are from the FSSAI order dated 13 March 2026. Perpetual validity from 1 April 2026 is from secondary sources. A Bombay High Court challenge by the Maharashtra government was reported in November 2026: check the current status. Document lists are the common ones; the FoSCoS portal shows the final list per kind of business.
- [TRADEMARK] Written from Trade Marks Rules practice (Form TM-A, TM-48, 45 classes), without a fresh search. Fees deliberately not quoted.
- [12AB/80G DOCUMENTS] General list; form numbers are not repeated on the page because practitioners report different pictures for Forms 104/105 vs 10A/10AB. Re-check against the portal.
- [BUSINESS LOAN] Lender-specific; page says so. No eligibility or approval claims made.
- [NET WORTH CERTIFICATE] Sample format is illustrative. UDIN for certificates is stated generally; confirm against the current ICAI UDIN guidelines before publishing.

## Articles and sitemap pages
- main/articles.html and main/sitemap.html are now generated by scripts/update_sitemap.py (also writes sitemap.xml). Run it after adding any page: `python3 scripts/update_sitemap.py --root <folder>`. The ~4,800 city pages are not in the toolkit; run the script with --root pointing at the real repo to list them (the sitemap splits large groups into main/sitemap-1.html, -2 ... automatically).
- sitemap.xml <lastmod> now changes only when a page's HTML changes (state in scripts/sitemap_state.json). The first run on the repo sets every page to that day.

## Privacy policy under the DPDP Act (2 December 2026)
- [CONFIRM] Commencement dates of the DPDP Act 2023 and the DPDP Rules 2025 (notified November 2025, with phased compliance). The policy does not state dates; check the current position before publishing.
- [CONFIRM] Grievance Officer name (Mayank Agarwal) and whether the firm wants a separate grievance email.
- [CONFIRM] Retention periods in section 7 (tax, GST, company law and ICAI record-keeping). Check the current limits for each record type.
- [CONFIRM] Time limit for responding to rights requests (section 8) against the DPDP Rules.
- [RECOMMENDED] Add an explicit consent tick-box above the "Continue on WhatsApp" button on the lead form, linking to this policy. Currently consent is implied by pressing the button, which the policy describes.
- [RECOMMENDED] A cookie consent banner for GA4 if the firm wants consent before analytics runs. The policy currently describes analytics as consent-based, but the site does not yet block GA4 before consent.

## ICEGATE and AD code pages (2 December 2026)
- [ICEGATE] Registration steps and documents are from secondary sources (Cashfree, eximpe, IndiaFilings, TaxGuru) and the DGFT/ICEGATE user-registration description. Confirm the current steps on icegate.gov.in before publishing.
- [ICEGATE] One source says a reference ID is valid for 15 days. The page does not state the number. Confirm on the portal.
- [ICEGATE] Helpdesk numbers and email are deliberately not included. Confirm before adding.
- [AD CODE] 14-digit format, issuance by an RBI-authorised bank, and linkage to IEC are from several secondary sources. Confirm with a bank before publishing.
- [AD CODE] Sources mention the FEMA (Export and Import of Goods and Services) Regulations, 2026, effective 1 October 2026. The page does not cite these regulations. Check whether any AD code rule changed.
- [AD CODE] Bank documents list is general. Each bank sets its own list. The page says so.

## Advocate review of privacy policy (3 December 2026, Prasoon Vashistha)
- DONE: contract ground removed; consent (section 6) and section 7 grounds used instead.
- DONE: Grievance Officer shown as the firm's proprietor, with acknowledgement in 48 hours and resolution in 90 days. CONFIRM the 48-hour acknowledgement is the firm's own commitment, and confirm the 90-day period against the final DPDP Rules.
- DONE: processor wording softened (providers act under their own published terms).
- DONE: fixed retention: enquiry data 12 months; client records 8 years after FY end (section 7(c)); GA4 14 months. CONFIRM in GA4: Admin > Data settings > Data retention = 14 months. CONFIRM the 8-year client-record period against Income-tax, GST and Companies Act limits and ICAI norms.
- PENDING (decision needed): Google Fonts load on every page and send IP to Google before consent. Fix needs the font files downloaded and hosted on taxamc.com (not possible in this environment), or removing the font link and using a system font stack (visible change to the look). Choose one.
- Effective date: advocate states the operative Rules on notice, consent and security take effect from 13 May 2027. Confirm against the notification.

## About Us page (main/about-us.html), 3 December 2026
- [CONFIRM] "Established in 2013" (from the firm's schema decision). Confirm the year and wording.
- [CONFIRM] "Run by a Chartered Accountant who handles client work personally" and the list of client types. Edit if this is not how the firm works.
- [ADD IF WANTED] ICAI membership number, years of practice, qualifications and a photo. Left out on purpose: they must come from the owner, and ICAI advertising rules limit how credentials are shown.
- [CONFIRM] "5-star rating from Google Business Profile reviews" matches the live profile.
- The About link in the navbar and footer now points to main/about-us.html instead of the short homepage section.

## About page answers (3 December 2026)
- Founded 2013: confirmed by owner.
- Owner leads client work, team of qualified professionals and staff handles it under that leadership. Page now says so with no team number.
- No owner photo.
- CA credentials: only "Chartered Accountant" is shown. No membership number or qualifications on page.

## About Us final draft (9 December 2026)
- Founder named as "CA Mayank Agarwal, Chartered Accountant" on the About page only. QA's personal-name rule is exempted for main/about-us.html only; it still applies to all other pages and to CTAs.
- "Practising since 2013" and "started in 2013 in Hapur": confirm.
- Mission statement and "Our story" wording are drafts: confirm or edit.
- Expertise list, client types and FAQ answers: confirm each is accurate for the firm.
- "Every engagement has a named point of contact": confirm this is the firm's practice.
- "Including Ghaziabad, Meerut, Noida and Delhi NCR" comes from the homepage FAQ: confirm still current.
- Founder experience: only "since 2013" is stated.

## Top bar About and IndexNow key (9 December 2026)
- Homepage top-bar About now links to main/about-us.html and reads "About Us" (build step patches the legacy homepage). Shared nav in common.js also reads "About Us".
- IndexNow key switched to c8630d12b5d9462793dd63b122dac733 (scripts/indexnow.json and key file in site root). The old key file 391cc9d4577aaa6ffc00290e1ad56767.txt was removed from the toolkit. Remove it from the repo root too.

## Google site name (9 December 2026)
- WebSite schema now uses name "TaxAMC" with alternateName "Agarwal Mayank & Company" on every page (homepage and silo pages were inconsistent).
- Google can take days to weeks to update the site name in results. Use URL Inspection on https://taxamc.com/ and request indexing after publishing.
- Search Console does not directly set site name; it follows the homepage WebSite name and the title.

## Founder name in Google results (9 December 2026)
- Homepage meta description now starts with "CA Mayank Agarwal, Chartered Accountant, leads Agarwal Mayank & Company in Hapur." (about 160 characters).
- Organization schema now includes founder: CA Mayank Agarwal (Person, jobTitle Chartered Accountant).
- Homepage title is "Chartered Accountants in Hapur | GST, Income Tax, Company Registration" (70 characters). Google may cut it near 60. Consider a shorter title.
- Google decides what it shows. Name in description and schema improves the chance, but does not guarantee display.

## Final Google title, description and site name (approved 9 December 2026)
- Homepage title: "CA in Hapur | GST, Income Tax, Company Registration" (51 characters).
- Homepage description: "CA Mayank Agarwal leads Agarwal Mayank & Company, Chartered Accountants in Hapur. GST, Income Tax, Company Registration, Accounting, Trademark and ROC compliance, online across India." (183 characters; Google may cut the end).
- WebSite name (site name in results): "TaxAMC | CA Mayank Agarwal", with alternate names "TaxAMC" and "Agarwal Mayank & Company".
- Google decides what it shows, and may take days or weeks to update.

## Freelancers, Creators and Gig Workers hub (9 December 2026)
- [GST THRESHOLD] Rs 20 lakh (normal states) and Rs 10 lakh (special category states) for services; verified against several secondary sources. CONFIRM the current special category state list on the CBIC/GST portal, as sources differ.
- [LUT] Form GST RFD-11 before the first export invoice: from secondary sources. Confirm on the portal.
- [INTER-STATE SERVICES] Exemption conditions for inter-state services by small suppliers: confirm the current notification before the page is relied on.
- [CREATOR INCOME] Classification as business or professional income, and whether the presumptive scheme applies to content businesses: CONFIRM with a CA. The page does not say the scheme applies.
- [FOREIGN PLATFORM / OIDAR] Export treatment of AdSense and creator-fund payouts, reverse charge on platform fees and OIDAR rules: CONFIRM each stream. Page explains the approach but does not conclude on each stream.
- [GIG WORKERS] Section 9(5) platform GST categories and the e-commerce exemption (65/2017-Central Tax): CONFIRM categories and current notification. Section 194-O TDS reference: confirm applicability to the worker's payouts.
- [SPONSORSHIP TDS] Which TDS section (194J, 194R or other) applies to brand deals: CONFIRM. The page does not name a section.
- [LLP] Audit thresholds under the LLP Act and annual filing forms: CONFIRM current limits.
- [CONTENT] Hub intro and pillar intros are drafts. Confirm wording.

## Online sellers and US staffing pages (9 December 2026)
- [REALISATION PERIOD] Conflict in sources. Newer sources (EY, AZB, Taxmann, Legal500) say 9 months from invoice for services, and 12 months where invoiced in rupees, effective 1 October 2026 under the FEMA (Export and Import of Goods and Services) Regulations, 2026. One older source says 15 months. Confirm against the RBI notification before publishing. The US staffing page quotes 9 and 12 months and says to confirm with the bank.
- [EDF/EDPMS REPORTING] A news report says freelancers and service exporters face confusion over EDF filings. Page does not cover reporting forms; confirm before adding.
- [ONLINE SELLERS] Registration rules for e-commerce sales and TCS treatment: confirm current GST notifications and platform rules.
- [US STAFFING] Staffing licences in any state, US-side tax and corporate advice, and transfer pricing points are flagged in the page but not researched. Confirm.
- [IEC] Page says IEC is generally for goods. Confirm with CA.
- [CONTENT] Hub and pillar intros are drafts.

## Corrections of 13 December 2026
- CCFS-2026: closed 15 September 2026 (GC 04/2026, copy of the circular read on a professional site). Silo page and old article rewritten as closed.
- FSSAI limits: confirmed from the FSSAI order dated 13 March 2026 on fssai.gov.in. CHECK: activity-based Central licence rules and status of registrations issued before 1 April 2026 on FoSCoS. CHECK: the issue timelines and penalty amount in the article (not re-verified).
- LLP Form 8/11 additional fee: slab multiple since 1 April 2022, from secondary sources. CHECK: the official fee table (LLP amendment rules, 2022) on mca.gov.in.
- AOC-4 / MGT-7: GC 05/2026 dated 24 October 2026 (copy of the circular read). REMOVE the dated relief box after 31 January 2027.

## direct-tax/litigation/defective-return-139-9 (drafted 13 December 2026)
- OK (official): portal response steps from the incometax.gov.in e-Proceedings manual; Section 263(7) text (15 days, extension, invalid return, condonation) from the Income Tax Department site, read as a search extract.
- OK (official, search extract): Section 139(9) time limit, extension, invalid return and condonation.
- CHECK: the examples of common defects are practical examples, not a copy of the Explanation; Rule 166 of the Income-tax Rules 2026.

## direct-tax/litigation/rectification-154 (drafted 13 December 2026)
- OK (official, search extracts): Section 287(8)-(9) time limits; Section 536(2)(c) tax-year rule; portal request types (incometax.gov.in help).
- OK (13 December 2026): Section 154(1A), (3), (7), (8) from the Income Tax Department site (search extracts). Section 287(4), (8), (9) from the same site; 287(2) from reproductions of the Act text.

## gst/litigation/drc-03-voluntary-payment (drafted 13 December 2026)
- OK: DRC-03A eligibility (GSTN advisory dated 5 November 2024, copy on gstat.gov.in).
- OK (13 December 2026): penalty table against CBIC Act text for sections 73, 74 and 74A (search extracts); ledger use per CBIC Circular 172/04/2022-GST.
- CHECK: GST portal menu names for DRC-03 (from professional guides).

## direct-tax/tds/traces-default-resolution (drafted 13 December 2026)
- OK (official FAQ on transition, read through search extracts): corrections for periods up to FY 2025-26 stay under the 1961 Act framework.
- OK (13 December 2026, official site, search extracts): s.397(3)(f) two-year limit including statements under s.200 of the 1961 Act; s.399; s.427 fee; s.398 interest rates (department TDS FAQ).
- CHECK: form numbers 138/140/143/144 (professional sources); TRACES menu and correction steps; relief certificate where the payee has paid tax.

## gst/registration/amendment (drafted 13 December 2026)
- OK: Rule 19 and FORM GST REG-14 instructions from Notification 05/2026-Central Tax dated 26 October 2026 (copy on tutorial.gst.gov.in).
- CHECK: portal menu names; Rule 10A wording; document examples.
- CHECK OTHER LIVE PAGES: the same notification changes rules 20 and 21 (1 November 2026) and rules 21A, 22 and 23A (1 April 2027). Review the GST registration, cancellation and revocation pages.

## Corrections of 13 December 2026 (GST)
- OK: rules 19, 20 and 21 per Notification 05/2026-Central Tax.
- CHECK: departmental cancellation grounds under section 29(2) and the GSTR-10 wording (section 45) against the Act text.
- REVIEW before 1 April 2027: rules 21A, 22 and 23A change (cancellation and revocation pages).

## Second check, 13 December 2026
- OK: GST officer cancellation grounds (section 29(2)); GSTR-10 timing (section 45, ICAI handbook); LLP additional fee slabs (MCA instruction kit); Forms 138, 140, 143, 144 (Income Tax Department).
- FSSAI: registration timeline and penalty lines softened. CHECK: current penalty under the FSS Act before quoting any amount.
- CHECK: GST portal and TRACES menu names; Rule 10A wording on the GST amendment page.

## Director KYC (13 December 2026)
- OK: once in three financial years from 31 March 2026 (PIB release).
- CHECK: 30 June due date wording, time limit for reporting changes and reactivation fee against the MCA rules.

## corporate-compliance/roc-annual-compliance/dpt-3-msme-1 (drafted 15 December 2026)
- OK: MSME-1 periods, due dates, 45-day test and acceptance rule from the Specified Companies Order, 2019 (reproductions of the Order). DPT-3 due date 30 June (several current professional sources agree).
- OK (15 December 2026): Rule 16 and 16A(3) wording (30 June, information as on 31 March duly audited), via reproductions; auditor's certificate only for a return of deposits (MCA clarification of 24 June 2019, per a professional FAQ).
- CHECK: whether a company with nothing to report must file a nil DPT-3 (sources silent); DPT-3 late fee and section 405(4) penalty (amounts left off on purpose).

## corporate-compliance/roc-annual-compliance/auditor-resignation-adt-3 (drafted 15 December 2026)
- OK: Section 140(2) and Rule 8 wording (reproductions of the Act and Rules): auditor files ADT-3 within 30 days with the company and the Registrar; CAG copy for section 139(5) companies.
- OK (15 December 2026, text of the Act via ICSI and other reproductions): s.139(8) (Board within 30 days; members' approval within three months of the Board's recommendation); s.140(1) special resolution plus previous Central Government approval; s.140(2); s.140(3) applies to the auditor.
- CHECK: date from which the 15 days for ADT-1 run (Rule 4); Form ADT-2 detail; s.140(3) fine amount (left off on purpose); listed-company disclosure rules.

## corporate-compliance/company-closure/llp-strike-off-form-24 (drafted 15 December 2026)
- OK (professional sources, several agree): Form 24 under Rule 37; one year of inactivity; consent of all partners; nil statement of accounts certified by a CA within 30 days; indemnity bond; affidavit.
- OK (15 December 2026, text of LLP Rules 2009 as amended, via reproductions): rule 37(1)(b) one year and consent of all partners; (1A) overdue Form 8 and Form 11 up to the end of the year business ceased; one-month notice; Gazette notice and dissolution; designated partners' liability continues; C-PACE processing.
- CHECK: restoration time limit (page gives no number); GST and tax steps; Form 24 fee (not on page).

## direct-tax/tds/tan-registration (drafted 17 December 2026)
- OK (Income Tax Department section navigator and penalties page): 203A maps to 397(1); 272BB maps to 468; Rs 10,000 per failure; reasonable cause relief (273B).
- OK (17 December 2026, several 2026 sources incl. a quote of Protean's page title): Form 135 / Form 134 under Rule 216 of the Income-tax Rules, 2026, replacing Form 49B from 1 April 2026.
- CHECK: Protean portal steps and menu names; exemption wording for 194-IA, 194-IB and 194M; whether section 471 also covers quoting an incorrect TAN; documents Rule 216 requires; fee (left off on purpose).

## schemes-and-finance/loans/turnover-certificate (drafted 17 December 2026)
- OK (ICAI UDIN FAQs, 4th edition): UDIN mandatory on all certificates since 1 February 2019, turnover certificate named; Guidance Note on Reports or Certificates for Special Purposes (Revised 2016).
- CHECK: current ICAI guidance on certifying turnover of an unaudited entity; any ICAI update after the 2024 FAQ edition; wording on GST-exclusive turnover (depends on the receiving authority).

## direct-tax/capital-gains/nri-property-sale-tds (drafted 17 December 2026) and TAN page update
- OK (several 2026 professional sources agree): s.195 to s.393(2); 12.5% LTCG without indexation from 23 July 2024; slab rate for STCG; full consideration unless lower deduction certificate; Form 13 to Form 128 under s.395; Form 27Q to Form 144 (Form 144 also confirmed earlier from the Income Tax Department).
- OK (several sources, Notification 121/2026 dated 22 September 2026): from 1 October 2026 a resident individual or HUF buyer from a non-resident uses PAN and Form 141 Schedule E without a TAN.
- OK (17 December 2026): Notification 121/2026 (Gazette text on the Income Tax Department site): Form 141 Schedule E for section 393(2) property purchases by a resident individual or HUF, with a section 395 certificate field. NRI rate 12.5% without indexation whatever the purchase date; the 20% indexed option is for resident individuals and HUFs only (several sources, Finance (No. 2) Act 2024).
- CHECK: surcharge slabs on capital gains (cap of 15%); Finance Act 2026 text on section 397 (TAN exemption); Forms 145/146 for remittance (single source; page says check on portal); 30-day deposit period (left off the page); exemption sections under both Acts.

## gst/returns-and-compliance/itc-02-transfer (drafted 17 December 2026)
- OK (reproductions of Rule 41, GSTN manual extract, several professional articles): section 18(3), Rule 41, certificate by CA or Cost Accountant, acceptance by transferee, demerger apportionment by asset value with the Explanation on value of assets.
- OK (17 December 2026): Rule 41(1)-(4) and the demerger proviso and Explanation checked against the CBIC text of Rule 41; Gujarat and Bombay High Court rulings on different-State transfers noted (page does not change).
- CHECK: Rule 41A and ITC-02A wording; whether any 2025 or 2026 amendment changed Rule 41; treatment of unclaimed stock credit (page only says a different route applies); inter-state transfer position; portal steps.

## Section 446 page sweep (2026-12-19)
- OK: no built page cites Section 446 in its text. Earlier hits for "446" were SVG path data. Item 5 needs no page changes until the enacted Section 428(c) wording is confirmed.

## Company AOC-4 / MGT-7 fees (2026-12-19)
- OK: Rs 100 per day per form, no upper cap, from the original due date (Section 403; Companies (Registration Offices and Fees) Rules 2014, in force since 1 July 2018). Applies to AOC-4 family and MGT-7/MGT-7A.
- OK: FY 2025-26 relief under MCA General Circular 05/2026 (24 October 2026): no additional fee for AOC-4 family up to 31 December 2026; MGT-7/MGT-7A up to 31 January 2027. Relaxation of fees only; AGM deadline not extended. Normal filing fee still applies.
- DONE 2026-12-19: no page changes needed. pvt-ltd-aoc4-mgt7 already states the FY 2025-26 relief correctly; the roc-annual-compliance hub shows Rs 100/day, no cap. Company-closure line is generic and accurate.

## GST cancellation Rule 20 (2026-12-19)
- SOURCE: Notification 05/2026-CT (G.S.R. 919(E), 26 Oct 2026, effective 1 Nov 2026) rewrote Rule 20: apply within 30 days of the triggering event (not for death of sole proprietor). Notification 08/2026-CT (25 Nov 2026, effective 1 Dec 2026) replaced sub-rules (5) and (6): automatic electronic cancellation where returns and dues are cleared; the Rs 2.5 lakh monthly output-tax ceiling no longer applies.
- DONE: templates/gst-cancellation.html (repo) edited; 202 city pages regenerated with --services gst-cancellation (only those files changed). Silo gst/registration/cancellation/index.html corrected in toolkit and repo; Rule 20 30-day wording was already there.
- STILL TO CHECK (not approved, not changed): the template's GSTR-10 'within 3 months' and Rs 200/day late-fee lines for voluntary cancellation.

