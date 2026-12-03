"""Check managed terms in the IEEE manuscript and its self-contained exhibits."""

from bisect import bisect_right
import re

from manuscript_style_checks import blank


# Match the editorial terminology, including common singular/plural variants.
# Longer forms that have independent meanings have separate entries.
TERMS = {
    "A3C": r"asynchronous advantage actor[- ]+critic",
    "AI": r"artificial intelligence",
    "BS": r"base stations?",
    "CI": r"confidence intervals?",
    "CNN": r"convolutional neural networks?",
    "CPU": r"central processing units?",
    "DAG": r"directed acyclic graphs?",
    "DNN": r"deep neural networks?",
    "DP": r"dynamic programming",
    "DQN": r"deep Q[- ]+networks?",
    "DRL": r"deep reinforcement learning",
    "FP16": r"16[- ]+bit floating[- ]+point(?: precision)?",
    "GA": r"genetic algorithms?",
    "HIL": r"hardware[- ]+in[- ]+the[- ]+loop",
    "HTTP": r"Hypertext Transfer Protocol",
    "ILP": r"integer linear programming",
    "ISCC": r"integrated sensing, communication, and computation",
    "KKT": r"Karush[- ]+Kuhn[- ]+Tucker",
    "LLM": r"large language models?",
    "LoS": r"line of sight",
    "LSTM": r"long short[- ]+term memory",
    "MADDPG": r"multi[- ]+agent deep deterministic policy gradient",
    "MAPPO": r"multi[- ]+agent proximal policy optimization",
    "MEC": r"mobile edge computing",
    "MILP": r"mixed[- ]+integer linear programming",
    "NR": r"not reported",
    "ONNX": r"Open Neural Network Exchange",
    "OODA": r"observe, orient, decide, act",
    "PPO": r"proximal policy optimization",
    "PRISMA": r"Preferred Reporting Items for Systematic Reviews and Meta[- ]+Analyses",
    "R1": r"Nguyen Minh Hieu",
    "R2": r"Nguyen Hoang Dung",
    "RL": r"reinforcement learning",
    "RQ": r"research questions?",
    "SAC": r"soft actor[- ]+critic",
    "SD": r"standard deviations?",
    "STAR-RIS": r"simultaneously transmitting and reflecting reconfigurable intelligent surfaces?",
    "UAV": r"(?:unmanned|uncrewed) aerial vehicles?",
    "fps": r"frames per second",
}

# Study/model names, source-specific configuration labels, units, and evidence
# locator codes are outside the registry. These compound labels are masked
# because they contain a separate managed term as a substring.
SOURCE_NAMES = re.compile(r"\b(?:Fast(?:er)? R-CNN|R-CNN|RDI-LLM|Orion-DP|SAC2)\b|\bSAC\s*\$\^2\$")
ENVIRONMENT = re.compile(r"\\begin\s*\{(abstract|table\*?|figure\*?)\}(.*?)\\end\s*\{\1\}", re.S)
CAPTION = re.compile(r"\\caption\*?(?:\[[^\]]*\])?\s*\{")
TABULAR = re.compile(r"\\begin\{tabular\*?\}.*?\\end\{tabular\*?\}", re.S)
REFERENCE = re.compile(r"\\(?:label|ref)\s*\{([^{}]+)\}")
FRONT_MATTER = re.compile(r"\\begin\s*\{document\}")
METADATA = re.compile(
    r"\\(?:[A-Za-z]*cite[A-Za-z]*|nocite|label|(?:eq|page)?ref|doi|nolinkurl|url)"
    r"\*?\s*(?:\[[^\]]*\]\s*){0,2}\{[^{}]*\}|"
    r"\\(?:href|hyperlink)\s*\{[^{}]*\}|"
    r"\\includegraphics(?:\[[^\]]*\])?\s*\{[^{}]*\}|"
    r"\\definecolor(?:\s*\{[^{}]*\}){3}|"
    r"\\(?:node|draw|fill|path)\s*\[[^\]]*\]|"
    r"https?://[^\s}\]]+"
)
# These labels are already introduced in the article or identify reviewers and
# research questions. They do not need repeating inside each float.
INHERITED_BY_FLOAT = {"AI", "PRISMA", "R1", "R2", "RQ", "UAV"}


def flatten(entry, sources, tex_input, resolve):
    """Expand literal includes in order and map offsets to their source files."""
    chunks, locations = [], []
    length = 0

    def append(path, text, start):
        nonlocal length
        if text:
            locations.append((length, path, start))
            chunks.append(text)
            length += len(text)

    def visit(path, ancestors):
        if path in ancestors:
            return
        text = sources[path]
        cursor = 0
        for hit in tex_input.finditer(text):
            append(path, text[cursor:hit.start()], cursor)
            visit(resolve(path, hit[1]), (*ancestors, path))
            cursor = hit.end()
        append(path, text[cursor:], cursor)

    visit(entry, ())
    return "".join(chunks), locations


def normalized(text):
    text = SOURCE_NAMES.sub(blank, METADATA.sub(blank, text))
    text = re.sub(r"\\[A-Za-z]+\*?", blank, text)
    return text.translate(str.maketrans("~{}–", "   -")).replace("--", "- ")


def word_pattern(term):
    if term == "RQ":
        return r"RQ[1-5]"
    if term == "fps":
        return r"(?:fps|FPS)"
    return rf"{term}s?"


def definition_pattern(term, expansion):
    word = word_pattern(term)
    return re.compile(
        rf"(?:\b(?i:{expansion})\s*\(\s*{word}\b|"
        rf"\b{word}\s*(?::|denotes?|means?)\s*(?i:{expansion})\b)"
    )


def caption_text(source):
    """Allow nested formatting and citations in literal caption arguments."""
    for match in CAPTION.finditer(source):
        depth = 1
        for index in range(match.end(), len(source)):
            if source[index] == "{":
                depth += 1
            elif source[index] == "}":
                depth -= 1
                if depth == 0:
                    yield source[match.end():index]
                    break


def check_abbreviations(entry, sources, tex_input, resolve, report):
    if entry.name == "main_vi.tex":
        return
    original, locations = flatten(entry, sources, tex_input, resolve)
    if not locations:
        return
    offsets = [item[0] for item in locations]

    def emit(code, offset, detail):
        start, path, initial = locations[bisect_right(offsets, offset) - 1]
        report(code, path, sources[path], offset - start + initial, detail)

    document = FRONT_MATTER.search(original)
    content_start = document.end() if document else 0
    # Acknowledgments are part of the body. The references and BibTeX inputs do
    # not constitute first uses and their titles must not define earlier prose.
    ending = re.search(r"\\(?:bibliography\s*\{|begin\{thebibliography\})", original[content_start:])
    end = content_start + ending.start() if ending else len(original)
    # Preserve original offsets. TeX's nonbreaking space and hyphens can be
    # normalized without deleting characters.
    original_body = original[content_start:end]
    exhibits = list(ENVIRONMENT.finditer(original_body))
    body = normalized(ENVIRONMENT.sub(blank, original_body))
    scopes = [("body", content_start, body)]
    scopes.extend(("abstract", content_start + m.start(2), normalized(m[2]))
                  for m in exhibits if m[1] == "abstract")
    definitions = {term: definition_pattern(term, expansion) for term, expansion in TERMS.items()}
    tokens = {term: re.compile(rf"(?<!\w){word_pattern(term)}(?!\w)") for term in TERMS}

    for scope, start, text in scopes:
        for term, token in tokens.items():
            first = token.search(text)
            if first and not any(m.start() <= first.start() < m.end()
                                 for m in definitions[term].finditer(text)):
                emit("ABBREVIATION", start + first.start(), f"define {first[0]} at first {scope} use")

    named_legends = {}
    for exhibit in exhibits:
        if exhibit[1] == "abstract":
            continue
        definition_text = "\n".join(caption_text(exhibit[2]))
        if exhibit[1].startswith("table"):
            definition_text += "\n" + TABULAR.sub("", exhibit[2])
        else:
            # TikZ labels can supply a legend rather than repeating it in the caption.
            definition_text += "\n" + exhibit[2]
        legend = normalized(definition_text)
        keys = REFERENCE.findall(exhibit[2])
        continuation = keys[0] if keys and "(continued)" in exhibit[2] else None
        if continuation:
            legend += "\n" + named_legends.get(continuation, "")
        if keys and not continuation:
            named_legends[keys[0]] = legend
        text = normalized(exhibit[2])
        for term in sorted(TERMS.keys() - INHERITED_BY_FLOAT):
            first = tokens[term].search(text)
            if first and not definitions[term].search(legend):
                emit("ABBREVIATION_LEGEND", content_start + exhibit.start(2) + first.start(),
                     f"define {first[0]} in this {exhibit[1].rstrip('*')} caption or legend")
