"""مولّد تلقائياً — مكتبة zapros لـ APL.

مكتبة zapros للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zapros، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZAPROS_FUNCS = {
    "زابروس_ماتشيرس_اند": "zapros.matchers.and_",
    "زابروس_ماتشيرس_اند_ماتشير": "zapros.matchers.AndMatcher",
    "زابروس_ماتشيرس_اند_ماتشير_طابق": "zapros.matchers.AndMatcher.match",
    "زابروس_ماتشيرس_جسون": "zapros.matchers.json",
    "زابروس_ماتشيرس_جسون_ماتشير": "zapros.matchers.JsonMatcher",
    "زابروس_ماتشيرس_جسون_ماتشير_طابق": "zapros.matchers.JsonMatcher.match",
    "زابروس_ماتشيرس_كويري": "zapros.matchers.query",
    "زابروس_ماتشيرس_كويري_ماتشير": "zapros.matchers.QueryMatcher",
    "زابروس_ماتشيرس_كويري_ماتشير_طابق": "zapros.matchers.QueryMatcher.match",
    "زابروس_ماتشيرس_ماتشير": "zapros.matchers.Matcher",
    "زابروس_ماتشيرس_ماتشير_اند": "zapros.matchers.Matcher.and_",
    "زابروس_ماتشيرس_ماتشير_جسون": "zapros.matchers.Matcher.json",
    "زابروس_ماتشيرس_ماتشير_طابق": "zapros.matchers.Matcher.match",
    "زابروس_ماتشيرس_ماتشير_كويري": "zapros.matchers.Matcher.query",
    "زابروس_ماتشيرس_ماتشير_مسار": "zapros.matchers.Matcher.path",
    "زابروس_ماتشيرس_ماتشير_ميثود": "zapros.matchers.Matcher.method",
    "زابروس_ماتشيرس_ماتشير_هوست": "zapros.matchers.Matcher.host",
    "زابروس_ماتشيرس_ماتشير_هيدير": "zapros.matchers.Matcher.header",
    "زابروس_ماتشيرس_ماتشير_ور": "zapros.matchers.Matcher.or_",
    "زابروس_ماتشيرس_مسار": "zapros.matchers.path",
    "زابروس_ماتشيرس_مسار_ماتشير": "zapros.matchers.PathMatcher",
    "زابروس_ماتشيرس_مسار_ماتشير_طابق": "zapros.matchers.PathMatcher.match",
    "زابروس_ماتشيرس_ميثود": "zapros.matchers.method",
    "زابروس_ماتشيرس_ميثود_ماتشير": "zapros.matchers.MethodMatcher",
    "زابروس_ماتشيرس_ميثود_ماتشير_طابق": "zapros.matchers.MethodMatcher.match",
    "زابروس_ماتشيرس_نوت": "zapros.matchers.not_",
    "زابروس_ماتشيرس_نوت_ماتشير": "zapros.matchers.NotMatcher",
    "زابروس_ماتشيرس_نوت_ماتشير_طابق": "zapros.matchers.NotMatcher.match",
    "زابروس_ماتشيرس_هوست": "zapros.matchers.host",
    "زابروس_ماتشيرس_هوست_ماتشير": "zapros.matchers.HostMatcher",
    "زابروس_ماتشيرس_هوست_ماتشير_طابق": "zapros.matchers.HostMatcher.match",
    "زابروس_ماتشيرس_هيدير": "zapros.matchers.header",
    "زابروس_ماتشيرس_هيدير_ماتشير": "zapros.matchers.HeaderMatcher",
    "زابروس_ماتشيرس_هيدير_ماتشير_طابق": "zapros.matchers.HeaderMatcher.match",
    "زابروس_ماتشيرس_ور": "zapros.matchers.or_",
    "زابروس_ماتشيرس_ور_ماتشير": "zapros.matchers.OrMatcher",
    "زابروس_ماتشيرس_ور_ماتشير_طابق": "zapros.matchers.OrMatcher.match",
    "زابروس_موك_موك_هتب": "zapros.mock.mock_http",
}

ZAPROS_CONSTS = {
}

IMPORT_MODULES = ['zapros', 'zapros.matchers', 'zapros.mock']
IMPORT_CHECK = r"(?<![\w.])(?:zapros)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZAPROS_HELP = [
    "# zapros - مكتبة zapros للغة APL",
]

_ZAPROS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zapros_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZAPROS_CONSTS:
        return ZAPROS_CONSTS[word]
    if word in ZAPROS_FUNCS:
        return ZAPROS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZAPROS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZAPROS_TOKEN.sub(_zapros_replace, text)
