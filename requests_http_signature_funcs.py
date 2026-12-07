"""مولّد تلقائياً — مكتبة requests_http_signature لـ APL.

مكتبة requests_http_signature للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية requests_http_signature، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REQUESTS_HTTP_SIGNATURE_FUNCS = {
    "ريكويستس_هتب_سيجناتور_HTTP_سيجناتور_اوث": "requests_http_signature.HTTPSignatureAuth",
    "ريكويستس_هتب_سيجناتور_HTTP_سيجناتور_اوث_أضف_تاريخ": "requests_http_signature.HTTPSignatureAuth.add_date",
    "ريكويستس_هتب_سيجناتور_HTTP_سيجناتور_اوث_ابلي": "requests_http_signature.HTTPSignatureAuth.apply",
    "ريكويستس_هتب_سيجناتور_HTTP_سيجناتور_اوث_بريبار": "requests_http_signature.HTTPSignatureAuth.prepare",
    "ريكويستس_هتب_سيجناتور_HTTP_سيجناتور_اوث_جلب_بودي": "requests_http_signature.HTTPSignatureAuth.get_body",
    "ريكويستس_هتب_سيجناتور_HTTP_سيجناتور_اوث_جلب_كريتيد": "requests_http_signature.HTTPSignatureAuth.get_created",
    "ريكويستس_هتب_سيجناتور_HTTP_سيجناتور_اوث_جلب_كوفيريد_كومبونينت_يدس": "requests_http_signature.HTTPSignatureAuth.get_covered_component_ids",
    "ريكويستس_هتب_سيجناتور_HTTP_سيجناتور_اوث_جلب_نونك": "requests_http_signature.HTTPSignatureAuth.get_nonce",
    "ريكويستس_هتب_سيجناتور_HTTP_سيجناتور_اوث_جلب_ينتهي": "requests_http_signature.HTTPSignatureAuth.get_expires",
    "ريكويستس_هتب_سيجناتور_HTTP_سيجناتور_اوث_فيريفي": "requests_http_signature.HTTPSignatureAuth.verify",
    "ريكويستس_هتب_سيجناتور_ريكويستس_هتب_سيجناتور_استثناء": "requests_http_signature.RequestsHttpSignatureException",
}

REQUESTS_HTTP_SIGNATURE_CONSTS = {
}

IMPORT_MODULES = ['requests_http_signature']
IMPORT_CHECK = r"(?<![\w.])(?:requests_http_signature)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REQUESTS_HTTP_SIGNATURE_HELP = [
    "# requests_http_signature - مكتبة requests_http_signature للغة APL",
]

_REQUESTS_HTTP_SIGNATURE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _requests_http_signature_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REQUESTS_HTTP_SIGNATURE_CONSTS:
        return REQUESTS_HTTP_SIGNATURE_CONSTS[word]
    if word in REQUESTS_HTTP_SIGNATURE_FUNCS:
        return REQUESTS_HTTP_SIGNATURE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REQUESTS_HTTP_SIGNATURE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REQUESTS_HTTP_SIGNATURE_TOKEN.sub(_requests_http_signature_replace, text)
