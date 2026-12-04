"""مولّد تلقائياً — مكتبة javaproperties لـ APL.

مكتبة javaproperties للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية javaproperties، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JAVAPROPERTIES_FUNCS = {
    "جافابروبيرتيس_بروبفيل_بروبيرتيس_ملف": "javaproperties.propfile.PropertiesFile",
    "جافابروبيرتيس_بروبفيل_بروبيرتيس_ملف_انسخ": "javaproperties.propfile.PropertiesFile.copy",
    "جافابروبيرتيس_بروبفيل_بروبيرتيس_ملف_حمّل": "javaproperties.propfile.PropertiesFile.load",
    "جافابروبيرتيس_بروبفيل_بروبيرتيس_ملف_دومبس": "javaproperties.propfile.PropertiesFile.dumps",
    "جافابروبيرتيس_بروبفيل_بروبيرتيس_ملف_فرّغ": "javaproperties.propfile.PropertiesFile.dump",
    "جافابروبيرتيس_بروبفيل_بروبيرتيس_ملف_لودس": "javaproperties.propfile.PropertiesFile.loads",
    "جافابروبيرتيس_بروبكلاس_بروبيرتيس": "javaproperties.propclass.Properties",
    "جافابروبيرتيس_بروبكلاس_بروبيرتيس_انسخ": "javaproperties.propclass.Properties.copy",
    "جافابروبيرتيس_بروبكلاس_بروبيرتيس_بروبيرتي_ناميس": "javaproperties.propclass.Properties.propertyNames",
    "جافابروبيرتيس_بروبكلاس_بروبيرتيس_جلب_بروبيرتي": "javaproperties.propclass.Properties.getProperty",
    "جافابروبيرتيس_بروبكلاس_بروبيرتيس_حمّل": "javaproperties.propclass.Properties.load",
    "جافابروبيرتيس_بروبكلاس_بروبيرتيس_حمّل_فروم_XML": "javaproperties.propclass.Properties.loadFromXML",
    "جافابروبيرتيس_بروبكلاس_بروبيرتيس_ستور": "javaproperties.propclass.Properties.store",
    "جافابروبيرتيس_بروبكلاس_بروبيرتيس_ستور_إلى_XML": "javaproperties.propclass.Properties.storeToXML",
    "جافابروبيرتيس_بروبكلاس_بروبيرتيس_ضبط_بروبيرتي": "javaproperties.propclass.Properties.setProperty",
    "جافابروبيرتيس_بروبكلاس_بروبيرتيس_نص_بروبيرتي_ناميس": "javaproperties.propclass.Properties.stringPropertyNames",
    "جافابروبيرتيس_ريدينج_بارس": "javaproperties.reading.parse",
    "جافابروبيرتيس_ريدينج_بروبيرتيس_يليمينت": "javaproperties.reading.PropertiesElement",
    "جافابروبيرتيس_ريدينج_حمّل": "javaproperties.reading.load",
    "جافابروبيرتيس_ريدينج_كومينت": "javaproperties.reading.Comment",
    "جافابروبيرتيس_ريدينج_كومينت_هل_تيميستامب": "javaproperties.reading.Comment.is_timestamp",
    "جافابروبيرتيس_ريدينج_لودس": "javaproperties.reading.loads",
    "جافابروبيرتيس_ريدينج_مفتاح_قيمة": "javaproperties.reading.KeyValue",
    "جافابروبيرتيس_ريدينج_ونيسكاب": "javaproperties.reading.unescape",
    "جافابروبيرتيس_ريدينج_وهيتيسباك": "javaproperties.reading.Whitespace",
    "جافابروبيرتيس_ريدينج_ينفاليد_U_يسكاب_خطأ": "javaproperties.reading.InvalidUEscapeError",
    "جافابروبيرتيس_كسملبروبس_حمّل_كسمل": "javaproperties.xmlprops.load_xml",
    "جافابروبيرتيس_كسملبروبس_دومبس_كسمل": "javaproperties.xmlprops.dumps_xml",
    "جافابروبيرتيس_كسملبروبس_فرّغ_كسمل": "javaproperties.xmlprops.dump_xml",
    "جافابروبيرتيس_كسملبروبس_لودس_كسمل": "javaproperties.xmlprops.loads_xml",
    "جافابروبيرتيس_وتيل_اسي_سبليتلينيس": "javaproperties.util.ascii_splitlines",
    "جافابروبيرتيس_وتيل_لينكيد_قائمة": "javaproperties.util.LinkedList",
    "جافابروبيرتيس_وتيل_لينكيد_قائمة_ألحق": "javaproperties.util.LinkedList.append",
    "جافابروبيرتيس_وتيل_لينكيد_قائمة_جد_نود": "javaproperties.util.LinkedList.find_node",
    "جافابروبيرتيس_وتيل_لينكيد_قائمة_نود": "javaproperties.util.LinkedListNode",
    "جافابروبيرتيس_وتيل_لينكيد_قائمة_نود_أدرج_بعد": "javaproperties.util.LinkedListNode.insert_after",
    "جافابروبيرتيس_وتيل_لينكيد_قائمة_نود_أدرج_قبل": "javaproperties.util.LinkedListNode.insert_before",
    "جافابروبيرتيس_وتيل_لينكيد_قائمة_نود_ونلينك": "javaproperties.util.LinkedListNode.unlink",
    "جافابروبيرتيس_وتيل_لينكيد_قائمة_يتيرنوديس": "javaproperties.util.LinkedList.iternodes",
    "جافابروبيرتيس_وتيل_يتيميز": "javaproperties.util.itemize",
    "جافابروبيرتيس_وريتينج_إلى_كومينت": "javaproperties.writing.to_comment",
    "جافابروبيرتيس_وريتينج_اربط_مفتاح_قيمة": "javaproperties.writing.join_key_value",
    "جافابروبيرتيس_وريتينج_جافا_تيميستامب": "javaproperties.writing.java_timestamp",
    "جافابروبيرتيس_وريتينج_جافابروبيرتيسريبلاك_يرورس": "javaproperties.writing.javapropertiesreplace_errors",
    "جافابروبيرتيس_وريتينج_دومبس": "javaproperties.writing.dumps",
    "جافابروبيرتيس_وريتينج_فرّغ": "javaproperties.writing.dump",
    "جافابروبيرتيس_وريتينج_يسكاب": "javaproperties.writing.escape",
}

JAVAPROPERTIES_CONSTS = {
}

IMPORT_MODULES = ['javaproperties', 'javaproperties.propclass', 'javaproperties.propfile', 'javaproperties.reading', 'javaproperties.util', 'javaproperties.writing', 'javaproperties.xmlprops']
IMPORT_CHECK = r"(?<![\w.])(?:javaproperties)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JAVAPROPERTIES_HELP = [
    "# javaproperties - مكتبة javaproperties للغة APL",
]

_JAVAPROPERTIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _javaproperties_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JAVAPROPERTIES_CONSTS:
        return JAVAPROPERTIES_CONSTS[word]
    if word in JAVAPROPERTIES_FUNCS:
        return JAVAPROPERTIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JAVAPROPERTIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JAVAPROPERTIES_TOKEN.sub(_javaproperties_replace, text)
