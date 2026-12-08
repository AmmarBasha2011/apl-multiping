"""مولّد تلقائياً — مكتبة multiping لـ APL.

مكتبة multiping للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multiping، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MULTIPING_FUNCS = {
    "مولتيبينج_مولتي_بينج": "multiping.MultiPing",
    "مولتيبينج_مولتي_بينج_2": "multiping.multi_ping",
    "مولتيبينج_مولتي_بينج_خطأ": "multiping.MultiPingError",
    "مولتيبينج_مولتي_بينج_ريسيف": "multiping.MultiPing.receive",
    "مولتيبينج_مولتي_بينج_سوكيت_خطأ": "multiping.MultiPingSocketError",
    "مولتيبينج_مولتي_بينج_سيند": "multiping.MultiPing.send",
}

MULTIPING_CONSTS = {
}

IMPORT_MODULES = ['multiping']
IMPORT_CHECK = r"(?<![\w.])(?:multiping)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MULTIPING_HELP = [
    "# multiping - مكتبة multiping للغة APL",
]

_MULTIPING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _multiping_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MULTIPING_CONSTS:
        return MULTIPING_CONSTS[word]
    if word in MULTIPING_FUNCS:
        return MULTIPING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MULTIPING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MULTIPING_TOKEN.sub(_multiping_replace, text)
