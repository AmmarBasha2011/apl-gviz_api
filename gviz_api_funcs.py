"""مولّد تلقائياً — مكتبة gviz_api لـ APL.

مكتبة gviz_api للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gviz_api، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GVIZ_API_FUNCS = {
    "جفيز_ابي_بيانات_تابل": "gviz_api.DataTable",
    "جفيز_ابي_بيانات_تابل_JSON_ينكودير": "gviz_api.DataTableJSONEncoder",
    "جفيز_ابي_بيانات_تابل_JSON_ينكودير_افتراضي": "gviz_api.DataTableJSONEncoder.default",
    "جفيز_ابي_بيانات_تابل_ألحق_بيانات": "gviz_api.DataTable.AppendData",
    "جفيز_ابي_بيانات_تابل_إلى_JS_كود": "gviz_api.DataTable.ToJSCode",
    "جفيز_ابي_بيانات_تابل_إلى_J_سون": "gviz_api.DataTable.ToJSon",
    "جفيز_ابي_بيانات_تابل_إلى_J_سون_ريسبونس": "gviz_api.DataTable.ToJSonResponse",
    "جفيز_ابي_بيانات_تابل_إلى_تسف_يكسيل": "gviz_api.DataTable.ToTsvExcel",
    "جفيز_ابي_بيانات_تابل_إلى_ريسبونس": "gviz_api.DataTable.ToResponse",
    "جفيز_ابي_بيانات_تابل_إلى_كسف": "gviz_api.DataTable.ToCsv",
    "جفيز_ابي_بيانات_تابل_إلى_نص": "gviz_api.DataTable.ToString",
    "جفيز_ابي_بيانات_تابل_إلى_هتمل": "gviz_api.DataTable.ToHtml",
    "جفيز_ابي_بيانات_تابل_استثناء": "gviz_api.DataTableException",
    "جفيز_ابي_بيانات_تابل_تابل_ديسكريبتيون_بارسير": "gviz_api.DataTable.TableDescriptionParser",
    "جفيز_ابي_بيانات_تابل_حمّل_بيانات": "gviz_api.DataTable.LoadData",
    "جفيز_ابي_بيانات_تابل_رقم_من_روس": "gviz_api.DataTable.NumberOfRows",
    "جفيز_ابي_بيانات_تابل_ضبط_روس_كوستوم_بروبيرتيس": "gviz_api.DataTable.SetRowsCustomProperties",
    "جفيز_ابي_بيانات_تابل_كولومن_نوع_بارسير": "gviz_api.DataTable.ColumnTypeParser",
    "جفيز_ابي_بيانات_تابل_كويرك_قيمة": "gviz_api.DataTable.CoerceValue",
    "جفيز_ابي_بيانات_تابل_يسكاب_فور_JS_كود": "gviz_api.DataTable.EscapeForJSCode",
}

GVIZ_API_CONSTS = {
}

IMPORT_MODULES = ['gviz_api']
IMPORT_CHECK = r"(?<![\w.])(?:gviz_api)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GVIZ_API_HELP = [
    "# gviz_api - مكتبة gviz_api للغة APL",
]

_GVIZ_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gviz_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GVIZ_API_CONSTS:
        return GVIZ_API_CONSTS[word]
    if word in GVIZ_API_FUNCS:
        return GVIZ_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GVIZ_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GVIZ_API_TOKEN.sub(_gviz_api_replace, text)
