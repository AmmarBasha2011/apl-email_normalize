"""مولّد تلقائياً — مكتبة email_normalize لـ APL.

مكتبة email_normalize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية email_normalize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EMAIL_NORMALIZE_FUNCS = {
    "يميل_نورماليز_بروفيديرس_ابل": "email_normalize.providers.Apple",
    "يميل_نورماليز_بروفيديرس_بروتون_ميل": "email_normalize.providers.ProtonMail",
    "يميل_نورماليز_بروفيديرس_جوجل": "email_normalize.providers.Google",
    "يميل_نورماليز_بروفيديرس_راكسباك": "email_normalize.providers.Rackspace",
    "يميل_نورماليز_بروفيديرس_روليس": "email_normalize.providers.Rules",
    "يميل_نورماليز_بروفيديرس_زوهو": "email_normalize.providers.Zoho",
    "يميل_نورماليز_بروفيديرس_فاستميل": "email_normalize.providers.Fastmail",
    "يميل_نورماليز_بروفيديرس_ميكروسوفت": "email_normalize.providers.Microsoft",
    "يميل_نورماليز_بروفيديرس_ميلبوكس_بروفيدير": "email_normalize.providers.MailboxProvider",
    "يميل_نورماليز_بروفيديرس_يانديكس": "email_normalize.providers.Yandex",
    "يميل_نورماليز_بروفيديرس_ياهو": "email_normalize.providers.Yahoo",
    "يميل_نورماليز_مخزّن_عنصر": "email_normalize.CachedItem",
    "يميل_نورماليز_نتيجة": "email_normalize.Result",
    "يميل_نورماليز_نورماليز": "email_normalize.normalize",
    "يميل_نورماليز_نورماليزير": "email_normalize.Normalizer",
    "يميل_نورماليز_نورماليزير_مكس_ريكوردس": "email_normalize.Normalizer.mx_records",
    "يميل_نورماليز_نورماليزير_نورماليز": "email_normalize.Normalizer.normalize",
}

EMAIL_NORMALIZE_CONSTS = {
}

IMPORT_MODULES = ['email_normalize', 'email_normalize.providers']
IMPORT_CHECK = r"(?<![\w.])(?:email_normalize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EMAIL_NORMALIZE_HELP = [
    "# email_normalize - مكتبة email_normalize للغة APL",
]

_EMAIL_NORMALIZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _email_normalize_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EMAIL_NORMALIZE_CONSTS:
        return EMAIL_NORMALIZE_CONSTS[word]
    if word in EMAIL_NORMALIZE_FUNCS:
        return EMAIL_NORMALIZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EMAIL_NORMALIZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EMAIL_NORMALIZE_TOKEN.sub(_email_normalize_replace, text)
