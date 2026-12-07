"""مولّد تلقائياً — مكتبة diffidm لـ APL.

مكتبة diffidm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية diffidm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIFFIDM_FUNCS = {
    "ديفيدم_لير_IDM_لير": "diffidm.layer.IDMLayer",
    "ديفيدم_لير_IDM_لير_ابلي": "diffidm.layer.IDMLayer.apply",
    "ديفيدم_لير_IDM_لير_سوفت_أدنى_قيّد": "diffidm.layer.IDMLayer.soft_min_clamp",
    "ديفيدم_لير_IDM_لير_كومبوت_اكسيليراتيون": "diffidm.layer.IDMLayer.compute_acceleration",
    "ديفيدم_لير_IDM_لير_كومبوت_وبتيمال_سباسينج": "diffidm.layer.IDMLayer.compute_optimal_spacing",
}

DIFFIDM_CONSTS = {
    "ديفيدم_لير_IDM_DELTA": "diffidm.layer.IDM_DELTA",
}

IMPORT_MODULES = ['diffidm', 'diffidm.layer']
IMPORT_CHECK = r"(?<![\w.])(?:diffidm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIFFIDM_HELP = [
    "# diffidm - مكتبة diffidm للغة APL",
]

_DIFFIDM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _diffidm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIFFIDM_CONSTS:
        return DIFFIDM_CONSTS[word]
    if word in DIFFIDM_FUNCS:
        return DIFFIDM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIFFIDM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIFFIDM_TOKEN.sub(_diffidm_replace, text)
