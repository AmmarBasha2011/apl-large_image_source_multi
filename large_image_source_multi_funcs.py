"""مولّد تلقائياً — مكتبة large_image_source_multi لـ APL.

مكتبة large_image_source_multi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية large_image_source_multi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LARGE_IMAGE_SOURCE_MULTI_FUNCS = {
    "لارج_يماج_ساورك_مولتي_افتح": "large_image_source_multi.open",
    "لارج_يماج_ساورك_مولتي_كان_اقرأ": "large_image_source_multi.canRead",
    "لارج_يماج_ساورك_مولتي_مولتي_ملف_تيل_ساورك": "large_image_source_multi.MultiFileTileSource",
    "لارج_يماج_ساورك_مولتي_مولتي_ملف_تيل_ساورك_جلب_اسوسياتيد_يماج": "large_image_source_multi.MultiFileTileSource.getAssociatedImage",
    "لارج_يماج_ساورك_مولتي_مولتي_ملف_تيل_ساورك_جلب_اسوسياتيد_يماجيس_قائمة": "large_image_source_multi.MultiFileTileSource.getAssociatedImagesList",
    "لارج_يماج_ساورك_مولتي_مولتي_ملف_تيل_ساورك_جلب_تيل": "large_image_source_multi.MultiFileTileSource.getTile",
    "لارج_يماج_ساورك_مولتي_مولتي_ملف_تيل_ساورك_جلب_ميتاداتا": "large_image_source_multi.MultiFileTileSource.getMetadata",
    "لارج_يماج_ساورك_مولتي_مولتي_ملف_تيل_ساورك_جلب_ناتيف_ماجنيفيكاتيون": "large_image_source_multi.MultiFileTileSource.getNativeMagnification",
    "لارج_يماج_ساورك_مولتي_مولتي_ملف_تيل_ساورك_جلب_ينتيرنال_ميتاداتا": "large_image_source_multi.MultiFileTileSource.getInternalMetadata",
}

LARGE_IMAGE_SOURCE_MULTI_CONSTS = {
    "لارج_يماج_ساورك_مولتي_TILE_فورمات_NUMPY": "large_image_source_multi.TILE_FORMAT_NUMPY",
}

IMPORT_MODULES = ['large_image_source_multi']
IMPORT_CHECK = r"(?<![\w.])(?:large_image_source_multi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LARGE_IMAGE_SOURCE_MULTI_HELP = [
    "# large_image_source_multi - مكتبة large_image_source_multi للغة APL",
]

_LARGE_IMAGE_SOURCE_MULTI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _large_image_source_multi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LARGE_IMAGE_SOURCE_MULTI_CONSTS:
        return LARGE_IMAGE_SOURCE_MULTI_CONSTS[word]
    if word in LARGE_IMAGE_SOURCE_MULTI_FUNCS:
        return LARGE_IMAGE_SOURCE_MULTI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LARGE_IMAGE_SOURCE_MULTI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LARGE_IMAGE_SOURCE_MULTI_TOKEN.sub(_large_image_source_multi_replace, text)
