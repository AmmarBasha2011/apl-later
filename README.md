# مكتبة later للغة APL

مكتبة later للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `later`.

## التثبيت

```
عمار مكتبة تحميل later
```

أو من داخل مشروعك:

```apl
استورد later
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `later`، فلازم تكون متسطبة:

```
pip install later
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 34، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لاتير_تاسك_اس_تاسك` | `later.task.as_task` | دالة |
| `لاتير_تاسك_اسينك_كالابل` | `later.task.AsyncCallable` | دالة |
| `لاتير_تاسك_تاسك_سينتينيل` | `later.task.TaskSentinel` | دالة |
| `لاتير_تاسك_كانسيل` | `later.task.cancel` | دالة |
| `لاتير_تاسك_هيرد` | `later.task.herd` | دالة |
| `لاتير_تاسك_واتشير` | `later.task.Watcher` | دالة |
| `لاتير_تاسك_واتشير_أضف_بريكسيت_رد_نداء` | `later.task.Watcher.add_preexit_callback` | دالة |
| `لاتير_تاسك_واتشير_إنشاء_تاسك` | `later.task.Watcher.create_task` | دالة |
| `لاتير_تاسك_واتشير_جلب` | `later.task.Watcher.get` | دالة |
| `لاتير_تاسك_واتشير_خطأ` | `later.task.WatcherError` | دالة |
| `لاتير_تاسك_واتشير_كانسيل` | `later.task.Watcher.cancel` | دالة |
| `لاتير_تاسك_واتشير_واتش` | `later.task.Watcher.watch` | دالة |
| `لاتير_تاسك_واتشير_ونواتش` | `later.task.Watcher.unwatch` | دالة |
| `لاتير_رونير_باوس_يكسيستينج_لوب` | `later.runner.pause_existing_loop` | دالة |
| `لاتير_رونير_شغّل_نيستيد` | `later.runner.run_nested` | دالة |
| `لاتير_رونير_كانسيل_كل_تاسكس` | `later.runner.cancel_all_tasks` | دالة |
| `لاتير_كوراوتين_جاثير` | `later.coroutine.gather` | دالة |
| `لاتير_كوراوتين_كوراوتين_تيمير` | `later.coroutine.coroutine_timer` | دالة |
| `لاتير_ونيتيست_تيست_تاسك_تيست_تاسك` | `later.unittest.test_task.TestTask` | دالة |
| `لاتير_ونيتيست_تيست_تاسك_تيست_تاسك_أضف_دون_رد_نداء` | `later.unittest.test_task.TestTask.add_done_callback` | دالة |
| `لاتير_ونيتيست_تيست_تاسك_تيست_تاسك_استثناء` | `later.unittest.test_task.TestTask.exception` | دالة |
| `لاتير_ونيتيست_تيست_تاسك_تيست_تاسك_نتيجة` | `later.unittest.test_task.TestTask.result` | دالة |
| `لاتير_ونيتيست_تيست_تاسك_تيست_تاسك_واس_ماناجيد` | `later.unittest.test_task.TestTask.was_managed` | دالة |
| `لاتير_ونيتيست_كاس_تاسك_فاكتوري` | `later.unittest.case.task_factory` | دالة |
| `لاتير_ونيتيست_كاس_تيست_كاس` | `later.unittest.case.TestCase` | دالة |
| `لاتير_ونيتيست_كاس_كل_تاسكس` | `later.unittest.case.all_tasks` | دالة |
| `لاتير_ونيتيست_كاس_يجنور_اسينسيو_يرورس` | `later.unittest.case.ignoreAsyncioErrors` | دالة |
| `لاتير_ونيتيست_كاس_يجنور_تاسك_ليكس` | `later.unittest.case.ignoreTaskLeaks` | دالة |
| `لاتير_ونيتيست_موك_اسينك_كونتيكست_ماناجير` | `later.unittest.mock.AsyncContextManager` | دالة |
| `لاتير_يفينت_بي_ديريكتيونال_يفينت` | `later.event.BiDirectionalEvent` | دالة |
| `لاتير_يفينت_بي_ديريكتيونال_يفينت_انتظار` | `later.event.BiDirectionalEvent.wait` | دالة |
| `لاتير_يفينت_بي_ديريكتيونال_يفينت_ضبط` | `later.event.BiDirectionalEvent.set` | دالة |
| `لاتير_يفينت_بي_ديريكتيونال_يفينت_ضبط_نويت` | `later.event.BiDirectionalEvent.set_nowait` | دالة |
| `لاتير_يفينت_بي_ديريكتيونال_يفينت_هل_ضبط` | `later.event.BiDirectionalEvent.is_set` | دالة |
| `لاتير_رونير_ALLOW_نيستيد_LOOPS` | `later.runner.ALLOW_NESTED_LOOPS` | ثابت |
| `لاتير_رونير_PID` | `later.runner.PID` | ثابت |
