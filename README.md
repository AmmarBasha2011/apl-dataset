Last updated: 2026-12-02

# مكتبة dataset للغة APL

قاعدة بيانات بسيطة فوق SQL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dataset`.

## التثبيت

```
عمار مكتبة تحميل dataset
```

أو من داخل مشروعك:

```apl
استورد dataset
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dataset`، فلازم تكون متسطبة:

```
pip install dataset
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 56، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتاسيت_أنواع_أنواع` | `dataset.types.Types` | دالة |
| `داتاسيت_أنواع_أنواع_جويس` | `dataset.types.Types.guess` | دالة |
| `داتاسيت_تابل_تابل` | `dataset.table.Table` | دالة |
| `داتاسيت_تابل_تابل_أدرج` | `dataset.table.Table.insert` | دالة |
| `داتاسيت_تابل_تابل_أدرج_كثير` | `dataset.table.Table.insert_many` | دالة |
| `داتاسيت_تابل_تابل_أدرج_يجنور` | `dataset.table.Table.insert_ignore` | دالة |
| `داتاسيت_تابل_تابل_أسقط` | `dataset.table.Table.drop` | دالة |
| `داتاسيت_تابل_تابل_أسقط_كولومن` | `dataset.table.Table.drop_column` | دالة |
| `داتاسيت_تابل_تابل_إنشاء_فهرس` | `dataset.table.Table.create_index` | دالة |
| `داتاسيت_تابل_تابل_إنشاء_كولومن` | `dataset.table.Table.create_column` | دالة |
| `داتاسيت_تابل_تابل_إنشاء_كولومن_حسب_يكسامبل` | `dataset.table.Table.create_column_by_example` | دالة |
| `داتاسيت_تابل_تابل_احذف` | `dataset.table.Table.delete` | دالة |
| `داتاسيت_تابل_تابل_جد` | `dataset.table.Table.find` | دالة |
| `داتاسيت_تابل_تابل_جد_واحد` | `dataset.table.Table.find_one` | دالة |
| `داتاسيت_تابل_تابل_حدّث` | `dataset.table.Table.update` | دالة |
| `داتاسيت_تابل_تابل_حدّث_كثير` | `dataset.table.Table.update_many` | دالة |
| `داتاسيت_تابل_تابل_عدد` | `dataset.table.Table.count` | دالة |
| `داتاسيت_تابل_تابل_كل` | `dataset.table.Table.all` | دالة |
| `داتاسيت_تابل_تابل_مميز` | `dataset.table.Table.distinct` | دالة |
| `داتاسيت_تابل_تابل_وبسيرت` | `dataset.table.Table.upsert` | دالة |
| `داتاسيت_تابل_تابل_وبسيرت_كثير` | `dataset.table.Table.upsert_many` | دالة |
| `داتاسيت_تابل_تابل_يملك_فهرس` | `dataset.table.Table.has_index` | دالة |
| `داتاسيت_تابل_تابل_يملك_كولومن` | `dataset.table.Table.has_column` | دالة |
| `داتاسيت_داتاباس_داتاباس` | `dataset.database.Database` | دالة |
| `داتاسيت_داتاباس_داتاباس_أغلق` | `dataset.database.Database.close` | دالة |
| `داتاسيت_داتاباس_داتاباس_إنشاء_تابل` | `dataset.database.Database.create_table` | دالة |
| `داتاسيت_داتاباس_داتاباس_بداية` | `dataset.database.Database.begin` | دالة |
| `داتاسيت_داتاباس_داتاباس_جلب_تابل` | `dataset.database.Database.get_table` | دالة |
| `داتاسيت_داتاباس_داتاباس_حمّل_تابل` | `dataset.database.Database.load_table` | دالة |
| `داتاسيت_داتاباس_داتاباس_رولباك` | `dataset.database.Database.rollback` | دالة |
| `داتاسيت_داتاباس_داتاباس_كوميت` | `dataset.database.Database.commit` | دالة |
| `داتاسيت_داتاباس_داتاباس_كويري` | `dataset.database.Database.query` | دالة |
| `داتاسيت_داتاباس_داتاباس_يملك_تابل` | `dataset.database.Database.has_table` | دالة |
| `داتاسيت_كونيكت` | `dataset.connect` | دالة |
| `داتاسيت_مقطّع_مقطّع_أدرج` | `dataset.chunked.ChunkedInsert` | دالة |
| `داتاسيت_مقطّع_مقطّع_أدرج_أدرج` | `dataset.chunked.ChunkedInsert.insert` | دالة |
| `داتاسيت_مقطّع_مقطّع_أدرج_فلوش` | `dataset.chunked.ChunkedInsert.flush` | دالة |
| `داتاسيت_مقطّع_مقطّع_حدّث` | `dataset.chunked.ChunkedUpdate` | دالة |
| `داتاسيت_مقطّع_مقطّع_حدّث_حدّث` | `dataset.chunked.ChunkedUpdate.update` | دالة |
| `داتاسيت_مقطّع_مقطّع_حدّث_فلوش` | `dataset.chunked.ChunkedUpdate.flush` | دالة |
| `داتاسيت_مقطّع_ينفاليد_رد_نداء_خطأ` | `dataset.chunked.InvalidCallbackError` | دالة |
| `داتاسيت_وتيل_تكرار_نتيجة_بروكسي` | `dataset.util.iter_result_proxy` | دالة |
| `داتاسيت_وتيل_حشو_مقطع_كولومنس` | `dataset.util.pad_chunk_columns` | دالة |
| `داتاسيت_وتيل_داتاسيت_خطأ` | `dataset.util.DatasetError` | دالة |
| `داتاسيت_وتيل_ساف_ورل` | `dataset.util.safe_url` | دالة |
| `داتاسيت_وتيل_فهرس_اسم` | `dataset.util.index_name` | دالة |
| `داتاسيت_وتيل_كونفيرت_رو` | `dataset.util.convert_row` | دالة |
| `داتاسيت_وتيل_كويري_خطأ` | `dataset.util.QueryError` | دالة |
| `داتاسيت_وتيل_ماك_سقليت_ورل` | `dataset.util.make_sqlite_url` | دالة |
| `داتاسيت_وتيل_نتيجة_تكرار` | `dataset.util.ResultIter` | دالة |
| `داتاسيت_وتيل_نتيجة_تكرار_أغلق` | `dataset.util.ResultIter.close` | دالة |
| `داتاسيت_وتيل_نتيجة_تكرار_التالي` | `dataset.util.ResultIter.next` | دالة |
| `داتاسيت_وتيل_نورماليز_تابل_اسم` | `dataset.util.normalize_table_name` | دالة |
| `داتاسيت_وتيل_نورماليز_كولومن_اسم` | `dataset.util.normalize_column_name` | دالة |
| `داتاسيت_وتيل_نورماليز_كولومن_مفتاح` | `dataset.util.normalize_column_key` | دالة |
| `داتاسيت_وتيل_ينسور_سترينجس` | `dataset.util.ensure_strings` | دالة |
| `داتاسيت_تابل_QUERY_STEP` | `dataset.table.QUERY_STEP` | ثابت |
| `داتاسيت_تابل_TYPE_تشيكينج` | `dataset.table.TYPE_CHECKING` | ثابت |
| `داتاسيت_تابل_تابل_بريماري_افتراضي` | `dataset.table.Table.PRIMARY_DEFAULT` | ثابت |
| `داتاسيت_داتاباس_QUERY_STEP` | `dataset.database.QUERY_STEP` | ثابت |
| `داتاسيت_مقطّع_TYPE_تشيكينج` | `dataset.chunked.TYPE_CHECKING` | ثابت |
| `داتاسيت_وتيل_QUERY_STEP` | `dataset.util.QUERY_STEP` | ثابت |
