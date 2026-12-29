Last updated: 2026-12-08

# مكتبة mo_logs للغة APL

مكتبة mo_logs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mo_logs`.

## التثبيت

```
عمار مكتبة تحميل mo_logs
```

أو من داخل مشروعك:

```apl
استورد mo_logs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mo_logs`، فلازم تكون متسطبة:

```
pip install mo-logs
```

## الكلمات اللي بتضيفها

**135 عنصراً عربياً** (الدوال: 101، الثوابت: 34).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مو_لوجس_ستارتوب_ارجبارس` | `mo_logs.startup.argparse` | دالة |
| `مو_لوجس_ستارتوب_اقرأ_سيتينجس` | `mo_logs.startup.read_settings` | دالة |
| `مو_لوجس_ستارتوب_سينجل_ينستانك` | `mo_logs.startup.SingleInstance` | دالة |
| `مو_لوجس_سترينجس_إلى_نص` | `mo_logs.strings.to_string` | دالة |
| `مو_لوجس_سترينجس_اوتدينت` | `mo_logs.strings.outdent` | دالة |
| `مو_لوجس_سترينجس_بارس_تيمبلات` | `mo_logs.strings.parse_template` | دالة |
| `مو_لوجس_سترينجس_بارس_كود` | `mo_logs.strings.parse_code` | دالة |
| `مو_لوجس_سترينجس_بيتوين` | `mo_logs.strings.between` | دالة |
| `مو_لوجس_سترينجس_بيرسينت` | `mo_logs.strings.percent` | دالة |
| `مو_لوجس_سترينجس_بيرويس` | `mo_logs.strings.pairwise` | دالة |
| `مو_لوجس_سترينجس_تاب` | `mo_logs.strings.tab` | دالة |
| `مو_لوجس_سترينجس_تاريخ_ووقت` | `mo_logs.strings.datetime` | دالة |
| `مو_لوجس_سترينجس_تريم` | `mo_logs.strings.trim` | دالة |
| `مو_لوجس_سترينجس_جد` | `mo_logs.strings.find` | دالة |
| `مو_لوجس_سترينجس_جد_أول` | `mo_logs.strings.find_first` | دالة |
| `مو_لوجس_سترينجس_جسون` | `mo_logs.strings.json` | دالة |
| `مو_لوجس_سترينجس_حد` | `mo_logs.strings.limit` | دالة |
| `مو_لوجس_سترينجس_ديفورمات` | `mo_logs.strings.deformat` | دالة |
| `مو_لوجس_سترينجس_راوند` | `mo_logs.strings.round` | دالة |
| `مو_لوجس_سترينجس_ريبلاك` | `mo_logs.strings.replace` | دالة |
| `مو_لوجس_سترينجس_ستريب` | `mo_logs.strings.strip` | دالة |
| `مو_لوجس_سترينجس_فاصلة` | `mo_logs.strings.comma` | دالة |
| `مو_لوجس_سترينجس_فورماتير` | `mo_logs.strings.formatter` | دالة |
| `مو_لوجس_سترينجس_قسّم` | `mo_logs.strings.split` | دالة |
| `مو_لوجس_سترينجس_كابيتاليز` | `mo_logs.strings.capitalize` | دالة |
| `مو_لوجس_سترينجس_كوت` | `mo_logs.strings.quote` | دالة |
| `مو_لوجس_سترينجس_كومون_بريفيكس` | `mo_logs.strings.common_prefix` | دالة |
| `مو_لوجس_سترينجس_لوير` | `mo_logs.strings.lower` | دالة |
| `مو_لوجس_سترينجس_مقطع` | `mo_logs.strings.chunk` | دالة |
| `مو_لوجس_سترينجس_نص` | `mo_logs.strings.str` | دالة |
| `مو_لوجس_سترينجس_نيولين` | `mo_logs.strings.newline` | دالة |
| `مو_لوجس_سترينجس_هتمل` | `mo_logs.strings.html` | دالة |
| `مو_لوجس_سترينجس_هل_هيكس` | `mo_logs.strings.is_hex` | دالة |
| `مو_لوجس_سترينجس_هيكس` | `mo_logs.strings.hex` | دالة |
| `مو_لوجس_سترينجس_وبير` | `mo_logs.strings.upper` | دالة |
| `مو_لوجس_سترينجس_ورديفي` | `mo_logs.strings.wordify` | دالة |
| `مو_لوجس_سترينجس_ورل` | `mo_logs.strings.url` | دالة |
| `مو_لوجس_سترينجس_ونيكس` | `mo_logs.strings.unix` | دالة |
| `مو_لوجس_سترينجس_ونيكود` | `mo_logs.strings.unicode` | دالة |
| `مو_لوجس_سترينجس_يديت_ديستانك` | `mo_logs.strings.edit_distance` | دالة |
| `مو_لوجس_سترينجس_يسار` | `mo_logs.strings.left` | دالة |
| `مو_لوجس_سترينجس_يسار_اليجن` | `mo_logs.strings.left_align` | دالة |
| `مو_لوجس_سترينجس_يكسباند_تيمبلات` | `mo_logs.strings.expand_template` | دالة |
| `مو_لوجس_سترينجس_يمين` | `mo_logs.strings.right` | دالة |
| `مو_لوجس_سترينجس_يمين_اليجن` | `mo_logs.strings.right_align` | دالة |
| `مو_لوجس_سترينجس_يندينت` | `mo_logs.strings.indent` | دالة |
| `مو_لوجس_سجل_وسينج_برينت_ستروكتوريد_لوجير_وسينج_برينت` | `mo_logs.log_usingPrint.StructuredLogger_usingPrint` | دالة |
| `مو_لوجس_سجل_وسينج_برينت_ستروكتوريد_لوجير_وسينج_برينت_اكتب` | `mo_logs.log_usingPrint.StructuredLogger_usingPrint.write` | دالة |
| `مو_لوجس_سجل_وسينج_تدفق_ستروكتوريد_لوجير_وسينج_تدفق` | `mo_logs.log_usingStream.StructuredLogger_usingStream` | دالة |
| `مو_لوجس_سجل_وسينج_تدفق_ستروكتوريد_لوجير_وسينج_تدفق_إيقاف` | `mo_logs.log_usingStream.StructuredLogger_usingStream.stop` | دالة |
| `مو_لوجس_سجل_وسينج_تدفق_ستروكتوريد_لوجير_وسينج_تدفق_اكتب` | `mo_logs.log_usingStream.StructuredLogger_usingStream.write` | دالة |
| `مو_لوجس_سجل_وسينج_لوجير_ستروكتوريد_لوجير_وسينج_لوجير` | `mo_logs.log_usingLogger.StructuredLogger_usingLogger` | دالة |
| `مو_لوجس_سجل_وسينج_لوجير_ستروكتوريد_لوجير_وسينج_لوجير_إيقاف` | `mo_logs.log_usingLogger.StructuredLogger_usingLogger.stop` | دالة |
| `مو_لوجس_سجل_وسينج_لوجير_ستروكتوريد_لوجير_وسينج_لوجير_اكتب` | `mo_logs.log_usingLogger.StructuredLogger_usingLogger.write` | دالة |
| `مو_لوجس_سجل_وسينج_ملف_ستروكتوريد_لوجير_وسينج_ملف` | `mo_logs.log_usingFile.StructuredLogger_usingFile` | دالة |
| `مو_لوجس_سجل_وسينج_ملف_ستروكتوريد_لوجير_وسينج_ملف_اكتب` | `mo_logs.log_usingFile.StructuredLogger_usingFile.write` | دالة |
| `مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي` | `mo_logs.log_usingMulti.StructuredLogger_usingMulti` | دالة |
| `مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي_أضف_سجل` | `mo_logs.log_usingMulti.StructuredLogger_usingMulti.add_log` | دالة |
| `مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي_إيقاف` | `mo_logs.log_usingMulti.StructuredLogger_usingMulti.stop` | دالة |
| `مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي_احذف_سجل` | `mo_logs.log_usingMulti.StructuredLogger_usingMulti.remove_log` | دالة |
| `مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي_اكتب` | `mo_logs.log_usingMulti.StructuredLogger_usingMulti.write` | دالة |
| `مو_لوجس_سجل_وسينج_مولتي_ستروكتوريد_لوجير_وسينج_مولتي_امسح_سجل` | `mo_logs.log_usingMulti.StructuredLogger_usingMulti.clear_log` | دالة |
| `مو_لوجس_سجل_وسينج_نوثينج_ستروكتوريد_لوجير` | `mo_logs.log_usingNothing.StructuredLogger` | دالة |
| `مو_لوجس_سجل_وسينج_نوثينج_ستروكتوريد_لوجير_إيقاف` | `mo_logs.log_usingNothing.StructuredLogger.stop` | دالة |
| `مو_لوجس_سجل_وسينج_نوثينج_ستروكتوريد_لوجير_اكتب` | `mo_logs.log_usingNothing.StructuredLogger.write` | دالة |
| `مو_لوجس_كونستانتس_ابس_مسار` | `mo_logs.constants.abs_path` | دالة |
| `مو_لوجس_كونستانتس_جلب_مين_مودول` | `mo_logs.constants.get_main_module` | دالة |
| `مو_لوجس_كونستانتس_ضبط` | `mo_logs.constants.set` | دالة |
| `مو_لوجس_كونستانتس_ملف_مسار_اس_فيلد` | `mo_logs.constants.file_path_as_field` | دالة |
| `مو_لوجس_كونفيرت_تاريخ_ووقت_2_نص` | `mo_logs.convert.datetime2string` | دالة |
| `مو_لوجس_كونفيرت_تاريخ_ووقت_2_ونيكس` | `mo_logs.convert.datetime2unix` | دالة |
| `مو_لوجس_كونفيرت_صحيح_2_هيكس` | `mo_logs.convert.int2hex` | دالة |
| `مو_لوجس_كونفيرت_قيمة_2_جسون` | `mo_logs.convert.value2json` | دالة |
| `مو_لوجس_كونفيرت_ميلي_2_تاريخ_ووقت` | `mo_logs.convert.milli2datetime` | دالة |
| `مو_لوجس_كونفيرت_ونيكس_2_تاريخ_ووقت` | `mo_logs.convert.unix2datetime` | دالة |
| `مو_لوجس_كونفيرت_ونيكود_2_لاتين_1` | `mo_logs.convert.unicode2latin1` | دالة |
| `مو_لوجس_لوجير_إيقاف` | `mo_logs.logger.stop` | دالة |
| `مو_لوجس_لوجير_الارم` | `mo_logs.logger.alarm` | دالة |
| `مو_لوجس_لوجير_بدء` | `mo_logs.logger.start` | دالة |
| `مو_لوجس_لوجير_جديد_ينستانك` | `mo_logs.logger.new_instance` | دالة |
| `مو_لوجس_لوجير_خطأ` | `mo_logs.logger.error` | دالة |
| `مو_لوجس_لوجير_ضبط_لوجير` | `mo_logs.logger.set_logger` | دالة |
| `مو_لوجس_لوجير_نوت` | `mo_logs.logger.note` | دالة |
| `مو_لوجس_لوجير_وارنينج` | `mo_logs.logger.warning` | دالة |
| `مو_لوجس_لوجير_يكستراس` | `mo_logs.logger.extras` | دالة |
| `مو_لوجس_وتيلس_أضف_بارام` | `mo_logs.utils.add_param` | دالة |
| `مو_لوجس_وتيلس_باكوب_سجل_كونتيكست` | `mo_logs.utils.BackupLogContext` | دالة |
| `مو_لوجس_وتيلس_جلب_لوجير` | `mo_logs.utils.getLogger` | دالة |
| `مو_لوجس_وتيلس_ريجيستير_لوجير` | `mo_logs.utils.register_logger` | دالة |
| `مو_لوجس_وتيلس_ريس_فروم_لاشيء` | `mo_logs.utils.raise_from_none` | دالة |
| `مو_لوجس_وتيلس_ماتشين_ميتاداتا` | `mo_logs.utils.machine_metadata` | دالة |
| `مو_لوجس_وتيلس_يكستراس_كونتيكست` | `mo_logs.utils.ExtrasContext` | دالة |
| `مو_لوجس_يكسيبتيونس_اسيرت_نو_استثناء` | `mo_logs.exceptions.AssertNoException` | دالة |
| `مو_لوجس_يكسيبتيونس_جلب_ستاكتراك` | `mo_logs.exceptions.get_stacktrace` | دالة |
| `مو_لوجس_يكسيبتيونس_سجل_عنصر` | `mo_logs.exceptions.LogItem` | دالة |
| `مو_لوجس_يكسيبتيونس_سوبريس` | `mo_logs.exceptions.Suppress` | دالة |
| `مو_لوجس_يكسيبتيونس_فورمات_تراك` | `mo_logs.exceptions.format_trace` | دالة |
| `مو_لوجس_يكسيبتيونس_وارن_عند_استثناء` | `mo_logs.exceptions.WarnOnException` | دالة |
| `مو_لوجس_يكسيبتيونس_يكسبلاناتيون` | `mo_logs.exceptions.Explanation` | دالة |
| `مو_لوجس_يكسيبتيونس_يكسيبت` | `mo_logs.exceptions.Except` | دالة |
| `مو_لوجس_يكسيبتيونس_يكسيبت_وراب` | `mo_logs.exceptions.Except.wrap` | دالة |
| `مو_لوجس_ALARM` | `mo_logs.ALARM` | ثابت |
| `مو_لوجس_CR` | `mo_logs.CR` | ثابت |
| `مو_لوجس_ERROR` | `mo_logs.ERROR` | ثابت |
| `مو_لوجس_FATAL` | `mo_logs.FATAL` | ثابت |
| `مو_لوجس_INFO` | `mo_logs.INFO` | ثابت |
| `مو_لوجس_MO_LOGS_يكستراس` | `mo_logs.MO_LOGS_EXTRAS` | ثابت |
| `مو_لوجس_NOTE` | `mo_logs.NOTE` | ثابت |
| `مو_لوجس_SHORT_ستاكس` | `mo_logs.SHORT_STACKS` | ثابت |
| `مو_لوجس_TOO_DEEP` | `mo_logs.TOO_DEEP` | ثابت |
| `مو_لوجس_ستاكتراك` | `mo_logs.STACKTRACE` | ثابت |
| `مو_لوجس_سترينجس_CAN_NOT_FIND_فورماتير` | `mo_logs.strings.CAN_NOT_FIND_FORMATTER` | ثابت |
| `مو_لوجس_سترينجس_CR` | `mo_logs.strings.CR` | ثابت |
| `مو_لوجس_سجل_وسينج_تدفق_CR` | `mo_logs.log_usingStream.CR` | ثابت |
| `مو_لوجس_كونستانتس_DEBUG` | `mo_logs.constants.DEBUG` | ثابت |
| `مو_لوجس_كونستانتس_KEY` | `mo_logs.constants.KEY` | ثابت |
| `مو_لوجس_كونستانتس_SLOT` | `mo_logs.constants.SLOT` | ثابت |
| `مو_لوجس_لوجير_CR` | `mo_logs.logger.CR` | ثابت |
| `مو_لوجس_لوجير_MO_LOGS_يكستراس` | `mo_logs.logger.MO_LOGS_EXTRAS` | ثابت |
| `مو_لوجس_لوجير_ستاكتراك` | `mo_logs.logger.STACKTRACE` | ثابت |
| `مو_لوجس_لوجير_وارنينج_2` | `mo_logs.logger.WARNING` | ثابت |
| `مو_لوجس_وارنينج` | `mo_logs.WARNING` | ثابت |
| `مو_لوجس_وتيلس_MO_LOGS_يكستراس` | `mo_logs.utils.MO_LOGS_EXTRAS` | ثابت |
| `مو_لوجس_وتيلس_ستاكتراك` | `mo_logs.utils.STACKTRACE` | ثابت |
| `مو_لوجس_ونيكسبيكتيد` | `mo_logs.UNEXPECTED` | ثابت |
| `مو_لوجس_يكسيبتيونس_ALARM` | `mo_logs.exceptions.ALARM` | ثابت |
| `مو_لوجس_يكسيبتيونس_CR` | `mo_logs.exceptions.CR` | ثابت |
| `مو_لوجس_يكسيبتيونس_ERROR` | `mo_logs.exceptions.ERROR` | ثابت |
| `مو_لوجس_يكسيبتيونس_FATAL` | `mo_logs.exceptions.FATAL` | ثابت |
| `مو_لوجس_يكسيبتيونس_INFO` | `mo_logs.exceptions.INFO` | ثابت |
| `مو_لوجس_يكسيبتيونس_NOTE` | `mo_logs.exceptions.NOTE` | ثابت |
| `مو_لوجس_يكسيبتيونس_SHORT_ستاكس` | `mo_logs.exceptions.SHORT_STACKS` | ثابت |
| `مو_لوجس_يكسيبتيونس_TOO_DEEP` | `mo_logs.exceptions.TOO_DEEP` | ثابت |
| `مو_لوجس_يكسيبتيونس_وارنينج` | `mo_logs.exceptions.WARNING` | ثابت |
| `مو_لوجس_يكسيبتيونس_ونيكسبيكتيد` | `mo_logs.exceptions.UNEXPECTED` | ثابت |
