Last updated: 2026-12-08

# مكتبة openstack_toolbox للغة APL

مكتبة src للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `src`.

## التثبيت

```
عمار مكتبة تحميل openstack_toolbox
```

أو من داخل مشروعك:

```apl
استورد src
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `src`، فلازم تكون متسطبة:

```
pip install openstack-toolbox
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 32، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري` | `src.tools_registry.OptimizedToolRegistry` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اقرأ_ملف` | `src.tools_registry.OptimizedToolRegistry.read_file` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اكتب_ملف` | `src.tools_registry.OptimizedToolRegistry.write_file` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اناليز_كود` | `src.tools_registry.OptimizedToolRegistry.analyze_code` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_بارس_تول_كالس` | `src.tools_registry.OptimizedToolRegistry.parse_tool_calls` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_جلب_كل_تول_ديفينيتيونس` | `src.tools_registry.OptimizedToolRegistry.get_all_tool_definitions` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_جلب_ماتشين_معلومات` | `src.tools_registry.OptimizedToolRegistry.get_machine_info` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_سيرتش_ين_فيليس` | `src.tools_registry.OptimizedToolRegistry.search_in_files` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_شغّل_كوماند` | `src.tools_registry.OptimizedToolRegistry.run_command` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_شو_ديريكتوري_تري` | `src.tools_registry.OptimizedToolRegistry.show_directory_tree` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_قائمة_ديريكتوري` | `src.tools_registry.OptimizedToolRegistry.list_directory` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_يديت_ملف_أسطر` | `src.tools_registry.OptimizedToolRegistry.edit_file_lines` | دالة |
| `سرك_لوجير_جلب_سجل_ليفيل_فروم_فيربوسيتي` | `src.logger.get_log_level_from_verbosity` | دالة |
| `سرك_لوجير_سيتوب_لوجير` | `src.logger.setup_logger` | دالة |
| `سرك_لوجير_كولوريد_فورماتير` | `src.logger.ColoredFormatter` | دالة |
| `سرك_لوجير_كولوريد_فورماتير_فورمات` | `src.logger.ColoredFormatter.format` | دالة |
| `سرك_وتيلس_بارس_فلافور_اسم` | `src.utils.parse_flavor_name` | دالة |
| `سرك_وتيلس_برينت_هيدير` | `src.utils.print_header` | دالة |
| `سرك_وتيلس_فورمات_حجم` | `src.utils.format_size` | دالة |
| `سرك_وتيلس_يسوفورمات` | `src.utils.isoformat` | دالة |
| `سرك_يكسيبتيونس_SMTP_إعداد_خطأ` | `src.exceptions.SMTPConfigError` | دالة |
| `سرك_يكسيبتيونس_افتح_ستاك_تولبوكس_خطأ` | `src.exceptions.OpenStackToolboxError` | دالة |
| `سرك_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `src.exceptions.AuthenticationError` | دالة |
| `سرك_يكسيبتيونس_بارسينج_خطأ` | `src.exceptions.ParsingError` | دالة |
| `سرك_يكسيبتيونس_بيلينج_خطأ` | `src.exceptions.BillingError` | دالة |
| `سرك_يكسيبتيونس_جنوكتشي_خطأ` | `src.exceptions.GnocchiError` | دالة |
| `سرك_يكسيبتيونس_ريساورك_نوت_فاوند_خطأ` | `src.exceptions.ResourceNotFoundError` | دالة |
| `سرك_يكسيبتيونس_كريدينتيالس_خطأ` | `src.exceptions.CredentialsError` | دالة |
| `سرك_يكسيبتيونس_كونفيجوراتيون_خطأ` | `src.exceptions.ConfigurationError` | دالة |
| `سرك_يكسيبتيونس_كونيكتيون_خطأ` | `src.exceptions.ConnectionError` | دالة |
| `سرك_يكسيبتيونس_ملف_وبيراتيون_خطأ` | `src.exceptions.FileOperationError` | دالة |
| `سرك_يكسيبتيونس_ميتريكس_كوليكتيون_خطأ` | `src.exceptions.MetricsCollectionError` | دالة |
