"""مولّد تلقائياً — مكتبة pytest_subprocess لـ APL.

مكتبة pytest_subprocess للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_subprocess، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_SUBPROCESS_FUNCS = {
    "بيتيست_سوبروسيس_بروسيس_ديسباتشير_بروسيس_ديسباتشير": "pytest_subprocess.process_dispatcher.ProcessDispatcher",
    "بيتيست_سوبروسيس_بروسيس_ديسباتشير_بروسيس_ديسباتشير_اسينك_شيل": "pytest_subprocess.process_dispatcher.ProcessDispatcher.async_shell",
    "بيتيست_سوبروسيس_بروسيس_ديسباتشير_بروسيس_ديسباتشير_اسينك_يكسيك": "pytest_subprocess.process_dispatcher.ProcessDispatcher.async_exec",
    "بيتيست_سوبروسيس_بروسيس_ديسباتشير_بروسيس_ديسباتشير_ديريجيستير": "pytest_subprocess.process_dispatcher.ProcessDispatcher.deregister",
    "بيتيست_سوبروسيس_بروسيس_ديسباتشير_بروسيس_ديسباتشير_ديسباتش": "pytest_subprocess.process_dispatcher.ProcessDispatcher.dispatch",
    "بيتيست_سوبروسيس_بروسيس_ديسباتشير_بروسيس_ديسباتشير_ريجيستير": "pytest_subprocess.process_dispatcher.ProcessDispatcher.register",
    "بيتيست_سوبروسيس_بروسيس_ديسباتشير_فاك_بوبين_غلاف": "pytest_subprocess.process_dispatcher.FakePopenWrapper",
    "بيتيست_سوبروسيس_بروسيس_ريكوردير_بروسيس_ريكوردير": "pytest_subprocess.process_recorder.ProcessRecorder",
    "بيتيست_سوبروسيس_بروسيس_ريكوردير_بروسيس_ريكوردير_استدعاء_عدد": "pytest_subprocess.process_recorder.ProcessRecorder.call_count",
    "بيتيست_سوبروسيس_بروسيس_ريكوردير_بروسيس_ريكوردير_امسح": "pytest_subprocess.process_recorder.ProcessRecorder.clear",
    "بيتيست_سوبروسيس_بروسيس_ريكوردير_بروسيس_ريكوردير_جلب_ماتشينج_كالس": "pytest_subprocess.process_recorder.ProcessRecorder.get_matching_calls",
    "بيتيست_سوبروسيس_بروسيس_ريكوردير_بروسيس_ريكوردير_واس_كاليد": "pytest_subprocess.process_recorder.ProcessRecorder.was_called",
    "بيتيست_سوبروسيس_فاك_بروسيس_فاك_بروسيس": "pytest_subprocess.fake_process.FakeProcess",
    "بيتيست_سوبروسيس_فاك_بروسيس_فاك_بروسيس_استدعاء_عدد": "pytest_subprocess.fake_process.FakeProcess.call_count",
    "بيتيست_سوبروسيس_فاك_بروسيس_فاك_بروسيس_الو_ونريجيستيريد": "pytest_subprocess.fake_process.FakeProcess.allow_unregistered",
    "بيتيست_سوبروسيس_فاك_بروسيس_فاك_بروسيس_باس_كوماند": "pytest_subprocess.fake_process.FakeProcess.pass_command",
    "بيتيست_سوبروسيس_فاك_بروسيس_فاك_بروسيس_ريجيستير": "pytest_subprocess.fake_process.FakeProcess.register",
    "بيتيست_سوبروسيس_فاك_بروسيس_فاك_بروسيس_ريجيستير_سوبروسيس": "pytest_subprocess.fake_process.FakeProcess.register_subprocess",
    "بيتيست_سوبروسيس_فاك_بروسيس_فاك_بروسيس_كونتيكست": "pytest_subprocess.fake_process.FakeProcess.context",
    "بيتيست_سوبروسيس_فاك_بروسيس_فاك_بروسيس_كيب_آخر_بروسيس": "pytest_subprocess.fake_process.FakeProcess.keep_last_process",
    "بيتيست_سوبروسيس_فاك_بوبين_اسينك_فاك_بوبين": "pytest_subprocess.fake_popen.AsyncFakePopen",
    "بيتيست_سوبروسيس_فاك_بوبين_اسينك_فاك_بوبين_انتظار": "pytest_subprocess.fake_popen.AsyncFakePopen.wait",
    "بيتيست_سوبروسيس_فاك_بوبين_اسينك_فاك_بوبين_شغّل_ثريد": "pytest_subprocess.fake_popen.AsyncFakePopen.run_thread",
    "بيتيست_سوبروسيس_فاك_بوبين_اسينك_فاك_بوبين_كومونيكات": "pytest_subprocess.fake_popen.AsyncFakePopen.communicate",
    "بيتيست_سوبروسيس_فاك_بوبين_اسينك_فاك_بوبين_يفالوات": "pytest_subprocess.fake_popen.AsyncFakePopen.evaluate",
    "بيتيست_سوبروسيس_فاك_بوبين_فاك_بوبين": "pytest_subprocess.fake_popen.FakePopen",
    "بيتيست_سوبروسيس_فاك_بوبين_فاك_بوبين_انتظار": "pytest_subprocess.fake_popen.FakePopen.wait",
    "بيتيست_سوبروسيس_فاك_بوبين_فاك_بوبين_بول": "pytest_subprocess.fake_popen.FakePopen.poll",
    "بيتيست_سوبروسيس_فاك_بوبين_فاك_بوبين_تيرمينات": "pytest_subprocess.fake_popen.FakePopen.terminate",
    "بيتيست_سوبروسيس_فاك_بوبين_فاك_بوبين_ريسيفيد_سيجنالس": "pytest_subprocess.fake_popen.FakePopen.received_signals",
    "بيتيست_سوبروسيس_فاك_بوبين_فاك_بوبين_ساف_انسخ": "pytest_subprocess.fake_popen.FakePopen.safe_copy",
    "بيتيست_سوبروسيس_فاك_بوبين_فاك_بوبين_سيند_سيجنال": "pytest_subprocess.fake_popen.FakePopen.send_signal",
    "بيتيست_سوبروسيس_فاك_بوبين_فاك_بوبين_شغّل_ثريد": "pytest_subprocess.fake_popen.FakePopen.run_thread",
    "بيتيست_سوبروسيس_فاك_بوبين_فاك_بوبين_كومونيكات": "pytest_subprocess.fake_popen.FakePopen.communicate",
    "بيتيست_سوبروسيس_فاك_بوبين_فاك_بوبين_كونفيجور": "pytest_subprocess.fake_popen.FakePopen.configure",
    "بيتيست_سوبروسيس_فاك_بوبين_فاك_بوبين_كيل": "pytest_subprocess.fake_popen.FakePopen.kill",
    "بيتيست_سوبروسيس_فيكستوريس_فب": "pytest_subprocess.fixtures.fp",
    "بيتيست_سوبروسيس_وتيلس_أي": "pytest_subprocess.utils.Any",
    "بيتيست_سوبروسيس_وتيلس_بروجرام": "pytest_subprocess.utils.Program",
    "بيتيست_سوبروسيس_وتيلس_ثريد": "pytest_subprocess.utils.Thread",
    "بيتيست_سوبروسيس_وتيلس_ثريد_شغّل": "pytest_subprocess.utils.Thread.run",
    "بيتيست_سوبروسيس_وتيلس_ريجيكس": "pytest_subprocess.utils.Regex",
    "بيتيست_سوبروسيس_وتيلس_كوماند": "pytest_subprocess.utils.Command",
    "بيتيست_سوبروسيس_يكسيبتيونس_بروسيس_نوت_ريجيستيريد_خطأ": "pytest_subprocess.exceptions.ProcessNotRegisteredError",
    "بيتيست_سوبروسيس_يكسيبتيونس_بلوجين_ينتيرنال_خطأ": "pytest_subprocess.exceptions.PluginInternalError",
    "بيتيست_سوبروسيس_يكسيبتيونس_ينكوريكت_بروسيس_ديفينيتيون": "pytest_subprocess.exceptions.IncorrectProcessDefinition",
}

PYTEST_SUBPROCESS_CONSTS = {
    "بيتيست_سوبروسيس_اسينسيو_سوبروسيس_PIPE": "pytest_subprocess.asyncio_subprocess.PIPE",
    "بيتيست_سوبروسيس_اسينسيو_سوبروسيس_ديفنول": "pytest_subprocess.asyncio_subprocess.DEVNULL",
    "بيتيست_سوبروسيس_اسينسيو_سوبروسيس_ستداوت": "pytest_subprocess.asyncio_subprocess.STDOUT",
    "بيتيست_سوبروسيس_بروسيس_ريكوردير_TYPE_تشيكينج": "pytest_subprocess.process_recorder.TYPE_CHECKING",
    "بيتيست_سوبروسيس_وتيلس_TYPE_تشيكينج": "pytest_subprocess.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_subprocess', 'pytest_subprocess.asyncio_subprocess', 'pytest_subprocess.exceptions', 'pytest_subprocess.fake_popen', 'pytest_subprocess.fake_process', 'pytest_subprocess.fixtures', 'pytest_subprocess.process_dispatcher', 'pytest_subprocess.process_recorder', 'pytest_subprocess.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_subprocess)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_SUBPROCESS_HELP = [
    "# pytest_subprocess - مكتبة pytest_subprocess للغة APL",
]

_PYTEST_SUBPROCESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_subprocess_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_SUBPROCESS_CONSTS:
        return PYTEST_SUBPROCESS_CONSTS[word]
    if word in PYTEST_SUBPROCESS_FUNCS:
        return PYTEST_SUBPROCESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_SUBPROCESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_SUBPROCESS_TOKEN.sub(_pytest_subprocess_replace, text)
