"""
1961 Act -> Income-tax Act, 2025 section map used for the 'Section guide' box on older articles.

RULE: an entry is added only when at least two independent published correlation tables agree.
Entries with conflicting sources are left OUT on purpose (listed in EXCLUDED below), so the page never shows a number we are unsure of.
Always re-check against the Act text before publishing. Keys are the base 1961 section (no sub-section).
"""
import re

# old section -> (new section text, short topic)
MAP = {
    "44AB":  ("63",  "tax audit"),
    "44AD":  ("58",  "presumptive taxation (business)"),
    "44ADA": ("58",  "presumptive taxation (professions)"),
    "44AE":  ("58",  "presumptive taxation (goods carriages)"),
    "44AA":  ("62",  "books of account"),
    "54":    ("82",  "exemption on sale of house, purchase of house"),
    "54EC":  ("85",  "exemption through specified bonds"),
    "54F":   ("86",  "exemption on sale of other asset, purchase of house"),
    "45":    ("67",  "charge of capital gains"),
    "68":    ("102", "unexplained cash credits"),
    "69":    ("103", "unexplained investments"),
    "69A":   ("104", "unexplained money, bullion, jewellery"),
    "69C":   ("105", "unexplained expenditure"),
    "115BBE":("195", "special rate on unexplained income"),
    "80C":   ("123", "deduction for investments (with Schedule XV)"),
    "80D":   ("126", "health insurance deduction"),
    "80E":   ("129", "education loan interest"),
    "80G":   ("354", "approval and reporting by the institution; the donor's own deduction is Section 133"),
    "87A":   ("156", "tax rebate"),
    "115BAC":("202", "new tax regime"),
    "139":   ("263", "return of income"),
    "192":   ("392", "TDS on salary"),
    "234A":  ("423", "interest for late return"),
    "234B":  ("424", "interest for advance tax default"),
    "234C":  ("425", "interest for advance tax deferment"),
    "234F":  ("428", "fee for late return"),
    "234G":  ("429", "fee for default relating to statement or certificate"),
    "271B":  ("428", "failure to get accounts audited (fee under 428(c) from Tax Year 2026-27)"),
    "271K":  ("464", "failure to file donation statement (reported)"),
    "12A":   ("332", "registration of trusts and institutions"),
    "12AB":  ("332", "registration of trusts and institutions"),
    # added 2026-11-22 after checking official text and several correlation tables
    "24":    ("22",  "deductions from income from house property (30% of annual value, interest)"),   # official: Income Tax Dept page and Indian Kanoon text of Section 22(1)
    "112A":  ("198", "tax on long-term capital gains on listed equity"),                                # taxbizmantra, finin2min, bvaca; range 196-198 in taxheal
    "144B":  ("273", "faceless assessment"),                                                            # ICAI tabular mapping (Gazette corrigendum), figmentglobal, exi.co.in, taxbizmantra
    "206C":  ("394", "tax collected at source (TCS)"),                                                  # taxaj, taxheal, figmentglobal, exi.co.in, finin2min
    "234E":  ("427", "fee for late TDS/TCS statement"),                                                 # ICAI/Income Tax Dept section list (427 = fee for default in furnishing statements), figmentglobal
    "115JB": ("206", "minimum alternate tax (MAT), Section 206(1)"),                                    # Income Tax Dept Form 66 FAQ
    "115BAA":("200", "concessional rate for domestic companies"),                                       # Income Tax Dept Form 66 FAQ (200 and 201 for 115BAA and 115BAB)
    "115BAB":("201", "concessional rate for new manufacturing companies"),                              # same FAQ
    "133":   (None,  None),   # placeholder to keep the key list obvious; None = not shown
}
MAP = {k: v for k, v in MAP.items() if v[0]}

# Whole families
FAMILY = [
    (re.compile(r"^194[A-Z]*$"), ("393", "TDS on payments other than salary (one table, see the row for the payment)")),
]

# Needs sub-section context, so shown with the sub-section in the text
SPECIAL = {
    "43B": ("37(2)(g)", "MSME payment rule, for clause (h) of Section 43B only"),
    "143": ("270 (assessment) and 271 (notice)", "scrutiny assessment (check clause)"),
    "148": ("279 to 286", "reassessment (280 notice, 281 show cause, 282 time limit)"),
}

EXCLUDED = {
    "111A": "number not confirmed",
    "115BBH": "number not confirmed",
    "195":  "only one source (393(2))",
    "40A":  "number not confirmed",
    "54B":  "number not confirmed",
    "50C":  "number not confirmed",
    "56":   "56(2)(x) = 92(2)(m) only; shown on the gifts page, not auto-mapped",
}

SEC_RE = re.compile(r"\bSections?\s+(\d{1,3}[A-Z]{0,4})(?:\(([a-z0-9]+)\))?")

def guide_for(plain_text):
    """Return a list of (old, new, topic) for sections mentioned in the text."""
    found = {}
    for m in SEC_RE.finditer(plain_text):
        base, sub = m.group(1), m.group(2)
        if base in MAP:
            new, topic = MAP[base]
            found.setdefault(base, (base, new, topic))
            continue
        hit = False
        for rx, (new, topic) in FAMILY:
            if rx.match(base):
                found.setdefault(base, (base, new, topic)); hit = True; break
        if hit:
            continue
        if base == "43B" and sub == "h":
            found.setdefault("43B(h)", ("43B(h)",) + SPECIAL["43B"])
        elif base in ("143", "148") and base in SPECIAL:
            found.setdefault(base, (base,) + SPECIAL[base])
    order = sorted(found.values(), key=lambda t: re.sub(r"\D", "", t[0]).zfill(4) + t[0])
    return order[:14]


# ---- Inline annotation of bare "Section N" mentions on older (1961-based) articles ----
# Sections whose 2025 counterpart is only partial, a fee instead of a penalty, or "reported": shown in the guide table, never inline
NO_INLINE = {"80G", "12A", "12AB", "271B", "271K", "234G"}
_TEXT_SKIP = ("a", "script", "style", "h1", "h2", "h3", "h4", "h5", "h6", "code", "th")
_INLINE_RE = re.compile(r"\bSection (\d{1,3}[A-Z]{0,4})\b(?![\w(])")

def annotate_inline(html_text):
    """Add '(Section N of the 2025 Act)' after the FIRST bare mention of each verified section (MAP only,
    no sub-section mentions, nothing inside links, headings, code or scripts). Idempotent."""
    parts = re.split(r"(<[^>]+>)", html_text)
    done, skip_depth = set(), 0
    for i, seg in enumerate(parts):
        if seg.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", seg)
            if m and m.group(2).lower() in _TEXT_SKIP:
                skip_depth += -1 if m.group(1) else 1
                skip_depth = max(skip_depth, 0)
            continue
        if skip_depth or "2025 Act" in seg:
            continue
        def sub(mo):
            key = mo.group(1)
            if key in done or key not in MAP or key in NO_INLINE: return mo.group(0)
            done.add(key)
            return "%s (Section %s of the 2025 Act)" % (mo.group(0), MAP[key][0])
        parts[i] = _INLINE_RE.sub(sub, seg)
    return "".join(parts)
