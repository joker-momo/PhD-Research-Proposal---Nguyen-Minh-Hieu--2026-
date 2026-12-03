"""Source-level checks for the optional HK261 HCMUT writing profile."""

import re

TITLE = re.compile(r"\\title\s*\{([^{}]*)\}")
KEYWORDS = re.compile(
    r"\\begin\s*\{IEEEkeywords\}(.*?)\\end\s*\{IEEEkeywords\}|\\keywords\s*\{([^{}]*)\}",
    re.S,
)
CITE_KEYS = re.compile(
    r"\\(?:cite[A-Za-z]*|(?:auto|text|paren|foot|no|bstctl)cite)"
    r"\*?\s*(?:\[[^\]]*\]\s*){0,2}\{([^{}]+)\}"
)
BIB_KEY = re.compile(r"(?mi)^\s*@(?!comment\b|string\b|preamble\b)\w+\s*[{(]\s*([^,\s{}()]+)\s*,")
HCMUT = re.compile(r"Ho\s+Chi\s+Minh\s+City\s+University\s+of\s+Technology|\bHCMUT\b", re.I)
VNU = re.compile(r"Vietnam\s+National\s+University[\s,–-]+Ho\s+Chi\s+Minh\s+City|\bVNU[\s–-]+HCM\b", re.I)
OTHER_INSTITUTION = re.compile(r"\b(?:university|institute|polytechnic|college|academy)\b", re.I)
RESULT_SIGNAL = re.compile(r"\b(?:\d+\s+(?:studies|reports|papers)|\d+(?:\.\d+)?\s*(?:\\?%|ms\b|fps\b)|findings\s+show)")

MANUAL_SUBMISSION = (
    "Verify the purpose of publication, first or corresponding author status, supervisor inclusion, "
    "institutional address, applicable funding acknowledgment and final approval with the authors. "
    "Verify the venue, indexing, template, cover letter and declarations against their current requirements."
)
MANUAL_CONTENT = (
    "Check the abstract's four functions, title and keyword fit, reproducibility, "
    "Methods–Results alignment, Discussion evidence, figure readability and reference metadata."
)


def check_hcmut_structure(sources, entry, word, report):
    titles = [(path, text, match) for path, text in sources.items() for match in TITLE.finditer(text)]
    if len(titles) != 1 or not word.search(titles[0][2][1]):
        report("HCMUT_TITLE", entry, "", 0, "expected one nonempty literal title")
    else:
        path, text, title = titles[0]
        count = len(word.findall(re.sub(r"\\[A-Za-z]+\*?", "", title[1])))
        if count >= 20:
            report("HCMUT_TITLE", path, text, title.start(), f"{count} words; expected fewer than 20")
        acronyms = re.findall(r"\b[A-Z]{2,}[0-9]*s?\b", title[1])
        if acronyms:
            report("HCMUT_TITLE_ABBR", path, text, title.start(), f"review title shorthand: {', '.join(acronyms)}", note=True)
    if not any(word.search(match[1] or match[2]) for text in sources.values() for match in KEYWORDS.finditer(text)):
        report("HCMUT_KEYWORDS", entry, "", 0, "expected nonempty keywords")


def check_hcmut_bibliography(sources, bibliography, report):
    entries = {match[1] for text in bibliography.values() for match in BIB_KEY.finditer(text)}
    used = set()
    include_all = False
    for path, text in sources.items():
        for match in CITE_KEYS.finditer(text):
            for key in (item.strip() for item in match[1].split(",")):
                if not key or key.startswith("#"):
                    continue
                if key == "*" and match[0].startswith(r"\nocite"):
                    include_all = True
                    continue
                if key not in entries:
                    report("HCMUT_CITE_KEY", path, text, match.start(), f"{key!r} absent from bibliography")
                used.add(key)
    if not include_all:
        for path, text in bibliography.items():
            unused = sorted({match[1] for match in BIB_KEY.finditer(text)} - used)
            if unused:
                report("HCMUT_UNUSED_BIB", path, text, 0, f"{len(unused)} entries lack a literal citation: {', '.join(unused[:8])}", note=True)


def check_hcmut_affiliation(entry, text, email, report):
    preamble, separator, _ = text.partition(r"\maketitle")
    author = re.search(r"\\author\s*\{", preamble)
    if not separator or not author:
        report("HCMUT_AFFILIATION", entry, "", 0, "could not locate author block before maketitle")
        return
    block = preamble[author.end():]
    hcmut = HCMUT.search(block)
    if not hcmut or OTHER_INSTITUTION.search(block[:hcmut.start()]) or not VNU.search(block, hcmut.end()):
        report("HCMUT_AFFILIATION", entry, text, author.start(), "expected HCMUT first, followed by VNU-HCM")
    addresses = list(email.finditer(block))
    if not addresses:
        report("HCMUT_EMAIL", entry, text, author.start(), "expected an @hcmut.edu.vn author email")
    seen = set()
    for address in addresses:
        value = address[0].casefold()
        if value not in seen and not value.endswith("@hcmut.edu.vn"):
            report("HCMUT_EMAIL", entry, text, author.end() + address.start(), f"non-HCMUT author email: {address[0]}")
        seen.add(value)
