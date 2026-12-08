# مكتبة ssh_docs للغة APL

مكتبة ssh_docs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ssh_docs`.

## التثبيت

```
عمار مكتبة تحميل ssh_docs
```

أو من داخل مشروعك:

```apl
استورد ssh_docs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ssh_docs`، فلازم تكون متسطبة:

```
pip install ssh-docs
```

## الكلمات اللي بتضيفها

**117 عنصراً عربياً** (الدوال: 115، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سش_دوكس_إعداد_إعداد` | `ssh_docs.config.Config` | دالة |
| `سش_دوكس_إعداد_اوتو_ديتيكت_سيت_اسم` | `ssh_docs.config.auto_detect_site_name` | دالة |
| `سش_دوكس_إعداد_اوتو_ديتيكت_كونتينت_روت` | `ssh_docs.config.auto_detect_content_root` | دالة |
| `سش_دوكس_إعداد_جينيرات_افتراضي_إعداد` | `ssh_docs.config.generate_default_config` | دالة |
| `سش_دوكس_إعداد_حمّل_إعداد` | `ssh_docs.config.load_config` | دالة |
| `سش_دوكس_تيمبلاتيس_جلب_اجينتس_مد_تيمبلات` | `ssh_docs.templates.get_agents_md_template` | دالة |
| `سش_دوكس_تيمبلاتيس_جلب_سكيل_مد_تيمبلات` | `ssh_docs.templates.get_skill_md_template` | دالة |
| `سش_دوكس_تيمبلاتيس_جلب_سيتوب_مد_تيمبلات` | `ssh_docs.templates.get_setup_md_template` | دالة |
| `سش_دوكس_تيمبلاتيس_جينيرات_اجينت_فيليس` | `ssh_docs.templates.generate_agent_files` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير` | `ssh_docs.server.SSHDocsServer` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير_إيقاف` | `ssh_docs.server.SSHDocsServer.stop` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بدء` | `ssh_docs.server.SSHDocsServer.start` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول` | `ssh_docs.server.SSHDocsServerProtocol` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_باسورد_اوث_سوبورتيد` | `ssh_docs.server.SSHDocsServerProtocol.password_auth_supported` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_بداية_اوث` | `ssh_docs.server.SSHDocsServerProtocol.begin_auth` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_بوبليك_مفتاح_اوث_سوبورتيد` | `ssh_docs.server.SSHDocsServerProtocol.public_key_auth_supported` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_سيسيون_ريكويستيد` | `ssh_docs.server.SSHDocsServerProtocol.session_requested` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_فاليدات_باسورد` | `ssh_docs.server.SSHDocsServerProtocol.validate_password` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_كبدينت_اوث_سوبورتيد` | `ssh_docs.server.SSHDocsServerProtocol.kbdint_auth_supported` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_كونيكتيون_لوست` | `ssh_docs.server.SSHDocsServerProtocol.connection_lost` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيرفير_بروتوكول_كونيكتيون_ماد` | `ssh_docs.server.SSHDocsServerProtocol.connection_made` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيسيون` | `ssh_docs.server.SSHDocsSession` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيسيون_بتي_ريكويستيد` | `ssh_docs.server.SSHDocsSession.pty_requested` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيسيون_بيانات_ريسيفيد` | `ssh_docs.server.SSHDocsSession.data_received` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيسيون_تيرمينال_حجم_تشانجيد` | `ssh_docs.server.SSHDocsSession.terminal_size_changed` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيسيون_سيسيون_ستارتيد` | `ssh_docs.server.SSHDocsSession.session_started` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيسيون_شيل_ريكويستيد` | `ssh_docs.server.SSHDocsSession.shell_requested` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيسيون_كونيكتيون_ماد` | `ssh_docs.server.SSHDocsSession.connection_made` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيسيون_يكسيك_ريكويستيد` | `ssh_docs.server.SSHDocsSession.exec_requested` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_سيسيون_يوف_ريسيفيد` | `ssh_docs.server.SSHDocsSession.eof_received` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_يكسيك_سيسيون` | `ssh_docs.server.SSHDocsExecSession` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_يكسيك_سيسيون_سيسيون_ستارتيد` | `ssh_docs.server.SSHDocsExecSession.session_started` | دالة |
| `سش_دوكس_سيرفير_SSH_دوكس_يكسيك_سيسيون_كونيكتيون_ماد` | `ssh_docs.server.SSHDocsExecSession.connection_made` | دالة |
| `سش_دوكس_سيرفير_شغّل_سيرفير` | `ssh_docs.server.run_server` | دالة |
| `سش_دوكس_شيل_SSH_دوكس_شيل` | `ssh_docs.shell.SSHDocsShell` | دالة |
| `سش_دوكس_شيل_SSH_دوكس_شيل_شغّل` | `ssh_docs.shell.SSHDocsShell.run` | دالة |
| `سش_دوكس_شيل_فاكتوري_افتراضي_شيل_فاكتوري` | `ssh_docs.shell_factory.DefaultShellFactory` | دالة |
| `سش_دوكس_شيل_فاكتوري_افتراضي_شيل_فاكتوري_إنشاء_شيل` | `ssh_docs.shell_factory.DefaultShellFactory.create_shell` | دالة |
| `سش_دوكس_شيل_فاكتوري_شيل_فاكتوري` | `ssh_docs.shell_factory.ShellFactory` | دالة |
| `سش_دوكس_شيل_فاكتوري_شيل_فاكتوري_إنشاء_شيل` | `ssh_docs.shell_factory.ShellFactory.create_shell` | دالة |
| `سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم` | `ssh_docs.filesystem.VirtualFileSystem` | دالة |
| `سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_اقرأ_نص` | `ssh_docs.filesystem.VirtualFileSystem.read_text` | دالة |
| `سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_جلوب` | `ssh_docs.filesystem.VirtualFileSystem.glob` | دالة |
| `سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_قائمة_دير` | `ssh_docs.filesystem.VirtualFileSystem.list_dir` | دالة |
| `سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_هل_دير` | `ssh_docs.filesystem.VirtualFileSystem.is_dir` | دالة |
| `سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_هل_ملف` | `ssh_docs.filesystem.VirtualFileSystem.is_file` | دالة |
| `سش_دوكس_فيليسيستيم_فيرتوال_ملف_سيستيم_يكسيستس` | `ssh_docs.filesystem.VirtualFileSystem.exists` | دالة |
| `سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم` | `ssh_docs.filesystem.LocalFileSystem` | دالة |
| `سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_اقرأ_نص` | `ssh_docs.filesystem.LocalFileSystem.read_text` | دالة |
| `سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_جلوب` | `ssh_docs.filesystem.LocalFileSystem.glob` | دالة |
| `سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_قائمة_دير` | `ssh_docs.filesystem.LocalFileSystem.list_dir` | دالة |
| `سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_هل_دير` | `ssh_docs.filesystem.LocalFileSystem.is_dir` | دالة |
| `سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_هل_ملف` | `ssh_docs.filesystem.LocalFileSystem.is_file` | دالة |
| `سش_دوكس_فيليسيستيم_لوكال_ملف_سيستيم_يكسيستس` | `ssh_docs.filesystem.LocalFileSystem.exists` | دالة |
| `سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم` | `ssh_docs.filesystem.CachedFileSystem` | دالة |
| `سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_اقرأ_نص` | `ssh_docs.filesystem.CachedFileSystem.read_text` | دالة |
| `سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_امسح_ذاكرة_مؤقتة` | `ssh_docs.filesystem.CachedFileSystem.clear_cache` | دالة |
| `سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_جلوب` | `ssh_docs.filesystem.CachedFileSystem.glob` | دالة |
| `سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_قائمة_دير` | `ssh_docs.filesystem.CachedFileSystem.list_dir` | دالة |
| `سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_هل_دير` | `ssh_docs.filesystem.CachedFileSystem.is_dir` | دالة |
| `سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_هل_ملف` | `ssh_docs.filesystem.CachedFileSystem.is_file` | دالة |
| `سش_دوكس_فيليسيستيم_مخزّن_ملف_سيستيم_يكسيستس` | `ssh_docs.filesystem.CachedFileSystem.exists` | دالة |
| `سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك` | `ssh_docs.filesystem.FileSystemService` | دالة |
| `سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_اقرأ_نص` | `ssh_docs.filesystem.FileSystemService.read_text` | دالة |
| `سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_جلوب` | `ssh_docs.filesystem.FileSystemService.glob` | دالة |
| `سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_قائمة_دير` | `ssh_docs.filesystem.FileSystemService.list_dir` | دالة |
| `سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_هل_دير` | `ssh_docs.filesystem.FileSystemService.is_dir` | دالة |
| `سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_هل_ملف` | `ssh_docs.filesystem.FileSystemService.is_file` | دالة |
| `سش_دوكس_فيليسيستيم_ملف_سيستيم_سيرفيك_يكسيستس` | `ssh_docs.filesystem.FileSystemService.exists` | دالة |
| `سش_دوكس_كلي_كومبليت_إعداد_فيليس` | `ssh_docs.cli.complete_config_files` | دالة |
| `سش_دوكس_كلي_مين` | `ssh_docs.cli.main` | دالة |
| `سش_دوكس_كوماندس_أساس_أساس_كوماند` | `ssh_docs.commands.base.BaseCommand` | دالة |
| `سش_دوكس_كوماندس_أساس_أساس_كوماند_اكتب_اوتبوت` | `ssh_docs.commands.base.BaseCommand.write_output` | دالة |
| `سش_دوكس_كوماندس_أساس_أساس_كوماند_اكتب_خطأ` | `ssh_docs.commands.base.BaseCommand.write_error` | دالة |
| `سش_دوكس_كوماندس_أساس_أساس_كوماند_يكسيكوت` | `ssh_docs.commands.base.BaseCommand.execute` | دالة |
| `سش_دوكس_كوماندس_أساس_شيل_كونتيكست` | `ssh_docs.commands.base.ShellContext` | دالة |
| `سش_دوكس_كوماندس_بود_بود_كوماند` | `ssh_docs.commands.pwd.PwdCommand` | دالة |
| `سش_دوكس_كوماندس_بود_بود_كوماند_يكسيكوت` | `ssh_docs.commands.pwd.PwdCommand.execute` | دالة |
| `سش_دوكس_كوماندس_جد_جد_كوماند` | `ssh_docs.commands.find.FindCommand` | دالة |
| `سش_دوكس_كوماندس_جد_جد_كوماند_يكسيكوت` | `ssh_docs.commands.find.FindCommand.execute` | دالة |
| `سش_دوكس_كوماندس_جريب_جريب_كوماند` | `ssh_docs.commands.grep.GrepCommand` | دالة |
| `سش_دوكس_كوماندس_جريب_جريب_كوماند_يكسيكوت` | `ssh_docs.commands.grep.GrepCommand.execute` | دالة |
| `سش_دوكس_كوماندس_رأس_ذيل_ذيل_كوماند` | `ssh_docs.commands.head_tail.TailCommand` | دالة |
| `سش_دوكس_كوماندس_رأس_ذيل_ذيل_كوماند_يكسيكوت` | `ssh_docs.commands.head_tail.TailCommand.execute` | دالة |
| `سش_دوكس_كوماندس_رأس_ذيل_رأس_كوماند` | `ssh_docs.commands.head_tail.HeadCommand` | دالة |
| `سش_دوكس_كوماندس_رأس_ذيل_رأس_كوماند_يكسيكوت` | `ssh_docs.commands.head_tail.HeadCommand.execute` | دالة |
| `سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري` | `ssh_docs.commands.registry.CommandRegistry` | دالة |
| `سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري_جلب_كوماند` | `ssh_docs.commands.registry.CommandRegistry.get_command` | دالة |
| `سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري_ريجيستير` | `ssh_docs.commands.registry.CommandRegistry.register` | دالة |
| `سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري_قائمة_كوماندس` | `ssh_docs.commands.registry.CommandRegistry.list_commands` | دالة |
| `سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري_يكسيكوت` | `ssh_docs.commands.registry.CommandRegistry.execute` | دالة |
| `سش_دوكس_كوماندس_ريجيستري_كوماند_ريجيستري_يملك_كوماند` | `ssh_docs.commands.registry.CommandRegistry.has_command` | دالة |
| `سش_دوكس_كوماندس_كات_كات_كوماند` | `ssh_docs.commands.cat.CatCommand` | دالة |
| `سش_دوكس_كوماندس_كات_كات_كوماند_يكسيكوت` | `ssh_docs.commands.cat.CatCommand.execute` | دالة |
| `سش_دوكس_كوماندس_كد_كد_كوماند` | `ssh_docs.commands.cd.CdCommand` | دالة |
| `سش_دوكس_كوماندس_كد_كد_كوماند_يكسيكوت` | `ssh_docs.commands.cd.CdCommand.execute` | دالة |
| `سش_دوكس_كوماندس_لس_لس_كوماند` | `ssh_docs.commands.ls.LsCommand` | دالة |
| `سش_دوكس_كوماندس_لس_لس_كوماند_يكسيكوت` | `ssh_docs.commands.ls.LsCommand.execute` | دالة |
| `سش_دوكس_كوماندس_مسار_وتيلس_مسار_ريسولفير` | `ssh_docs.commands.path_utils.PathResolver` | دالة |
| `سش_دوكس_كوماندس_مسار_وتيلس_مسار_ريسولفير_إلى_ريل_مسار` | `ssh_docs.commands.path_utils.PathResolver.to_real_path` | دالة |
| `سش_دوكس_كوماندس_مسار_وتيلس_مسار_ريسولفير_إلى_فيرتوال_مسار` | `ssh_docs.commands.path_utils.PathResolver.to_virtual_path` | دالة |
| `سش_دوكس_كوماندس_مسار_وتيلس_مسار_ريسولفير_ريسولف_فيرتوال_مسار` | `ssh_docs.commands.path_utils.PathResolver.resolve_virtual_path` | دالة |
| `سش_دوكس_كوماندس_هيلب_هيلب_كوماند` | `ssh_docs.commands.help.HelpCommand` | دالة |
| `سش_دوكس_كوماندس_هيلب_هيلب_كوماند_يكسيكوت` | `ssh_docs.commands.help.HelpCommand.execute` | دالة |
| `سش_دوكس_معدل_ليميتير_كونيكتيون_إحصاءات` | `ssh_docs.rate_limiter.ConnectionStats` | دالة |
| `سش_دوكس_معدل_ليميتير_معدل_حد_إعداد` | `ssh_docs.rate_limiter.RateLimitConfig` | دالة |
| `سش_دوكس_معدل_ليميتير_معدل_ليميتير` | `ssh_docs.rate_limiter.RateLimiter` | دالة |
| `سش_دوكس_معدل_ليميتير_معدل_ليميتير_إيقاف` | `ssh_docs.rate_limiter.RateLimiter.stop` | دالة |
| `سش_دوكس_معدل_ليميتير_معدل_ليميتير_بدء` | `ssh_docs.rate_limiter.RateLimiter.start` | دالة |
| `سش_دوكس_معدل_ليميتير_معدل_ليميتير_تشيك_كونيكتيون_الويد` | `ssh_docs.rate_limiter.RateLimiter.check_connection_allowed` | دالة |
| `سش_دوكس_معدل_ليميتير_معدل_ليميتير_جلب_إحصاءات` | `ssh_docs.rate_limiter.RateLimiter.get_stats` | دالة |
| `سش_دوكس_معدل_ليميتير_معدل_ليميتير_ريكورد_اوث_سوكسيس` | `ssh_docs.rate_limiter.RateLimiter.record_auth_success` | دالة |
| `سش_دوكس_معدل_ليميتير_معدل_ليميتير_ريكورد_اوث_فيلور` | `ssh_docs.rate_limiter.RateLimiter.record_auth_failure` | دالة |
| `سش_دوكس_معدل_ليميتير_معدل_ليميتير_ريكورد_ديسكونيكتيون` | `ssh_docs.rate_limiter.RateLimiter.record_disconnection` | دالة |
| `سش_دوكس_معدل_ليميتير_معدل_ليميتير_ريكورد_كونيكتيون` | `ssh_docs.rate_limiter.RateLimiter.record_connection` | دالة |
| `سش_دوكس_إعداد_HAS_YAML` | `ssh_docs.config.HAS_YAML` | ثابت |
| `سش_دوكس_كوماندس_أساس_TYPE_تشيكينج` | `ssh_docs.commands.base.TYPE_CHECKING` | ثابت |
