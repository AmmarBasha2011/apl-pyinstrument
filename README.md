# مكتبة pyinstrument للغة APL

محلل أداء. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyinstrument`.

## التثبيت

```
عمار مكتبة تحميل pyinstrument
```

أو من داخل مشروعك:

```apl
استورد pyinstrument
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyinstrument`، فلازم تكون متسطبة:

```
pip install pyinstrument
```

## الكلمات اللي بتضيفها

**167 عنصراً عربياً** (الدوال: 147، الثوابت: 20).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بايإنسترومنت_بروسيسورس_اجريجات_ريبيتيد_كالس` | `pyinstrument.processors.aggregate_repeated_calls` | دالة |
| `بايإنسترومنت_بروسيسورس_احذف_أول_بينسترومينت_فراميس_بروسيسور` | `pyinstrument.processors.remove_first_pyinstrument_frames_processor` | دالة |
| `بايإنسترومنت_بروسيسورس_احذف_تراسيباكهيد` | `pyinstrument.processors.remove_tracebackhide` | دالة |
| `بايإنسترومنت_بروسيسورس_احذف_ونيسيساري_سيلف_وقت_نوديس` | `pyinstrument.processors.remove_unnecessary_self_time_nodes` | دالة |
| `بايإنسترومنت_بروسيسورس_احذف_يريليفانت_نوديس` | `pyinstrument.processors.remove_irrelevant_nodes` | دالة |
| `بايإنسترومنت_بروسيسورس_احذف_يمبورتليب` | `pyinstrument.processors.remove_importlib` | دالة |
| `بايإنسترومنت_بروسيسورس_جمّع_ليبراري_فراميس_بروسيسور` | `pyinstrument.processors.group_library_frames_processor` | دالة |
| `بايإنسترومنت_بروسيسورس_ميرج_كونسيكوتيف_سيلف_وقت` | `pyinstrument.processors.merge_consecutive_self_time` | دالة |
| `بايإنسترومنت_بروفيلير_اكتيف_بروفيلير_سيسيون` | `pyinstrument.profiler.ActiveProfilerSession` | دالة |
| `بايإنسترومنت_بروفيلير_بروفيلير` | `pyinstrument.profiler.Profiler` | دالة |
| `بايإنسترومنت_بروفيلير_بروفيلير_إيقاف` | `pyinstrument.profiler.Profiler.stop` | دالة |
| `بايإنسترومنت_بروفيلير_بروفيلير_افتح_ين_بروسير` | `pyinstrument.profiler.Profiler.open_in_browser` | دالة |
| `بايإنسترومنت_بروفيلير_بروفيلير_اكتب_هتمل` | `pyinstrument.profiler.Profiler.write_html` | دالة |
| `بايإنسترومنت_بروفيلير_بروفيلير_اوتبوت` | `pyinstrument.profiler.Profiler.output` | دالة |
| `بايإنسترومنت_بروفيلير_بروفيلير_اوتبوت_نص` | `pyinstrument.profiler.Profiler.output_text` | دالة |
| `بايإنسترومنت_بروفيلير_بروفيلير_اوتبوت_هتمل` | `pyinstrument.profiler.Profiler.output_html` | دالة |
| `بايإنسترومنت_بروفيلير_بروفيلير_بدء` | `pyinstrument.profiler.Profiler.start` | دالة |
| `بايإنسترومنت_بروفيلير_بروفيلير_برينت` | `pyinstrument.profiler.Profiler.print` | دالة |
| `بايإنسترومنت_بروفيلير_بروفيلير_ريسيت` | `pyinstrument.profiler.Profiler.reset` | دالة |
| `بايإنسترومنت_تيبينج_اسيرت_أبداً` | `pyinstrument.typing.assert_never` | دالة |
| `بايإنسترومنت_حمّل_يبيثون_يكستينسيون` | `pyinstrument.load_ipython_extension` | دالة |
| `بايإنسترومنت_رينديريرس_أساس_رينديرير` | `pyinstrument.renderers.base.Renderer` | دالة |
| `بايإنسترومنت_رينديريرس_أساس_رينديرير_ريندير` | `pyinstrument.renderers.base.Renderer.render` | دالة |
| `بايإنسترومنت_رينديريرس_أساس_فرام_رينديرير` | `pyinstrument.renderers.base.FrameRenderer` | دالة |
| `بايإنسترومنت_رينديريرس_أساس_فرام_رينديرير_افتراضي_بروسيسورس` | `pyinstrument.renderers.base.FrameRenderer.default_processors` | دالة |
| `بايإنسترومنت_رينديريرس_أساس_فرام_رينديرير_بريبروسيس` | `pyinstrument.renderers.base.FrameRenderer.preprocess` | دالة |
| `بايإنسترومنت_رينديريرس_أساس_فرام_رينديرير_ريندير` | `pyinstrument.renderers.base.FrameRenderer.render` | دالة |
| `بايإنسترومنت_رينديريرس_بستاتسرينديرير_بستاتس_رينديرير` | `pyinstrument.renderers.pstatsrenderer.PstatsRenderer` | دالة |
| `بايإنسترومنت_رينديريرس_بستاتسرينديرير_بستاتس_رينديرير_افتراضي_بروسيسورس` | `pyinstrument.renderers.pstatsrenderer.PstatsRenderer.default_processors` | دالة |
| `بايإنسترومنت_رينديريرس_بستاتسرينديرير_بستاتس_رينديرير_ريندير` | `pyinstrument.renderers.pstatsrenderer.PstatsRenderer.render` | دالة |
| `بايإنسترومنت_رينديريرس_بستاتسرينديرير_بستاتس_رينديرير_ريندير_فرام` | `pyinstrument.renderers.pstatsrenderer.PstatsRenderer.render_frame` | دالة |
| `بايإنسترومنت_رينديريرس_بستاتسرينديرير_بستاتس_رينديرير_فرام_مفتاح` | `pyinstrument.renderers.pstatsrenderer.PstatsRenderer.frame_key` | دالة |
| `بايإنسترومنت_رينديريرس_جسونرينديرير_JSON_رينديرير` | `pyinstrument.renderers.jsonrenderer.JSONRenderer` | دالة |
| `بايإنسترومنت_رينديريرس_جسونرينديرير_JSON_رينديرير_افتراضي_بروسيسورس` | `pyinstrument.renderers.jsonrenderer.JSONRenderer.default_processors` | دالة |
| `بايإنسترومنت_رينديريرس_جسونرينديرير_JSON_رينديرير_ريندير` | `pyinstrument.renderers.jsonrenderer.JSONRenderer.render` | دالة |
| `بايإنسترومنت_رينديريرس_جسونرينديرير_JSON_رينديرير_ريندير_فرام` | `pyinstrument.renderers.jsonrenderer.JSONRenderer.render_frame` | دالة |
| `بايإنسترومنت_رينديريرس_جسونرينديرير_ينكود_منطقي` | `pyinstrument.renderers.jsonrenderer.encode_bool` | دالة |
| `بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_بروفيل` | `pyinstrument.renderers.speedscope.SpeedscopeProfile` | دالة |
| `بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_رينديرير` | `pyinstrument.renderers.speedscope.SpeedscopeRenderer` | دالة |
| `بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_رينديرير_افتراضي_بروسيسورس` | `pyinstrument.renderers.speedscope.SpeedscopeRenderer.default_processors` | دالة |
| `بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_رينديرير_ريندير` | `pyinstrument.renderers.speedscope.SpeedscopeRenderer.render` | دالة |
| `بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_رينديرير_ريندير_فرام` | `pyinstrument.renderers.speedscope.SpeedscopeRenderer.render_frame` | دالة |
| `بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_فرام` | `pyinstrument.renderers.speedscope.SpeedscopeFrame` | دالة |
| `بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_ملف` | `pyinstrument.renderers.speedscope.SpeedscopeFile` | دالة |
| `بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_يفينت` | `pyinstrument.renderers.speedscope.SpeedscopeEvent` | دالة |
| `بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_يفينت_نوع` | `pyinstrument.renderers.speedscope.SpeedscopeEventType` | دالة |
| `بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_ينكودير` | `pyinstrument.renderers.speedscope.SpeedscopeEncoder` | دالة |
| `بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_ينكودير_افتراضي` | `pyinstrument.renderers.speedscope.SpeedscopeEncoder.default` | دالة |
| `بايإنسترومنت_رينديريرس_سيسيون_سيسيون_رينديرير` | `pyinstrument.renderers.session.SessionRenderer` | دالة |
| `بايإنسترومنت_رينديريرس_سيسيون_سيسيون_رينديرير_ريندير` | `pyinstrument.renderers.session.SessionRenderer.render` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير` | `pyinstrument.renderers.console.ConsoleRenderer` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_افتراضي_بروسيسورس` | `pyinstrument.renderers.console.ConsoleRenderer.default_processors` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_جمّع_ديسكريبتيون` | `pyinstrument.renderers.console.ConsoleRenderer.group_description` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_ريندير` | `pyinstrument.renderers.console.ConsoleRenderer.render` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_ريندير_بريمبل` | `pyinstrument.renderers.console.ConsoleRenderer.render_preamble` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_ريندير_فرام` | `pyinstrument.renderers.console.ConsoleRenderer.render_frame` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_ريندير_فرام_فلات` | `pyinstrument.renderers.console.ConsoleRenderer.render_frame_flat` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_شاولد_ريندير_فرام` | `pyinstrument.renderers.console.ConsoleRenderer.should_render_frame` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_شاولد_ريندير_فرام_ين_جمّع` | `pyinstrument.renderers.console.ConsoleRenderer.should_render_frame_in_group` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_شاولد_يجنور_جمّع` | `pyinstrument.renderers.console.ConsoleRenderer.should_ignore_group` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_فرام_بروبورتيون_من_إجمالي_وقت` | `pyinstrument.renderers.console.ConsoleRenderer.frame_proportion_of_total_time` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_فرام_ديسكريبتيون` | `pyinstrument.renderers.console.ConsoleRenderer.frame_description` | دالة |
| `بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_ليبراريس_فور_فراميس` | `pyinstrument.renderers.console.ConsoleRenderer.libraries_for_frames` | دالة |
| `بايإنسترومنت_رينديريرس_هتمل_HTML_رينديرير` | `pyinstrument.renderers.html.HTMLRenderer` | دالة |
| `بايإنسترومنت_رينديريرس_هتمل_HTML_رينديرير_افتح_ين_بروسير` | `pyinstrument.renderers.html.HTMLRenderer.open_in_browser` | دالة |
| `بايإنسترومنت_رينديريرس_هتمل_HTML_رينديرير_ريندير` | `pyinstrument.renderers.html.HTMLRenderer.render` | دالة |
| `بايإنسترومنت_رينديريرس_هتمل_JSON_فور_HTML_رينديرير` | `pyinstrument.renderers.html.JSONForHTMLRenderer` | دالة |
| `بايإنسترومنت_رينديريرس_هتمل_JSON_فور_HTML_رينديرير_افتراضي_بروسيسورس` | `pyinstrument.renderers.html.JSONForHTMLRenderer.default_processors` | دالة |
| `بايإنسترومنت_رينديريرس_هتمل_JSON_فور_HTML_رينديرير_ريندير` | `pyinstrument.renderers.html.JSONForHTMLRenderer.render` | دالة |
| `بايإنسترومنت_ستاك_سامبلير_اسينك_حالة` | `pyinstrument.stack_sampler.AsyncState` | دالة |
| `بايإنسترومنت_ستاك_سامبلير_بويلد_استدعاء_ستاك` | `pyinstrument.stack_sampler.build_call_stack` | دالة |
| `بايإنسترومنت_ستاك_سامبلير_تيمينج_وفيرهيد` | `pyinstrument.stack_sampler.timing_overhead` | دالة |
| `بايإنسترومنت_ستاك_سامبلير_جلب_ستاك_سامبلير` | `pyinstrument.stack_sampler.get_stack_sampler` | دالة |
| `بايإنسترومنت_ستاك_سامبلير_ستاك_سامبلير` | `pyinstrument.stack_sampler.StackSampler` | دالة |
| `بايإنسترومنت_ستاك_سامبلير_ستاك_سامبلير_سوبسكريب` | `pyinstrument.stack_sampler.StackSampler.subscribe` | دالة |
| `بايإنسترومنت_ستاك_سامبلير_ستاك_سامبلير_سوبسكريبير` | `pyinstrument.stack_sampler.StackSamplerSubscriber` | دالة |
| `بايإنسترومنت_ستاك_سامبلير_ستاك_سامبلير_ونسوبسكريب` | `pyinstrument.stack_sampler.StackSampler.unsubscribe` | دالة |
| `بايإنسترومنت_سيسيون_سيسيون` | `pyinstrument.session.Session` | دالة |
| `بايإنسترومنت_سيسيون_سيسيون_إلى_جسون` | `pyinstrument.session.Session.to_json` | دالة |
| `بايإنسترومنت_سيسيون_سيسيون_حمّل` | `pyinstrument.session.Session.load` | دالة |
| `بايإنسترومنت_سيسيون_سيسيون_روت_فرام` | `pyinstrument.session.Session.root_frame` | دالة |
| `بايإنسترومنت_سيسيون_سيسيون_ريسامبل` | `pyinstrument.session.Session.resample` | دالة |
| `بايإنسترومنت_سيسيون_سيسيون_ساف` | `pyinstrument.session.Session.save` | دالة |
| `بايإنسترومنت_سيسيون_سيسيون_شورتين_مسار` | `pyinstrument.session.Session.shorten_path` | دالة |
| `بايإنسترومنت_سيسيون_سيسيون_فروم_جسون` | `pyinstrument.session.Session.from_json` | دالة |
| `بايإنسترومنت_سيسيون_سيسيون_كورينت_سيس_بريفيكسيس` | `pyinstrument.session.Session.current_sys_prefixes` | دالة |
| `بايإنسترومنت_سيسيون_سيسيون_كومبين` | `pyinstrument.session.Session.combine` | دالة |
| `بايإنسترومنت_فرام_فرام` | `pyinstrument.frame.Frame` | دالة |
| `بايإنسترومنت_فرام_فرام_أضف_تشيلد` | `pyinstrument.frame.Frame.add_child` | دالة |
| `بايإنسترومنت_فرام_فرام_أضف_تشيلدرين` | `pyinstrument.frame.Frame.add_children` | دالة |
| `بايإنسترومنت_فرام_فرام_إلى_جسون_نص` | `pyinstrument.frame.Frame.to_json_str` | دالة |
| `بايإنسترومنت_فرام_فرام_احذف_تشيلدرين` | `pyinstrument.frame.Frame.remove_children` | دالة |
| `بايإنسترومنت_فرام_فرام_احذف_فروم_بارينت` | `pyinstrument.frame.Frame.remove_from_parent` | دالة |
| `بايإنسترومنت_فرام_فرام_اويت_وقت` | `pyinstrument.frame.Frame.await_time` | دالة |
| `بايإنسترومنت_فرام_فرام_جديد_سوبكلاس_ويث_فرام_معلومات` | `pyinstrument.frame.Frame.new_subclass_with_frame_info` | دالة |
| `بايإنسترومنت_فرام_فرام_جلب_اتريبوت_قيمة` | `pyinstrument.frame.Frame.get_attribute_value` | دالة |
| `بايإنسترومنت_فرام_فرام_جمّع` | `pyinstrument.frame.FrameGroup` | دالة |
| `بايإنسترومنت_فرام_فرام_جمّع_أضف_فرام` | `pyinstrument.frame.FrameGroup.add_frame` | دالة |
| `بايإنسترومنت_فرام_فرام_جمّع_احذف_فرام` | `pyinstrument.frame.FrameGroup.remove_frame` | دالة |
| `بايإنسترومنت_فرام_فرام_ريكورد_وقت_فروم_فرام_معلومات` | `pyinstrument.frame.Frame.record_time_from_frame_info` | دالة |
| `بايإنسترومنت_فرام_فرام_سيلف_تشيك` | `pyinstrument.frame.Frame.self_check` | دالة |
| `بايإنسترومنت_فرام_فرام_ضبط_كونتيكست` | `pyinstrument.frame.Frame.set_context` | دالة |
| `بايإنسترومنت_فرام_فرام_كود_بوسيتيون_شورت` | `pyinstrument.frame.Frame.code_position_short` | دالة |
| `بايإنسترومنت_فرام_فرام_كونتيكست` | `pyinstrument.frame.FrameContext` | دالة |
| `بايإنسترومنت_فرام_فرام_كونتيكست_شورتين_مسار` | `pyinstrument.frame.FrameContext.shorten_path` | دالة |
| `بايإنسترومنت_فرام_معلومات_بارس_فرام_معلومات` | `pyinstrument.frame_info.parse_frame_info` | دالة |
| `بايإنسترومنت_فرام_معلومات_فرام_معلومات_جلب_يدينتيفير` | `pyinstrument.frame_info.frame_info_get_identifier` | دالة |
| `بايإنسترومنت_فرام_وبس_احذف_فرام_فروم_تري` | `pyinstrument.frame_ops.delete_frame_from_tree` | دالة |
| `بايإنسترومنت_فرام_وبس_احذف_فرام_فروم_جراوبس` | `pyinstrument.frame_ops.remove_frame_from_groups` | دالة |
| `بايإنسترومنت_فرام_وبس_بويلد_فرام_تري` | `pyinstrument.frame_ops.build_frame_tree` | دالة |
| `بايإنسترومنت_فرام_وبس_كومبين_ريبيتيد_تشيلدرين` | `pyinstrument.frame_ops.combine_repeated_children` | دالة |
| `بايإنسترومنت_فرام_وبس_يدينتيفير_دويسنت_طابق_استثناء` | `pyinstrument.frame_ops.IdentifierDoesntMatchException` | دالة |
| `بايإنسترومنت_فيندور_كيباث_ضبط_قيمة_عند_كيباث` | `pyinstrument.vendor.keypath.set_value_at_keypath` | دالة |
| `بايإنسترومنت_فيندور_كيباث_قيمة_عند_كيباث` | `pyinstrument.vendor.keypath.value_at_keypath` | دالة |
| `بايإنسترومنت_فيندور_مزخرف_ألحق` | `pyinstrument.vendor.decorator.append` | دالة |
| `بايإنسترومنت_فيندور_مزخرف_جلب_ينيت` | `pyinstrument.vendor.decorator.get_init` | دالة |
| `بايإنسترومنت_فيندور_مزخرف_ديسباتش_عند` | `pyinstrument.vendor.decorator.dispatch_on` | دالة |
| `بايإنسترومنت_فيندور_مزخرف_ديكورات` | `pyinstrument.vendor.decorator.decorate` | دالة |
| `بايإنسترومنت_فيندور_مزخرف_فونكتيون_ماكير` | `pyinstrument.vendor.decorator.FunctionMaker` | دالة |
| `بايإنسترومنت_فيندور_مزخرف_فونكتيون_ماكير_إنشاء` | `pyinstrument.vendor.decorator.FunctionMaker.create` | دالة |
| `بايإنسترومنت_فيندور_مزخرف_فونكتيون_ماكير_حدّث` | `pyinstrument.vendor.decorator.FunctionMaker.update` | دالة |
| `بايإنسترومنت_فيندور_مزخرف_فونكتيون_ماكير_ماك` | `pyinstrument.vendor.decorator.FunctionMaker.make` | دالة |
| `بايإنسترومنت_فيندور_مزخرف_كونتيكست_ماناجير` | `pyinstrument.vendor.decorator.ContextManager` | دالة |
| `بايإنسترومنت_فيندور_مزخرف_كونتيكستماناجير` | `pyinstrument.vendor.decorator.contextmanager` | دالة |
| `بايإنسترومنت_فيندور_مزخرف_مزخرف` | `pyinstrument.vendor.decorator.decorator` | دالة |
| `بايإنسترومنت_كونتيكست_ماناجير_بروفيل_كونتيكست` | `pyinstrument.context_manager.ProfileContext` | دالة |
| `بايإنسترومنت_كونتيكست_ماناجير_بروفيل_كونتيكست_خيارات` | `pyinstrument.context_manager.ProfileContextOptions` | دالة |
| `بايإنسترومنت_ماجيك_ماجيك_بينسترومينت_ماجيك` | `pyinstrument.magic.magic.PyinstrumentMagic` | دالة |
| `بايإنسترومنت_ماجيك_ماجيك_بينسترومينت_ماجيك_بينسترومينت` | `pyinstrument.magic.magic.PyinstrumentMagic.pyinstrument` | دالة |
| `بايإنسترومنت_ماجيك_ماجيك_بينسترومينت_ماجيك_ريكريت_ترانسفورمير` | `pyinstrument.magic.magic.PyinstrumentMagic.recreate_transformer` | دالة |
| `بايإنسترومنت_ماجيك_ماجيك_بينسترومينت_ماجيك_شغّل_سيل_اسينك` | `pyinstrument.magic.magic.PyinstrumentMagic.run_cell_async` | دالة |
| `بايإنسترومنت_ماجيك_ماجيك_ستريب_يبيثون_فراميس_بروسيسور` | `pyinstrument.magic.magic.strip_ipython_frames_processor` | دالة |
| `بايإنسترومنت_ماجيك_ماجيك_ينتيروبت_سيلينتلي` | `pyinstrument.magic.magic.InterruptSilently` | دالة |
| `بايإنسترومنت_ميدليوار_بروفيلير_ميدليوار` | `pyinstrument.middleware.ProfilerMiddleware` | دالة |
| `بايإنسترومنت_ميدليوار_بروفيلير_ميدليوار_بروسيس_ريسبونس` | `pyinstrument.middleware.ProfilerMiddleware.process_response` | دالة |
| `بايإنسترومنت_ميدليوار_بروفيلير_ميدليوار_بروسيس_ريكويست` | `pyinstrument.middleware.ProfilerMiddleware.process_request` | دالة |
| `بايإنسترومنت_ميدليوار_جلب_رينديرير` | `pyinstrument.middleware.get_renderer` | دالة |
| `بايإنسترومنت_وتيل_ترونكات` | `pyinstrument.util.truncate` | دالة |
| `بايإنسترومنت_وتيل_ديبريكاتيد` | `pyinstrument.util.deprecated` | دالة |
| `بايإنسترومنت_وتيل_ديبريكاتيد_خيار` | `pyinstrument.util.deprecated_option` | دالة |
| `بايإنسترومنت_وتيل_سترتوبول` | `pyinstrument.util.strtobool` | دالة |
| `بايإنسترومنت_وتيل_فورمات_عشري_ويث_سيج_فيجس` | `pyinstrument.util.format_float_with_sig_figs` | دالة |
| `بايإنسترومنت_وتيل_ملف_سوبورتس_كولور` | `pyinstrument.util.file_supports_color` | دالة |
| `بايإنسترومنت_وتيل_ملف_سوبورتس_ونيكود` | `pyinstrument.util.file_supports_unicode` | دالة |
| `بايإنسترومنت_وتيل_ملف_يس_ا_تي` | `pyinstrument.util.file_is_a_tty` | دالة |
| `بايإنسترومنت_وتيل_وبجيكت_ويث_يمبورت_مسار` | `pyinstrument.util.object_with_import_path` | دالة |
| `بايإنسترومنت_وتيل_ونوراب` | `pyinstrument.util.unwrap` | دالة |
| `بايإنسترومنت_بروسيسورس_SELF_TIME_FRAME_يدينتيفير` | `pyinstrument.processors.SELF_TIME_FRAME_IDENTIFIER` | ثابت |
| `بايإنسترومنت_بروفيلير_AWAIT_FRAME_يدينتيفير` | `pyinstrument.profiler.AWAIT_FRAME_IDENTIFIER` | ثابت |
| `بايإنسترومنت_بروفيلير_OUT_OF_كونتيكست_FRAME_يدينتيفير` | `pyinstrument.profiler.OUT_OF_CONTEXT_FRAME_IDENTIFIER` | ثابت |
| `بايإنسترومنت_تيبينج_TYPE_تشيكينج` | `pyinstrument.typing.TYPE_CHECKING` | ثابت |
| `بايإنسترومنت_ستاك_سامبلير_يجنور_وفيرهيد_وارنينج` | `pyinstrument.stack_sampler.IGNORE_OVERHEAD_WARNING` | ثابت |
| `بايإنسترومنت_سيسيون_اسيرتيون_ميساج` | `pyinstrument.session.ASSERTION_MESSAGE` | ثابت |
| `بايإنسترومنت_فرام_AWAIT_FRAME_يدينتيفير` | `pyinstrument.frame.AWAIT_FRAME_IDENTIFIER` | ثابت |
| `بايإنسترومنت_فرام_DUMMY_ROOT_FRAME_يدينتيفير` | `pyinstrument.frame.DUMMY_ROOT_FRAME_IDENTIFIER` | ثابت |
| `بايإنسترومنت_فرام_OUT_OF_كونتيكست_FRAME_يدينتيفير` | `pyinstrument.frame.OUT_OF_CONTEXT_FRAME_IDENTIFIER` | ثابت |
| `بايإنسترومنت_فرام_SELF_TIME_FRAME_يدينتيفير` | `pyinstrument.frame.SELF_TIME_FRAME_IDENTIFIER` | ثابت |
| `بايإنسترومنت_فرام_اتريبوت_ماركير_CLASS_NAME` | `pyinstrument.frame.ATTRIBUTE_MARKER_CLASS_NAME` | ثابت |
| `بايإنسترومنت_فرام_اتريبوت_ماركير_تراسيباكهيد` | `pyinstrument.frame.ATTRIBUTE_MARKER_TRACEBACKHIDE` | ثابت |
| `بايإنسترومنت_فرام_معلومات_اتريبوت_ماركير_CLASS_NAME` | `pyinstrument.frame_info.ATTRIBUTE_MARKER_CLASS_NAME` | ثابت |
| `بايإنسترومنت_فرام_معلومات_اتريبوت_ماركير_LINE_رقم` | `pyinstrument.frame_info.ATTRIBUTE_MARKER_LINE_NUMBER` | ثابت |
| `بايإنسترومنت_فرام_معلومات_اتريبوت_ماركير_تراسيباكهيد` | `pyinstrument.frame_info.ATTRIBUTE_MARKER_TRACEBACKHIDE` | ثابت |
| `بايإنسترومنت_فرام_معلومات_اتريبوتيس_SEP` | `pyinstrument.frame_info.ATTRIBUTES_SEP` | ثابت |
| `بايإنسترومنت_فرام_معلومات_يدينتيفير_SEP` | `pyinstrument.frame_info.IDENTIFIER_SEP` | ثابت |
| `بايإنسترومنت_فرام_وبس_DUMMY_ROOT_FRAME_يدينتيفير` | `pyinstrument.frame_ops.DUMMY_ROOT_FRAME_IDENTIFIER` | ثابت |
| `بايإنسترومنت_فرام_وبس_SELF_TIME_FRAME_يدينتيفير` | `pyinstrument.frame_ops.SELF_TIME_FRAME_IDENTIFIER` | ثابت |
| `بايإنسترومنت_وتيل_USER_DATA_DIR` | `pyinstrument.util.USER_DATA_DIR` | ثابت |
