"""مولّد تلقائياً — مكتبة skhep_testdata لـ APL.

مكتبة skhep_testdata للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية skhep_testdata، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SKHEP_TESTDATA_FUNCS = {
    "إس_كيه_إتش_إي_بي_تيست_داتا_بيانات_اتوميك_اكتب": "skhep_testdata.data.atomic_write",
    "إس_كيه_إتش_إي_بي_تيست_داتا_بيانات_ذاكرة_مؤقتة_مسار": "skhep_testdata.data.cache_path",
    "إس_كيه_إتش_إي_بي_تيست_داتا_ريموت_فيليس_ريموت_داتاسيت_قائمة": "skhep_testdata.remote_files.RemoteDatasetList",
    "إس_كيه_إتش_إي_بي_تيست_داتا_ريموت_فيليس_ريموت_داتاسيت_قائمة_جلب_إعداد_فور_ملف": "skhep_testdata.remote_files.RemoteDatasetList.get_config_for_file",
    "إس_كيه_إتش_إي_بي_تيست_داتا_ريموت_فيليس_ريموت_داتاسيت_قائمة_حمّل_ريموت_كونفيجس": "skhep_testdata.remote_files.RemoteDatasetList.load_remote_configs",
    "إس_كيه_إتش_إي_بي_تيست_داتا_ريموت_فيليس_ريموت_داتاسيت_قائمة_هل_كنون": "skhep_testdata.remote_files.RemoteDatasetList.is_known",
    "إس_كيه_إتش_إي_بي_تيست_داتا_ريموت_فيليس_ريموت_ملف": "skhep_testdata.remote_files.remote_file",
    "إس_كيه_إتش_إي_بي_تيست_داتا_ريموت_فيليس_فيتش_ريموت_داتاسيت": "skhep_testdata.remote_files.fetch_remote_dataset",
    "إس_كيه_إتش_إي_بي_تيست_داتا_ريموت_فيليس_ماك_كل_ديرس": "skhep_testdata.remote_files.make_all_dirs",
    "إس_كيه_إتش_إي_بي_تيست_داتا_ريموت_فيليس_هل_كنون_ريموت": "skhep_testdata.remote_files.is_known_remote",
    "إس_كيه_إتش_إي_بي_تيست_داتا_لوكال_فيليس_بيانات_مسار": "skhep_testdata.local_files.data_path",
    "إس_كيه_إتش_إي_بي_تيست_داتا_لوكال_فيليس_دونلود_كل": "skhep_testdata.local_files.download_all",
}

SKHEP_TESTDATA_CONSTS = {
}

IMPORT_MODULES = ['skhep_testdata', 'skhep_testdata.data', 'skhep_testdata.local_files', 'skhep_testdata.remote_files']
IMPORT_CHECK = r"(?<![\w.])(?:skhep_testdata)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SKHEP_TESTDATA_HELP = [
    "# skhep_testdata - مكتبة skhep_testdata للغة APL",
]

_SKHEP_TESTDATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _skhep_testdata_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SKHEP_TESTDATA_CONSTS:
        return SKHEP_TESTDATA_CONSTS[word]
    if word in SKHEP_TESTDATA_FUNCS:
        return SKHEP_TESTDATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SKHEP_TESTDATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SKHEP_TESTDATA_TOKEN.sub(_skhep_testdata_replace, text)
