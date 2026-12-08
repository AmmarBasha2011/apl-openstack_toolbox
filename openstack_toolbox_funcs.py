"""مولّد تلقائياً — مكتبة openstack_toolbox لـ APL.

مكتبة src للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية src، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENSTACK_TOOLBOX_FUNCS = {
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري": "src.tools_registry.OptimizedToolRegistry",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اقرأ_ملف": "src.tools_registry.OptimizedToolRegistry.read_file",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اكتب_ملف": "src.tools_registry.OptimizedToolRegistry.write_file",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اناليز_كود": "src.tools_registry.OptimizedToolRegistry.analyze_code",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_بارس_تول_كالس": "src.tools_registry.OptimizedToolRegistry.parse_tool_calls",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_جلب_كل_تول_ديفينيتيونس": "src.tools_registry.OptimizedToolRegistry.get_all_tool_definitions",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_جلب_ماتشين_معلومات": "src.tools_registry.OptimizedToolRegistry.get_machine_info",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_سيرتش_ين_فيليس": "src.tools_registry.OptimizedToolRegistry.search_in_files",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_شغّل_كوماند": "src.tools_registry.OptimizedToolRegistry.run_command",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_شو_ديريكتوري_تري": "src.tools_registry.OptimizedToolRegistry.show_directory_tree",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_قائمة_ديريكتوري": "src.tools_registry.OptimizedToolRegistry.list_directory",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_يديت_ملف_أسطر": "src.tools_registry.OptimizedToolRegistry.edit_file_lines",
    "سرك_لوجير_جلب_سجل_ليفيل_فروم_فيربوسيتي": "src.logger.get_log_level_from_verbosity",
    "سرك_لوجير_سيتوب_لوجير": "src.logger.setup_logger",
    "سرك_لوجير_كولوريد_فورماتير": "src.logger.ColoredFormatter",
    "سرك_لوجير_كولوريد_فورماتير_فورمات": "src.logger.ColoredFormatter.format",
    "سرك_وتيلس_بارس_فلافور_اسم": "src.utils.parse_flavor_name",
    "سرك_وتيلس_برينت_هيدير": "src.utils.print_header",
    "سرك_وتيلس_فورمات_حجم": "src.utils.format_size",
    "سرك_وتيلس_يسوفورمات": "src.utils.isoformat",
    "سرك_يكسيبتيونس_SMTP_إعداد_خطأ": "src.exceptions.SMTPConfigError",
    "سرك_يكسيبتيونس_افتح_ستاك_تولبوكس_خطأ": "src.exceptions.OpenStackToolboxError",
    "سرك_يكسيبتيونس_اوثينتيكاتيون_خطأ": "src.exceptions.AuthenticationError",
    "سرك_يكسيبتيونس_بارسينج_خطأ": "src.exceptions.ParsingError",
    "سرك_يكسيبتيونس_بيلينج_خطأ": "src.exceptions.BillingError",
    "سرك_يكسيبتيونس_جنوكتشي_خطأ": "src.exceptions.GnocchiError",
    "سرك_يكسيبتيونس_ريساورك_نوت_فاوند_خطأ": "src.exceptions.ResourceNotFoundError",
    "سرك_يكسيبتيونس_كريدينتيالس_خطأ": "src.exceptions.CredentialsError",
    "سرك_يكسيبتيونس_كونفيجوراتيون_خطأ": "src.exceptions.ConfigurationError",
    "سرك_يكسيبتيونس_كونيكتيون_خطأ": "src.exceptions.ConnectionError",
    "سرك_يكسيبتيونس_ملف_وبيراتيون_خطأ": "src.exceptions.FileOperationError",
    "سرك_يكسيبتيونس_ميتريكس_كوليكتيون_خطأ": "src.exceptions.MetricsCollectionError",
}

OPENSTACK_TOOLBOX_CONSTS = {
}

IMPORT_MODULES = ['src', 'src.exceptions', 'src.logger', 'src.tools_registry', 'src.utils']
IMPORT_CHECK = r"(?<![\w.])(?:src)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENSTACK_TOOLBOX_HELP = [
    "# openstack_toolbox - مكتبة src للغة APL",
]

_OPENSTACK_TOOLBOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openstack_toolbox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENSTACK_TOOLBOX_CONSTS:
        return OPENSTACK_TOOLBOX_CONSTS[word]
    if word in OPENSTACK_TOOLBOX_FUNCS:
        return OPENSTACK_TOOLBOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENSTACK_TOOLBOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENSTACK_TOOLBOX_TOKEN.sub(_openstack_toolbox_replace, text)
