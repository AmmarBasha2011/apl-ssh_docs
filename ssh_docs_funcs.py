"""مولّد تلقائياً — مكتبة ssh_docs لـ APL.

مكتبة ssh_docs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ssh_docs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SSH_DOCS_FUNCS = {
    "سش_دوكس_إعداد_إعداد": "ssh_docs.config.Config",
    "سش_دوكس_إعداد_اوتو_ديتيكت_سيت_اسم": "ssh_docs.config.auto_detect_site_name",
    "سش_دوكس_إعداد_اوتو_ديتيكت_كونتينت_روت": "ssh_docs.config.auto_detect_content_root",
    "سش_دوكس_إعداد_جينيرات_افتراضي_إعداد": "ssh_docs.config.generate_default_config",
    "سش_دوكس_إعداد_حمّل_إعداد": "ssh_docs.config.load_config",
    "سش_دوكس_تيمبلاتيس_جلب_اجينتس_مد_تيمبلات": "ssh_docs.templates.get_agents_md_template",
    "سش_دوكس_تيمبلاتيس_جلب_سكيل_مد_تيمبلات": "ssh_docs.templates.get_skill_md_template",
    "سش_دوكس_تيمبلاتيس_جلب_سيتوب_مد_تيمبلات": "ssh_docs.templates.get_setup_md_template",
    "سش_دوكس_تيمبلاتيس_جينيرات_اجينت_فيليس": "ssh_docs.templates.generate_agent_files",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير": "ssh_docs.server.SSHDocsServer",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير_إيقاف": "ssh_docs.server.SSHDocsServer.stop",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بدء": "ssh_docs.server.SSHDocsServer.start",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول": "ssh_docs.server.SSHDocsServerProtocol",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_باسورد_اوث_سوبورتيد": "ssh_docs.server.SSHDocsServerProtocol.password_auth_supported",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_بداية_اوث": "ssh_docs.server.SSHDocsServerProtocol.begin_auth",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_بوبليك_مفتاح_اوث_سوبورتيد": "ssh_docs.server.SSHDocsServerProtocol.public_key_auth_supported",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_سيسيون_ريكويستيد": "ssh_docs.server.SSHDocsServerProtocol.session_requested",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_فاليدات_باسورد": "ssh_docs.server.SSHDocsServerProtocol.validate_password",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_كبدينت_اوث_سوبورتيد": "ssh_docs.server.SSHDocsServerProtocol.kbdint_auth_supported",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_كونيكتيون_لوست": "ssh_docs.server.SSHDocsServerProtocol.connection_lost",
    "سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_كونيكتيون_ماد": "ssh_docs.server.SSHDocsServerProtocol.connection_made",
    "سش_دوكس_سيرفير_SSH_دوكس_سيسيون": "ssh_docs.server.SSHDocsSession",
    "سش_دوكس_سيرفير_SSH_دوكس_سيسيون_بتي_ريكويستيد": "ssh_docs.server.SSHDocsSession.pty_requested",
    "سش_دوكس_سيرفير_SSH_دوكس_سيسيون_بيانات_ريسيفيد": "ssh_docs.server.SSHDocsSession.data_received",
    "سش_دوكس_سيرفير_SSH_دوكس_سيسيون_تيرمينال_حجم_تشانجيد": "ssh_docs.server.SSHDocsSession.terminal_size_changed",
    "سش_دوكس_سيرفير_SSH_دوكس_سيسيون_سيسيون_ستارتيد": "ssh_docs.server.SSHDocsSession.session_started",
    "سش_دوكس_سيرفير_SSH_دوكس_سيسيون_شيل_ريكويستيد": "ssh_docs.server.SSHDocsSession.shell_requested",
    "سش_دوكس_سيرفير_SSH_دوكس_سيسيون_كونيكتيون_ماد": "ssh_docs.server.SSHDocsSession.connection_made",
    "سش_دوكس_سيرفير_SSH_دوكس_سيسيون_يكسيك_ريكويستيد": "ssh_docs.server.SSHDocsSession.exec_requested",
    "سش_دوكس_سيرفير_SSH_دوكس_سيسيون_يوف_ريسيفيد": "ssh_docs.server.SSHDocsSession.eof_received",
    "سش_دوكس_سيرفير_SSH_دوكس_يكسيك_سيسيون": "ssh_docs.server.SSHDocsExecSession",
    "سش_دوكس_سيرفير_SSH_دوكس_يكسيك_سيسيون_سيسيون_ستارتيد": "ssh_docs.server.SSHDocsExecSession.session_started",
    "سش_دوكس_سيرفير_SSH_دوكس_يكسيك_سيسيون_كونيكتيون_ماد": "ssh_docs.server.SSHDocsExecSession.connection_made",
    "سش_دوكس_سيرفير_شغّل_سيرفير": "ssh_docs.server.run_server",
    "سش_دوكس_شيل_SSH_دوكس_شيل": "ssh_docs.shell.SSHDocsShell",
    "سش_دوكس_شيل_SSH_دوكس_شيل_شغّل": "ssh_docs.shell.SSHDocsShell.run",
    "سش_دوكس_شيل_فاكتوري_افتراضي_شيل_فاكتوري": "ssh_docs.shell_factory.DefaultShellFactory",
    "سش_دوكس_شيل_فاكتوري_افتراضي_شيل_فاكتوري_إنشاء_شيل": "ssh_docs.shell_factory.DefaultShellFactory.create_shell",
    "سش_دوكس_شيل_فاكتوري_شيل_فاكتوري": "ssh_docs.shell_factory.ShellFactory",
    "سش_دوكس_شيل_فاكتوري_شيل_فاكتوري_إنشاء_شيل": "ssh_docs.shell_factory.ShellFactory.create_shell",
    "سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم": "ssh_docs.filesystem.VirtualFileSystem",
    "سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_اقرأ_نص": "ssh_docs.filesystem.VirtualFileSystem.read_text",
    "سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_جلوب": "ssh_docs.filesystem.VirtualFileSystem.glob",
    "سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_قائمة_دير": "ssh_docs.filesystem.VirtualFileSystem.list_dir",
    "سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_هل_دير": "ssh_docs.filesystem.VirtualFileSystem.is_dir",
    "سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_هل_ملف": "ssh_docs.filesystem.VirtualFileSystem.is_file",
    "سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_يكسيستس": "ssh_docs.filesystem.VirtualFileSystem.exists",
    "سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم": "ssh_docs.filesystem.LocalFileSystem",
    "سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_اقرأ_نص": "ssh_docs.filesystem.LocalFileSystem.read_text",
    "سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_جلوب": "ssh_docs.filesystem.LocalFileSystem.glob",
    "سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_قائمة_دير": "ssh_docs.filesystem.LocalFileSystem.list_dir",
    "سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_هل_دير": "ssh_docs.filesystem.LocalFileSystem.is_dir",
    "سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_هل_ملف": "ssh_docs.filesystem.LocalFileSystem.is_file",
    "سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_يكسيستس": "ssh_docs.filesystem.LocalFileSystem.exists",
    "سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم": "ssh_docs.filesystem.CachedFileSystem",
    "سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_اقرأ_نص": "ssh_docs.filesystem.CachedFileSystem.read_text",
    "سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_امسح_ذاكرة_مؤقتة": "ssh_docs.filesystem.CachedFileSystem.clear_cache",
    "سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_جلوب": "ssh_docs.filesystem.CachedFileSystem.glob",
    "سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_قائمة_دير": "ssh_docs.filesystem.CachedFileSystem.list_dir",
    "سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_هل_دير": "ssh_docs.filesystem.CachedFileSystem.is_dir",
    "سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_هل_ملف": "ssh_docs.filesystem.CachedFileSystem.is_file",
    "سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_يكسيستس": "ssh_docs.filesystem.CachedFileSystem.exists",
    "سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك": "ssh_docs.filesystem.FileSystemService",
    "سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_اقرأ_نص": "ssh_docs.filesystem.FileSystemService.read_text",
    "سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_جلوب": "ssh_docs.filesystem.FileSystemService.glob",
    "سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_قائمة_دير": "ssh_docs.filesystem.FileSystemService.list_dir",
    "سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_هل_دير": "ssh_docs.filesystem.FileSystemService.is_dir",
    "سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_هل_ملف": "ssh_docs.filesystem.FileSystemService.is_file",
    "سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_يكسيستس": "ssh_docs.filesystem.FileSystemService.exists",
    "سش_دوكس_كلي_كومبليت_إعداد_فيليس": "ssh_docs.cli.complete_config_files",
    "سش_دوكس_كلي_مين": "ssh_docs.cli.main",
    "سش_دوكس_كوماندس_أساس_أساس_كوماند": "ssh_docs.commands.base.BaseCommand",
    "سش_دوكس_كوماندس_أساس_أساس_كوماند_اكتب_اوتبوت": "ssh_docs.commands.base.BaseCommand.write_output",
    "سش_دوكس_كوماندس_أساس_أساس_كوماند_اكتب_خطأ": "ssh_docs.commands.base.BaseCommand.write_error",
    "سش_دوكس_كوماندس_أساس_أساس_كوماند_يكسيكوت": "ssh_docs.commands.base.BaseCommand.execute",
    "سش_دوكس_كوماندس_أساس_شيل_كونتيكست": "ssh_docs.commands.base.ShellContext",
    "سش_دوكس_كوماندس_بود_بود_كوماند": "ssh_docs.commands.pwd.PwdCommand",
    "سش_دوكس_كوماندس_بود_بود_كوماند_يكسيكوت": "ssh_docs.commands.pwd.PwdCommand.execute",
    "سش_دوكس_كوماندس_جد_جد_كوماند": "ssh_docs.commands.find.FindCommand",
    "سش_دوكس_كوماندس_جد_جد_كوماند_يكسيكوت": "ssh_docs.commands.find.FindCommand.execute",
    "سش_دوكس_كوماندس_جريب_جريب_كوماند": "ssh_docs.commands.grep.GrepCommand",
    "سش_دوكس_كوماندس_جريب_جريب_كوماند_يكسيكوت": "ssh_docs.commands.grep.GrepCommand.execute",
    "سش_دوكس_كوماندس_رأس_ذيل_ذيل_كوماند": "ssh_docs.commands.head_tail.TailCommand",
    "سش_دوكس_كوماندس_رأس_ذيل_ذيل_كوماند_يكسيكوت": "ssh_docs.commands.head_tail.TailCommand.execute",
    "سش_دوكس_كوماندس_رأس_ذيل_رأس_كوماند": "ssh_docs.commands.head_tail.HeadCommand",
    "سش_دوكس_كوماندس_رأس_ذيل_رأس_كوماند_يكسيكوت": "ssh_docs.commands.head_tail.HeadCommand.execute",
    "سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري": "ssh_docs.commands.registry.CommandRegistry",
    "سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري_جلب_كوماند": "ssh_docs.commands.registry.CommandRegistry.get_command",
    "سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري_ريجيستير": "ssh_docs.commands.registry.CommandRegistry.register",
    "سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري_قائمة_كوماندس": "ssh_docs.commands.registry.CommandRegistry.list_commands",
    "سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري_يكسيكوت": "ssh_docs.commands.registry.CommandRegistry.execute",
    "سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري_يملك_كوماند": "ssh_docs.commands.registry.CommandRegistry.has_command",
    "سش_دوكس_كوماندس_كات_كات_كوماند": "ssh_docs.commands.cat.CatCommand",
    "سش_دوكس_كوماندس_كات_كات_كوماند_يكسيكوت": "ssh_docs.commands.cat.CatCommand.execute",
    "سش_دوكس_كوماندس_كد_كد_كوماند": "ssh_docs.commands.cd.CdCommand",
    "سش_دوكس_كوماندس_كد_كد_كوماند_يكسيكوت": "ssh_docs.commands.cd.CdCommand.execute",
    "سش_دوكس_كوماندس_لس_لس_كوماند": "ssh_docs.commands.ls.LsCommand",
    "سش_دوكس_كوماندس_لس_لس_كوماند_يكسيكوت": "ssh_docs.commands.ls.LsCommand.execute",
    "سش_دوكس_كوماندس_مسار_وتيلس_مسار_ريسولفير": "ssh_docs.commands.path_utils.PathResolver",
    "سش_دوكس_كوماندس_مسار_وتيلس_مسار_ريسولفير_إلى_ريل_مسار": "ssh_docs.commands.path_utils.PathResolver.to_real_path",
    "سش_دوكس_كوماندس_مسار_وتيلس_مسار_ريسولفير_إلى_فيرتوال_مسار": "ssh_docs.commands.path_utils.PathResolver.to_virtual_path",
    "سش_دوكس_كوماندس_مسار_وتيلس_مسار_ريسولفير_ريسولف_فيرتوال_مسار": "ssh_docs.commands.path_utils.PathResolver.resolve_virtual_path",
    "سش_دوكس_كوماندس_هيلب_هيلب_كوماند": "ssh_docs.commands.help.HelpCommand",
    "سش_دوكس_كوماندس_هيلب_هيلب_كوماند_يكسيكوت": "ssh_docs.commands.help.HelpCommand.execute",
    "سش_دوكس_معدل_ليميتير_كونيكتيون_إحصاءات": "ssh_docs.rate_limiter.ConnectionStats",
    "سش_دوكس_معدل_ليميتير_معدل_حد_إعداد": "ssh_docs.rate_limiter.RateLimitConfig",
    "سش_دوكس_معدل_ليميتير_معدل_ليميتير": "ssh_docs.rate_limiter.RateLimiter",
    "سش_دوكس_معدل_ليميتير_معدل_ليميتير_إيقاف": "ssh_docs.rate_limiter.RateLimiter.stop",
    "سش_دوكس_معدل_ليميتير_معدل_ليميتير_بدء": "ssh_docs.rate_limiter.RateLimiter.start",
    "سش_دوكس_معدل_ليميتير_معدل_ليميتير_تشيك_كونيكتيون_الويد": "ssh_docs.rate_limiter.RateLimiter.check_connection_allowed",
    "سش_دوكس_معدل_ليميتير_معدل_ليميتير_جلب_إحصاءات": "ssh_docs.rate_limiter.RateLimiter.get_stats",
    "سش_دوكس_معدل_ليميتير_معدل_ليميتير_ريكورد_اوث_سوكسيس": "ssh_docs.rate_limiter.RateLimiter.record_auth_success",
    "سش_دوكس_معدل_ليميتير_معدل_ليميتير_ريكورد_اوث_فيلور": "ssh_docs.rate_limiter.RateLimiter.record_auth_failure",
    "سش_دوكس_معدل_ليميتير_معدل_ليميتير_ريكورد_ديسكونيكتيون": "ssh_docs.rate_limiter.RateLimiter.record_disconnection",
    "سش_دوكس_معدل_ليميتير_معدل_ليميتير_ريكورد_كونيكتيون": "ssh_docs.rate_limiter.RateLimiter.record_connection",
}

SSH_DOCS_CONSTS = {
    "سش_دوكس_إعداد_HAS_YAML": "ssh_docs.config.HAS_YAML",
    "سش_دوكس_كوماندس_أساس_TYPE_تشيكينج": "ssh_docs.commands.base.TYPE_CHECKING",
}

IMPORT_MODULES = ['ssh_docs', 'ssh_docs.cli', 'ssh_docs.commands.base', 'ssh_docs.commands.cat', 'ssh_docs.commands.cd', 'ssh_docs.commands.find', 'ssh_docs.commands.grep', 'ssh_docs.commands.head_tail', 'ssh_docs.commands.help', 'ssh_docs.commands.ls', 'ssh_docs.commands.path_utils', 'ssh_docs.commands.pwd', 'ssh_docs.commands.registry', 'ssh_docs.config', 'ssh_docs.filesystem', 'ssh_docs.rate_limiter', 'ssh_docs.server', 'ssh_docs.shell', 'ssh_docs.shell_factory', 'ssh_docs.templates']
IMPORT_CHECK = r"(?<![\w.])(?:ssh_docs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SSH_DOCS_HELP = [
    "# ssh_docs - مكتبة ssh_docs للغة APL",
]

_SSH_DOCS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ssh_docs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SSH_DOCS_CONSTS:
        return SSH_DOCS_CONSTS[word]
    if word in SSH_DOCS_FUNCS:
        return SSH_DOCS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SSH_DOCS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SSH_DOCS_TOKEN.sub(_ssh_docs_replace, text)
