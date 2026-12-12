"""مولّد تلقائياً — مكتبة later لـ APL.

مكتبة later للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية later، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LATER_FUNCS = {
    "لاتير_تاسك_اس_تاسك": "later.task.as_task",
    "لاتير_تاسك_اسينك_كالابل": "later.task.AsyncCallable",
    "لاتير_تاسك_تاسك_سينتينيل": "later.task.TaskSentinel",
    "لاتير_تاسك_كانسيل": "later.task.cancel",
    "لاتير_تاسك_هيرد": "later.task.herd",
    "لاتير_تاسك_واتشير": "later.task.Watcher",
    "لاتير_تاسك_واتشير_أضف_بريكسيت_رد_نداء": "later.task.Watcher.add_preexit_callback",
    "لاتير_تاسك_واتشير_إنشاء_تاسك": "later.task.Watcher.create_task",
    "لاتير_تاسك_واتشير_جلب": "later.task.Watcher.get",
    "لاتير_تاسك_واتشير_خطأ": "later.task.WatcherError",
    "لاتير_تاسك_واتشير_كانسيل": "later.task.Watcher.cancel",
    "لاتير_تاسك_واتشير_واتش": "later.task.Watcher.watch",
    "لاتير_تاسك_واتشير_ونواتش": "later.task.Watcher.unwatch",
    "لاتير_رونير_باوس_يكسيستينج_لوب": "later.runner.pause_existing_loop",
    "لاتير_رونير_شغّل_نيستيد": "later.runner.run_nested",
    "لاتير_رونير_كانسيل_كل_تاسكس": "later.runner.cancel_all_tasks",
    "لاتير_كوراوتين_جاثير": "later.coroutine.gather",
    "لاتير_كوراوتين_كوراوتين_تيمير": "later.coroutine.coroutine_timer",
    "لاتير_ونيتيست_تيست_تاسك_تيست_تاسك": "later.unittest.test_task.TestTask",
    "لاتير_ونيتيست_تيست_تاسك_تيست_تاسك_أضف_دون_رد_نداء": "later.unittest.test_task.TestTask.add_done_callback",
    "لاتير_ونيتيست_تيست_تاسك_تيست_تاسك_استثناء": "later.unittest.test_task.TestTask.exception",
    "لاتير_ونيتيست_تيست_تاسك_تيست_تاسك_نتيجة": "later.unittest.test_task.TestTask.result",
    "لاتير_ونيتيست_تيست_تاسك_تيست_تاسك_واس_ماناجيد": "later.unittest.test_task.TestTask.was_managed",
    "لاتير_ونيتيست_كاس_تاسك_فاكتوري": "later.unittest.case.task_factory",
    "لاتير_ونيتيست_كاس_تيست_كاس": "later.unittest.case.TestCase",
    "لاتير_ونيتيست_كاس_كل_تاسكس": "later.unittest.case.all_tasks",
    "لاتير_ونيتيست_كاس_يجنور_اسينسيو_يرورس": "later.unittest.case.ignoreAsyncioErrors",
    "لاتير_ونيتيست_كاس_يجنور_تاسك_ليكس": "later.unittest.case.ignoreTaskLeaks",
    "لاتير_ونيتيست_موك_اسينك_كونتيكست_ماناجير": "later.unittest.mock.AsyncContextManager",
    "لاتير_يفينت_بي_ديريكتيونال_يفينت": "later.event.BiDirectionalEvent",
    "لاتير_يفينت_بي_ديريكتيونال_يفينت_انتظار": "later.event.BiDirectionalEvent.wait",
    "لاتير_يفينت_بي_ديريكتيونال_يفينت_ضبط": "later.event.BiDirectionalEvent.set",
    "لاتير_يفينت_بي_ديريكتيونال_يفينت_ضبط_نويت": "later.event.BiDirectionalEvent.set_nowait",
    "لاتير_يفينت_بي_ديريكتيونال_يفينت_هل_ضبط": "later.event.BiDirectionalEvent.is_set",
}

LATER_CONSTS = {
    "لاتير_رونير_ALLOW_نيستيد_LOOPS": "later.runner.ALLOW_NESTED_LOOPS",
    "لاتير_رونير_PID": "later.runner.PID",
}

IMPORT_MODULES = ['later', 'later.coroutine', 'later.event', 'later.runner', 'later.task', 'later.unittest.case', 'later.unittest.mock', 'later.unittest.test_task']
IMPORT_CHECK = r"(?<![\w.])(?:later)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LATER_HELP = [
    "# later - مكتبة later للغة APL",
]

_LATER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _later_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LATER_CONSTS:
        return LATER_CONSTS[word]
    if word in LATER_FUNCS:
        return LATER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LATER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LATER_TOKEN.sub(_later_replace, text)
