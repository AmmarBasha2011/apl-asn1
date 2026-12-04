"""مولّد تلقائياً — مكتبة asn1 لـ APL.

مكتبة asn1 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asn1، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASN1_FUNCS = {
    "اسن_1_كور_أرقام": "asn1.core.Numbers",
    "اسن_1_كور_أنواع": "asn1.core.Types",
    "اسن_1_كور_إلى_بايتات_2_ك": "asn1.core.to_bytes_2c",
    "اسن_1_كور_إلى_صحيح_2_ك": "asn1.core.to_int_2c",
    "اسن_1_كور_اسن_1_ينوم": "asn1.core.Asn1Enum",
    "اسن_1_كور_اقرأ_أعلام": "asn1.core.ReadFlags",
    "اسن_1_كور_تاج": "asn1.core.Tag",
    "اسن_1_كور_خطأ": "asn1.core.Error",
    "اسن_1_كور_ديكودير": "asn1.core.Decoder",
    "اسن_1_كور_ديكودير_اطّلع": "asn1.core.Decoder.peek",
    "اسن_1_كور_ديكودير_اقرأ": "asn1.core.Decoder.read",
    "اسن_1_كور_ديكودير_بدء": "asn1.core.Decoder.start",
    "اسن_1_كور_ديكودير_ليف": "asn1.core.Decoder.leave",
    "اسن_1_كور_ديكودير_ينتير": "asn1.core.Decoder.enter",
    "اسن_1_كور_ديكودير_يوف": "asn1.core.Decoder.eof",
    "اسن_1_كور_شيفت_بيتس_يمين": "asn1.core.shift_bits_right",
    "اسن_1_كور_كلاسيس": "asn1.core.Classes",
    "اسن_1_كور_هل_بوسيتيف_ينفينيتي": "asn1.core.is_positive_infinity",
    "اسن_1_كور_هل_نان": "asn1.core.is_nan",
    "اسن_1_كور_هل_نيجاتيف_زيرو": "asn1.core.is_negative_zero",
    "اسن_1_كور_هل_نيجاتيف_ينفينيتي": "asn1.core.is_negative_infinity",
    "اسن_1_كور_هل_يتيرابل": "asn1.core.is_iterable",
    "اسن_1_كور_ينكودير": "asn1.core.Encoder",
    "اسن_1_كور_ينكودير_اكتب": "asn1.core.Encoder.write",
    "اسن_1_كور_ينكودير_اوتبوت": "asn1.core.Encoder.output",
    "اسن_1_كور_ينكودير_بدء": "asn1.core.Encoder.start",
    "اسن_1_كور_ينكودير_تسلسل": "asn1.core.Encoder.sequence",
    "اسن_1_كور_ينكودير_ضبط": "asn1.core.Encoder.set",
    "اسن_1_كور_ينكودير_كونستروكت": "asn1.core.Encoder.construct",
    "اسن_1_كور_ينكودير_ليف": "asn1.core.Encoder.leave",
    "اسن_1_كور_ينكودير_ينتير": "asn1.core.Encoder.enter",
    "اسن_1_كور_ينكودينج": "asn1.core.Encoding",
}

ASN1_CONSTS = {
    "اسن_1_كور_ينديفينيت_FORM": "asn1.core.INDEFINITE_FORM",
    "اسن_1_كور_ينكودينج_CER": "asn1.core.Encoding.CER",
    "اسن_1_كور_ينكودينج_DER": "asn1.core.Encoding.DER",
}

IMPORT_MODULES = ['asn1', 'asn1.core']
IMPORT_CHECK = r"(?<![\w.])(?:asn1)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASN1_HELP = [
    "# asn1 - مكتبة asn1 للغة APL",
]

_ASN1_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asn1_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASN1_CONSTS:
        return ASN1_CONSTS[word]
    if word in ASN1_FUNCS:
        return ASN1_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASN1_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASN1_TOKEN.sub(_asn1_replace, text)
