"""مولّد تلقائياً — مكتبة dataset لـ APL.

قاعدة بيانات بسيطة فوق SQL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dataset، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATASET_FUNCS = {
    "داتاسيت_أنواع_أنواع": "dataset.types.Types",
    "داتاسيت_أنواع_أنواع_جويس": "dataset.types.Types.guess",
    "داتاسيت_تابل_تابل": "dataset.table.Table",
    "داتاسيت_تابل_تابل_أدرج": "dataset.table.Table.insert",
    "داتاسيت_تابل_تابل_أدرج_كثير": "dataset.table.Table.insert_many",
    "داتاسيت_تابل_تابل_أدرج_يجنور": "dataset.table.Table.insert_ignore",
    "داتاسيت_تابل_تابل_أسقط": "dataset.table.Table.drop",
    "داتاسيت_تابل_تابل_أسقط_كولومن": "dataset.table.Table.drop_column",
    "داتاسيت_تابل_تابل_إنشاء_فهرس": "dataset.table.Table.create_index",
    "داتاسيت_تابل_تابل_إنشاء_كولومن": "dataset.table.Table.create_column",
    "داتاسيت_تابل_تابل_إنشاء_كولومن_حسب_يكسامبل": "dataset.table.Table.create_column_by_example",
    "داتاسيت_تابل_تابل_احذف": "dataset.table.Table.delete",
    "داتاسيت_تابل_تابل_جد": "dataset.table.Table.find",
    "داتاسيت_تابل_تابل_جد_واحد": "dataset.table.Table.find_one",
    "داتاسيت_تابل_تابل_حدّث": "dataset.table.Table.update",
    "داتاسيت_تابل_تابل_حدّث_كثير": "dataset.table.Table.update_many",
    "داتاسيت_تابل_تابل_عدد": "dataset.table.Table.count",
    "داتاسيت_تابل_تابل_كل": "dataset.table.Table.all",
    "داتاسيت_تابل_تابل_مميز": "dataset.table.Table.distinct",
    "داتاسيت_تابل_تابل_وبسيرت": "dataset.table.Table.upsert",
    "داتاسيت_تابل_تابل_وبسيرت_كثير": "dataset.table.Table.upsert_many",
    "داتاسيت_تابل_تابل_يملك_فهرس": "dataset.table.Table.has_index",
    "داتاسيت_تابل_تابل_يملك_كولومن": "dataset.table.Table.has_column",
    "داتاسيت_داتاباس_داتاباس": "dataset.database.Database",
    "داتاسيت_داتاباس_داتاباس_أغلق": "dataset.database.Database.close",
    "داتاسيت_داتاباس_داتاباس_إنشاء_تابل": "dataset.database.Database.create_table",
    "داتاسيت_داتاباس_داتاباس_بداية": "dataset.database.Database.begin",
    "داتاسيت_داتاباس_داتاباس_جلب_تابل": "dataset.database.Database.get_table",
    "داتاسيت_داتاباس_داتاباس_حمّل_تابل": "dataset.database.Database.load_table",
    "داتاسيت_داتاباس_داتاباس_رولباك": "dataset.database.Database.rollback",
    "داتاسيت_داتاباس_داتاباس_كوميت": "dataset.database.Database.commit",
    "داتاسيت_داتاباس_داتاباس_كويري": "dataset.database.Database.query",
    "داتاسيت_داتاباس_داتاباس_يملك_تابل": "dataset.database.Database.has_table",
    "داتاسيت_كونيكت": "dataset.connect",
    "داتاسيت_مقطّع_مقطّع_أدرج": "dataset.chunked.ChunkedInsert",
    "داتاسيت_مقطّع_مقطّع_أدرج_أدرج": "dataset.chunked.ChunkedInsert.insert",
    "داتاسيت_مقطّع_مقطّع_أدرج_فلوش": "dataset.chunked.ChunkedInsert.flush",
    "داتاسيت_مقطّع_مقطّع_حدّث": "dataset.chunked.ChunkedUpdate",
    "داتاسيت_مقطّع_مقطّع_حدّث_حدّث": "dataset.chunked.ChunkedUpdate.update",
    "داتاسيت_مقطّع_مقطّع_حدّث_فلوش": "dataset.chunked.ChunkedUpdate.flush",
    "داتاسيت_مقطّع_ينفاليد_رد_نداء_خطأ": "dataset.chunked.InvalidCallbackError",
    "داتاسيت_وتيل_تكرار_نتيجة_بروكسي": "dataset.util.iter_result_proxy",
    "داتاسيت_وتيل_حشو_مقطع_كولومنس": "dataset.util.pad_chunk_columns",
    "داتاسيت_وتيل_داتاسيت_خطأ": "dataset.util.DatasetError",
    "داتاسيت_وتيل_ساف_ورل": "dataset.util.safe_url",
    "داتاسيت_وتيل_فهرس_اسم": "dataset.util.index_name",
    "داتاسيت_وتيل_كونفيرت_رو": "dataset.util.convert_row",
    "داتاسيت_وتيل_كويري_خطأ": "dataset.util.QueryError",
    "داتاسيت_وتيل_ماك_سقليت_ورل": "dataset.util.make_sqlite_url",
    "داتاسيت_وتيل_نتيجة_تكرار": "dataset.util.ResultIter",
    "داتاسيت_وتيل_نتيجة_تكرار_أغلق": "dataset.util.ResultIter.close",
    "داتاسيت_وتيل_نتيجة_تكرار_التالي": "dataset.util.ResultIter.next",
    "داتاسيت_وتيل_نورماليز_تابل_اسم": "dataset.util.normalize_table_name",
    "داتاسيت_وتيل_نورماليز_كولومن_اسم": "dataset.util.normalize_column_name",
    "داتاسيت_وتيل_نورماليز_كولومن_مفتاح": "dataset.util.normalize_column_key",
    "داتاسيت_وتيل_ينسور_سترينجس": "dataset.util.ensure_strings",
}

DATASET_CONSTS = {
    "داتاسيت_تابل_QUERY_STEP": "dataset.table.QUERY_STEP",
    "داتاسيت_تابل_TYPE_تشيكينج": "dataset.table.TYPE_CHECKING",
    "داتاسيت_تابل_تابل_بريماري_افتراضي": "dataset.table.Table.PRIMARY_DEFAULT",
    "داتاسيت_داتاباس_QUERY_STEP": "dataset.database.QUERY_STEP",
    "داتاسيت_مقطّع_TYPE_تشيكينج": "dataset.chunked.TYPE_CHECKING",
    "داتاسيت_وتيل_QUERY_STEP": "dataset.util.QUERY_STEP",
}

IMPORT_MODULES = ['dataset', 'dataset.chunked', 'dataset.database', 'dataset.table', 'dataset.types', 'dataset.util']
IMPORT_CHECK = r"(?<![\w.])(?:dataset)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATASET_HELP = [
    "# dataset - قاعدة بيانات بسيطة فوق SQL",
]

_DATASET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dataset_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATASET_CONSTS:
        return DATASET_CONSTS[word]
    if word in DATASET_FUNCS:
        return DATASET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATASET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATASET_TOKEN.sub(_dataset_replace, text)
