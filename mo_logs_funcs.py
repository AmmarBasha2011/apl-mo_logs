"""مولّد تلقائياً — مكتبة mo_logs لـ APL.

مكتبة mo_logs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mo_logs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MO_LOGS_FUNCS = {
    "مو_لوجس_ستارتوب_ارجبارس": "mo_logs.startup.argparse",
    "مو_لوجس_ستارتوب_اقرأ_سيتينجس": "mo_logs.startup.read_settings",
    "مو_لوجس_ستارتوب_سينجل_ينستانك": "mo_logs.startup.SingleInstance",
    "مو_لوجس_سترينجس_إلى_نص": "mo_logs.strings.to_string",
    "مو_لوجس_سترينجس_اوتدينت": "mo_logs.strings.outdent",
    "مو_لوجس_سترينجس_بارس_تيمبلات": "mo_logs.strings.parse_template",
    "مو_لوجس_سترينجس_بارس_كود": "mo_logs.strings.parse_code",
    "مو_لوجس_سترينجس_بيتوين": "mo_logs.strings.between",
    "مو_لوجس_سترينجس_بيرسينت": "mo_logs.strings.percent",
    "مو_لوجس_سترينجس_بيرويس": "mo_logs.strings.pairwise",
    "مو_لوجس_سترينجس_تاب": "mo_logs.strings.tab",
    "مو_لوجس_سترينجس_تاريخ_ووقت": "mo_logs.strings.datetime",
    "مو_لوجس_سترينجس_تريم": "mo_logs.strings.trim",
    "مو_لوجس_سترينجس_جد": "mo_logs.strings.find",
    "مو_لوجس_سترينجس_جد_أول": "mo_logs.strings.find_first",
    "مو_لوجس_سترينجس_جسون": "mo_logs.strings.json",
    "مو_لوجس_سترينجس_حد": "mo_logs.strings.limit",
    "مو_لوجس_سترينجس_ديفورمات": "mo_logs.strings.deformat",
    "مو_لوجس_سترينجس_راوند": "mo_logs.strings.round",
    "مو_لوجس_سترينجس_ريبلاك": "mo_logs.strings.replace",
    "مو_لوجس_سترينجس_ستريب": "mo_logs.strings.strip",
    "مو_لوجس_سترينجس_فاصلة": "mo_logs.strings.comma",
    "مو_لوجس_سترينجس_فورماتير": "mo_logs.strings.formatter",
    "مو_لوجس_سترينجس_قسّم": "mo_logs.strings.split",
    "مو_لوجس_سترينجس_كابيتاليز": "mo_logs.strings.capitalize",
    "مو_لوجس_سترينجس_كوت": "mo_logs.strings.quote",
    "مو_لوجس_سترينجس_كومون_بريفيكس": "mo_logs.strings.common_prefix",
    "مو_لوجس_سترينجس_لوير": "mo_logs.strings.lower",
    "مو_لوجس_سترينجس_مقطع": "mo_logs.strings.chunk",
    "مو_لوجس_سترينجس_نص": "mo_logs.strings.str",
    "مو_لوجس_سترينجس_نيولين": "mo_logs.strings.newline",
    "مو_لوجس_سترينجس_هتمل": "mo_logs.strings.html",
    "مو_لوجس_سترينجس_هل_هيكس": "mo_logs.strings.is_hex",
    "مو_لوجس_سترينجس_هيكس": "mo_logs.strings.hex",
    "مو_لوجس_سترينجس_وبير": "mo_logs.strings.upper",
    "مو_لوجس_سترينجس_ورديفي": "mo_logs.strings.wordify",
    "مو_لوجس_سترينجس_ورل": "mo_logs.strings.url",
    "مو_لوجس_سترينجس_ونيكس": "mo_logs.strings.unix",
    "مو_لوجس_سترينجس_ونيكود": "mo_logs.strings.unicode",
    "مو_لوجس_سترينجس_يديت_ديستانك": "mo_logs.strings.edit_distance",
    "مو_لوجس_سترينجس_يسار": "mo_logs.strings.left",
    "مو_لوجس_سترينجس_يسار_اليجن": "mo_logs.strings.left_align",
    "مو_لوجس_سترينجس_يكسباند_تيمبلات": "mo_logs.strings.expand_template",
    "مو_لوجس_سترينجس_يمين": "mo_logs.strings.right",
    "مو_لوجس_سترينجس_يمين_اليجن": "mo_logs.strings.right_align",
    "مو_لوجس_سترينجس_يندينت": "mo_logs.strings.indent",
    "مو_لوجس_سجل_وسينج_برينت_ستروكتوريد_لوجير_وسينج_برينت": "mo_logs.log_usingPrint.StructuredLogger_usingPrint",
    "مو_لوجس_سجل_وسينج_برينت_ستروكتوريد_لوجير_وسينج_برينت_اكتب": "mo_logs.log_usingPrint.StructuredLogger_usingPrint.write",
    "مو_لوجس_سجل_وسينج_تدفق_ستروكتوريد_لوجير_وسينج_تدفق": "mo_logs.log_usingStream.StructuredLogger_usingStream",
    "مو_لوجس_سجل_وسينج_تدفق_ستروكتوريد_لوجير_وسينج_تدفق_إيقاف": "mo_logs.log_usingStream.StructuredLogger_usingStream.stop",
    "مو_لوجس_سجل_وسينج_تدفق_ستروكتوريد_لوجير_وسينج_تدفق_اكتب": "mo_logs.log_usingStream.StructuredLogger_usingStream.write",
    "مو_لوجس_سجل_وسينج_لوجير_ستروكتوريد_لوجير_وسينج_لوجير": "mo_logs.log_usingLogger.StructuredLogger_usingLogger",
    "مو_لوجس_سجل_وسينج_لوجير_ستروكتوريد_لوجير_وسينج_لوجير_إيقاف": "mo_logs.log_usingLogger.StructuredLogger_usingLogger.stop",
    "مو_لوجس_سجل_وسينج_لوجير_ستروكتوريد_لوجير_وسينج_لوجير_اكتب": "mo_logs.log_usingLogger.StructuredLogger_usingLogger.write",
    "مو_لوجس_سجل_وسينج_ملف_ستروكتوريد_لوجير_وسينج_ملف": "mo_logs.log_usingFile.StructuredLogger_usingFile",
    "مو_لوجس_سجل_وسينج_ملف_ستروكتوريد_لوجير_وسينج_ملف_اكتب": "mo_logs.log_usingFile.StructuredLogger_usingFile.write",
    "مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي": "mo_logs.log_usingMulti.StructuredLogger_usingMulti",
    "مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي_أضف_سجل": "mo_logs.log_usingMulti.StructuredLogger_usingMulti.add_log",
    "مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي_إيقاف": "mo_logs.log_usingMulti.StructuredLogger_usingMulti.stop",
    "مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي_احذف_سجل": "mo_logs.log_usingMulti.StructuredLogger_usingMulti.remove_log",
    "مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي_اكتب": "mo_logs.log_usingMulti.StructuredLogger_usingMulti.write",
    "مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي_امسح_سجل": "mo_logs.log_usingMulti.StructuredLogger_usingMulti.clear_log",
    "مو_لوجس_سجل_وسينج_نوثينج_ستروكتوريد_لوجير": "mo_logs.log_usingNothing.StructuredLogger",
    "مو_لوجس_سجل_وسينج_نوثينج_ستروكتوريد_لوجير_إيقاف": "mo_logs.log_usingNothing.StructuredLogger.stop",
    "مو_لوجس_سجل_وسينج_نوثينج_ستروكتوريد_لوجير_اكتب": "mo_logs.log_usingNothing.StructuredLogger.write",
    "مو_لوجس_كونستانتس_ابس_مسار": "mo_logs.constants.abs_path",
    "مو_لوجس_كونستانتس_جلب_مين_مودول": "mo_logs.constants.get_main_module",
    "مو_لوجس_كونستانتس_ضبط": "mo_logs.constants.set",
    "مو_لوجس_كونستانتس_ملف_مسار_اس_فيلد": "mo_logs.constants.file_path_as_field",
    "مو_لوجس_كونفيرت_تاريخ_ووقت_2_نص": "mo_logs.convert.datetime2string",
    "مو_لوجس_كونفيرت_تاريخ_ووقت_2_ونيكس": "mo_logs.convert.datetime2unix",
    "مو_لوجس_كونفيرت_صحيح_2_هيكس": "mo_logs.convert.int2hex",
    "مو_لوجس_كونفيرت_قيمة_2_جسون": "mo_logs.convert.value2json",
    "مو_لوجس_كونفيرت_ميلي_2_تاريخ_ووقت": "mo_logs.convert.milli2datetime",
    "مو_لوجس_كونفيرت_ونيكس_2_تاريخ_ووقت": "mo_logs.convert.unix2datetime",
    "مو_لوجس_كونفيرت_ونيكود_2_لاتين_1": "mo_logs.convert.unicode2latin1",
    "مو_لوجس_لوجير_إيقاف": "mo_logs.logger.stop",
    "مو_لوجس_لوجير_الارم": "mo_logs.logger.alarm",
    "مو_لوجس_لوجير_بدء": "mo_logs.logger.start",
    "مو_لوجس_لوجير_جديد_ينستانك": "mo_logs.logger.new_instance",
    "مو_لوجس_لوجير_خطأ": "mo_logs.logger.error",
    "مو_لوجس_لوجير_ضبط_لوجير": "mo_logs.logger.set_logger",
    "مو_لوجس_لوجير_نوت": "mo_logs.logger.note",
    "مو_لوجس_لوجير_وارنينج": "mo_logs.logger.warning",
    "مو_لوجس_لوجير_يكستراس": "mo_logs.logger.extras",
    "مو_لوجس_وتيلس_أضف_بارام": "mo_logs.utils.add_param",
    "مو_لوجس_وتيلس_باكوب_سجل_كونتيكست": "mo_logs.utils.BackupLogContext",
    "مو_لوجس_وتيلس_جلب_لوجير": "mo_logs.utils.getLogger",
    "مو_لوجس_وتيلس_ريجيستير_لوجير": "mo_logs.utils.register_logger",
    "مو_لوجس_وتيلس_ريس_فروم_لاشيء": "mo_logs.utils.raise_from_none",
    "مو_لوجس_وتيلس_ماتشين_ميتاداتا": "mo_logs.utils.machine_metadata",
    "مو_لوجس_وتيلس_يكستراس_كونتيكست": "mo_logs.utils.ExtrasContext",
    "مو_لوجس_يكسيبتيونس_اسيرت_نو_استثناء": "mo_logs.exceptions.AssertNoException",
    "مو_لوجس_يكسيبتيونس_جلب_ستاكتراك": "mo_logs.exceptions.get_stacktrace",
    "مو_لوجس_يكسيبتيونس_سجل_عنصر": "mo_logs.exceptions.LogItem",
    "مو_لوجس_يكسيبتيونس_سوبريس": "mo_logs.exceptions.Suppress",
    "مو_لوجس_يكسيبتيونس_فورمات_تراك": "mo_logs.exceptions.format_trace",
    "مو_لوجس_يكسيبتيونس_وارن_عند_استثناء": "mo_logs.exceptions.WarnOnException",
    "مو_لوجس_يكسيبتيونس_يكسبلاناتيون": "mo_logs.exceptions.Explanation",
    "مو_لوجس_يكسيبتيونس_يكسيبت": "mo_logs.exceptions.Except",
    "مو_لوجس_يكسيبتيونس_يكسيبت_وراب": "mo_logs.exceptions.Except.wrap",
}

MO_LOGS_CONSTS = {
    "مو_لوجس_ALARM": "mo_logs.ALARM",
    "مو_لوجس_CR": "mo_logs.CR",
    "مو_لوجس_ERROR": "mo_logs.ERROR",
    "مو_لوجس_FATAL": "mo_logs.FATAL",
    "مو_لوجس_INFO": "mo_logs.INFO",
    "مو_لوجس_MO_LOGS_يكستراس": "mo_logs.MO_LOGS_EXTRAS",
    "مو_لوجس_NOTE": "mo_logs.NOTE",
    "مو_لوجس_SHORT_ستاكس": "mo_logs.SHORT_STACKS",
    "مو_لوجس_TOO_DEEP": "mo_logs.TOO_DEEP",
    "مو_لوجس_ستاكتراك": "mo_logs.STACKTRACE",
    "مو_لوجس_سترينجس_CAN_NOT_FIND_فورماتير": "mo_logs.strings.CAN_NOT_FIND_FORMATTER",
    "مو_لوجس_سترينجس_CR": "mo_logs.strings.CR",
    "مو_لوجس_سجل_وسينج_تدفق_CR": "mo_logs.log_usingStream.CR",
    "مو_لوجس_كونستانتس_DEBUG": "mo_logs.constants.DEBUG",
    "مو_لوجس_كونستانتس_KEY": "mo_logs.constants.KEY",
    "مو_لوجس_كونستانتس_SLOT": "mo_logs.constants.SLOT",
    "مو_لوجس_لوجير_CR": "mo_logs.logger.CR",
    "مو_لوجس_لوجير_MO_LOGS_يكستراس": "mo_logs.logger.MO_LOGS_EXTRAS",
    "مو_لوجس_لوجير_ستاكتراك": "mo_logs.logger.STACKTRACE",
    "مو_لوجس_لوجير_وارنينج_2": "mo_logs.logger.WARNING",
    "مو_لوجس_وارنينج": "mo_logs.WARNING",
    "مو_لوجس_وتيلس_MO_LOGS_يكستراس": "mo_logs.utils.MO_LOGS_EXTRAS",
    "مو_لوجس_وتيلس_ستاكتراك": "mo_logs.utils.STACKTRACE",
    "مو_لوجس_ونيكسبيكتيد": "mo_logs.UNEXPECTED",
    "مو_لوجس_يكسيبتيونس_ALARM": "mo_logs.exceptions.ALARM",
    "مو_لوجس_يكسيبتيونس_CR": "mo_logs.exceptions.CR",
    "مو_لوجس_يكسيبتيونس_ERROR": "mo_logs.exceptions.ERROR",
    "مو_لوجس_يكسيبتيونس_FATAL": "mo_logs.exceptions.FATAL",
    "مو_لوجس_يكسيبتيونس_INFO": "mo_logs.exceptions.INFO",
    "مو_لوجس_يكسيبتيونس_NOTE": "mo_logs.exceptions.NOTE",
    "مو_لوجس_يكسيبتيونس_SHORT_ستاكس": "mo_logs.exceptions.SHORT_STACKS",
    "مو_لوجس_يكسيبتيونس_TOO_DEEP": "mo_logs.exceptions.TOO_DEEP",
    "مو_لوجس_يكسيبتيونس_وارنينج": "mo_logs.exceptions.WARNING",
    "مو_لوجس_يكسيبتيونس_ونيكسبيكتيد": "mo_logs.exceptions.UNEXPECTED",
}

IMPORT_MODULES = ['mo_logs', 'mo_logs.constants', 'mo_logs.convert', 'mo_logs.exceptions', 'mo_logs.log_usingFile', 'mo_logs.log_usingLogger', 'mo_logs.log_usingMulti', 'mo_logs.log_usingNothing', 'mo_logs.log_usingPrint', 'mo_logs.log_usingStream', 'mo_logs.logger', 'mo_logs.startup', 'mo_logs.strings', 'mo_logs.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mo_logs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MO_LOGS_HELP = [
    "# mo_logs - مكتبة mo_logs للغة APL",
]

_MO_LOGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mo_logs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MO_LOGS_CONSTS:
        return MO_LOGS_CONSTS[word]
    if word in MO_LOGS_FUNCS:
        return MO_LOGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MO_LOGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MO_LOGS_TOKEN.sub(_mo_logs_replace, text)
