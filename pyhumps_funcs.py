"""مولّد تلقائياً — مكتبة pyhumps لـ APL.

مكتبة humps للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية humps، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYHUMPS_FUNCS = {
    "هومبس_مين_باسكاليز": "humps.main.pascalize",
    "هومبس_مين_ديباسكاليز": "humps.main.depascalize",
    "هومبس_مين_ديكاميليز": "humps.main.decamelize",
    "هومبس_مين_ديكيبابيز": "humps.main.dekebabize",
    "هومبس_مين_كاميليز": "humps.main.camelize",
    "هومبس_مين_كيبابيز": "humps.main.kebabize",
    "هومبس_مين_هل_باسكالكاس": "humps.main.is_pascalcase",
    "هومبس_مين_هل_سناكيكاس": "humps.main.is_snakecase",
    "هومبس_مين_هل_كاميلكاس": "humps.main.is_camelcase",
    "هومبس_مين_هل_كيبابكاس": "humps.main.is_kebabcase",
}

PYHUMPS_CONSTS = {
}

IMPORT_MODULES = ['humps', 'humps.main']
IMPORT_CHECK = r"(?<![\w.])(?:humps)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYHUMPS_HELP = [
    "# pyhumps - مكتبة humps للغة APL",
]

_PYHUMPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyhumps_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYHUMPS_CONSTS:
        return PYHUMPS_CONSTS[word]
    if word in PYHUMPS_FUNCS:
        return PYHUMPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYHUMPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYHUMPS_TOKEN.sub(_pyhumps_replace, text)
