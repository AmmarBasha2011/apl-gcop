"""مولّد تلقائياً — مكتبة gcop لـ APL.

مكتبة gcop للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gcop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GCOP_FUNCS = {
    "مكتبة_إعداد_جكوب_إعداد": "gcop.config.GcopConfig",
    "مكتبة_إعداد_جكوب_إعداد_فروم_يامل": "gcop.config.GcopConfig.from_yaml",
    "مكتبة_إعداد_جلب_إعداد": "gcop.config.get_config",
    "مكتبة_إعداد_موديل_إعداد": "gcop.config.ModelConfig",
    "مكتبة_برومبت_جلب_كوميت_ينستركوتيون": "gcop.prompt.get_commit_instrcution",
    "مكتبة_جلب_فيرسيون": "gcop.get_version",
    "مكتبة_وتيلس_اقرأ_يامل": "gcop.utils.read_yaml",
    "مكتبة_وتيلس_تشيك_فيرسيون_حدّث": "gcop.utils.check_version_update",
    "مكتبة_وتيلس_جلب_افتراضي_ستوراج_مسار": "gcop.utils.get_default_storage_path",
    "مكتبة_وتيلس_جلب_ولد_افتراضي_ستوراج_مسار": "gcop.utils.get_old_default_storage_path",
    "مكتبة_وتيلس_فيرسيون_ميتاداتا": "gcop.utils.VersionMetadata",
    "مكتبة_وتيلس_فيرسيون_ميتاداتا_إلى_قاموس": "gcop.utils.VersionMetadata.to_dict",
    "مكتبة_وتيلس_فيرسيون_ميتاداتا_فروم_قاموس": "gcop.utils.VersionMetadata.from_dict",
    "مكتبة_وتيلس_كونفيرت_باكسلاشيس": "gcop.utils.convert_backslashes",
    "مكتبة_وتيلس_ميجرات_إعداد_يف_نيديد": "gcop.utils.migrate_config_if_needed",
}

GCOP_CONSTS = {
}

IMPORT_MODULES = ['gcop', 'gcop.config', 'gcop.prompt', 'gcop.utils', 'gcop.utils.logger']
IMPORT_CHECK = r"(?<![\w.])(?:gcop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GCOP_HELP = [
    "# gcop - مكتبة gcop للغة APL",
]

_GCOP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gcop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GCOP_CONSTS:
        return GCOP_CONSTS[word]
    if word in GCOP_FUNCS:
        return GCOP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GCOP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GCOP_TOKEN.sub(_gcop_replace, text)
