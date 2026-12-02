"""مولّد تلقائياً — مكتبة pyinstrument لـ APL.

محلل أداء.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyinstrument، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYINSTRUMENT_FUNCS = {
    "بايإنسترومنت_بروسيسورس_اجريجات_ريبيتيد_كالس": "pyinstrument.processors.aggregate_repeated_calls",
    "بايإنسترومنت_بروسيسورس_احذف_أول_بينسترومينت_فراميس_بروسيسور": "pyinstrument.processors.remove_first_pyinstrument_frames_processor",
    "بايإنسترومنت_بروسيسورس_احذف_تراسيباكهيد": "pyinstrument.processors.remove_tracebackhide",
    "بايإنسترومنت_بروسيسورس_احذف_ونيسيساري_سيلف_وقت_نوديس": "pyinstrument.processors.remove_unnecessary_self_time_nodes",
    "بايإنسترومنت_بروسيسورس_احذف_يريليفانت_نوديس": "pyinstrument.processors.remove_irrelevant_nodes",
    "بايإنسترومنت_بروسيسورس_احذف_يمبورتليب": "pyinstrument.processors.remove_importlib",
    "بايإنسترومنت_بروسيسورس_جمّع_ليبراري_فراميس_بروسيسور": "pyinstrument.processors.group_library_frames_processor",
    "بايإنسترومنت_بروسيسورس_ميرج_كونسيكوتيف_سيلف_وقت": "pyinstrument.processors.merge_consecutive_self_time",
    "بايإنسترومنت_بروفيلير_اكتيف_بروفيلير_سيسيون": "pyinstrument.profiler.ActiveProfilerSession",
    "بايإنسترومنت_بروفيلير_بروفيلير": "pyinstrument.profiler.Profiler",
    "بايإنسترومنت_بروفيلير_بروفيلير_إيقاف": "pyinstrument.profiler.Profiler.stop",
    "بايإنسترومنت_بروفيلير_بروفيلير_افتح_ين_بروسير": "pyinstrument.profiler.Profiler.open_in_browser",
    "بايإنسترومنت_بروفيلير_بروفيلير_اكتب_هتمل": "pyinstrument.profiler.Profiler.write_html",
    "بايإنسترومنت_بروفيلير_بروفيلير_اوتبوت": "pyinstrument.profiler.Profiler.output",
    "بايإنسترومنت_بروفيلير_بروفيلير_اوتبوت_نص": "pyinstrument.profiler.Profiler.output_text",
    "بايإنسترومنت_بروفيلير_بروفيلير_اوتبوت_هتمل": "pyinstrument.profiler.Profiler.output_html",
    "بايإنسترومنت_بروفيلير_بروفيلير_بدء": "pyinstrument.profiler.Profiler.start",
    "بايإنسترومنت_بروفيلير_بروفيلير_برينت": "pyinstrument.profiler.Profiler.print",
    "بايإنسترومنت_بروفيلير_بروفيلير_ريسيت": "pyinstrument.profiler.Profiler.reset",
    "بايإنسترومنت_تيبينج_اسيرت_أبداً": "pyinstrument.typing.assert_never",
    "بايإنسترومنت_حمّل_يبيثون_يكستينسيون": "pyinstrument.load_ipython_extension",
    "بايإنسترومنت_رينديريرس_أساس_رينديرير": "pyinstrument.renderers.base.Renderer",
    "بايإنسترومنت_رينديريرس_أساس_رينديرير_ريندير": "pyinstrument.renderers.base.Renderer.render",
    "بايإنسترومنت_رينديريرس_أساس_فرام_رينديرير": "pyinstrument.renderers.base.FrameRenderer",
    "بايإنسترومنت_رينديريرس_أساس_فرام_رينديرير_افتراضي_بروسيسورس": "pyinstrument.renderers.base.FrameRenderer.default_processors",
    "بايإنسترومنت_رينديريرس_أساس_فرام_رينديرير_بريبروسيس": "pyinstrument.renderers.base.FrameRenderer.preprocess",
    "بايإنسترومنت_رينديريرس_أساس_فرام_رينديرير_ريندير": "pyinstrument.renderers.base.FrameRenderer.render",
    "بايإنسترومنت_رينديريرس_بستاتسرينديرير_بستاتس_رينديرير": "pyinstrument.renderers.pstatsrenderer.PstatsRenderer",
    "بايإنسترومنت_رينديريرس_بستاتسرينديرير_بستاتس_رينديرير_افتراضي_بروسيسورس": "pyinstrument.renderers.pstatsrenderer.PstatsRenderer.default_processors",
    "بايإنسترومنت_رينديريرس_بستاتسرينديرير_بستاتس_رينديرير_ريندير": "pyinstrument.renderers.pstatsrenderer.PstatsRenderer.render",
    "بايإنسترومنت_رينديريرس_بستاتسرينديرير_بستاتس_رينديرير_ريندير_فرام": "pyinstrument.renderers.pstatsrenderer.PstatsRenderer.render_frame",
    "بايإنسترومنت_رينديريرس_بستاتسرينديرير_بستاتس_رينديرير_فرام_مفتاح": "pyinstrument.renderers.pstatsrenderer.PstatsRenderer.frame_key",
    "بايإنسترومنت_رينديريرس_جسونرينديرير_JSON_رينديرير": "pyinstrument.renderers.jsonrenderer.JSONRenderer",
    "بايإنسترومنت_رينديريرس_جسونرينديرير_JSON_رينديرير_افتراضي_بروسيسورس": "pyinstrument.renderers.jsonrenderer.JSONRenderer.default_processors",
    "بايإنسترومنت_رينديريرس_جسونرينديرير_JSON_رينديرير_ريندير": "pyinstrument.renderers.jsonrenderer.JSONRenderer.render",
    "بايإنسترومنت_رينديريرس_جسونرينديرير_JSON_رينديرير_ريندير_فرام": "pyinstrument.renderers.jsonrenderer.JSONRenderer.render_frame",
    "بايإنسترومنت_رينديريرس_جسونرينديرير_ينكود_منطقي": "pyinstrument.renderers.jsonrenderer.encode_bool",
    "بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_بروفيل": "pyinstrument.renderers.speedscope.SpeedscopeProfile",
    "بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_رينديرير": "pyinstrument.renderers.speedscope.SpeedscopeRenderer",
    "بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_رينديرير_افتراضي_بروسيسورس": "pyinstrument.renderers.speedscope.SpeedscopeRenderer.default_processors",
    "بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_رينديرير_ريندير": "pyinstrument.renderers.speedscope.SpeedscopeRenderer.render",
    "بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_رينديرير_ريندير_فرام": "pyinstrument.renderers.speedscope.SpeedscopeRenderer.render_frame",
    "بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_فرام": "pyinstrument.renderers.speedscope.SpeedscopeFrame",
    "بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_ملف": "pyinstrument.renderers.speedscope.SpeedscopeFile",
    "بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_يفينت": "pyinstrument.renderers.speedscope.SpeedscopeEvent",
    "بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_يفينت_نوع": "pyinstrument.renderers.speedscope.SpeedscopeEventType",
    "بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_ينكودير": "pyinstrument.renderers.speedscope.SpeedscopeEncoder",
    "بايإنسترومنت_رينديريرس_سبيدسكوب_سبيدسكوب_ينكودير_افتراضي": "pyinstrument.renderers.speedscope.SpeedscopeEncoder.default",
    "بايإنسترومنت_رينديريرس_سيسيون_سيسيون_رينديرير": "pyinstrument.renderers.session.SessionRenderer",
    "بايإنسترومنت_رينديريرس_سيسيون_سيسيون_رينديرير_ريندير": "pyinstrument.renderers.session.SessionRenderer.render",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير": "pyinstrument.renderers.console.ConsoleRenderer",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_افتراضي_بروسيسورس": "pyinstrument.renderers.console.ConsoleRenderer.default_processors",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_جمّع_ديسكريبتيون": "pyinstrument.renderers.console.ConsoleRenderer.group_description",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_ريندير": "pyinstrument.renderers.console.ConsoleRenderer.render",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_ريندير_بريمبل": "pyinstrument.renderers.console.ConsoleRenderer.render_preamble",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_ريندير_فرام": "pyinstrument.renderers.console.ConsoleRenderer.render_frame",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_ريندير_فرام_فلات": "pyinstrument.renderers.console.ConsoleRenderer.render_frame_flat",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_شاولد_ريندير_فرام": "pyinstrument.renderers.console.ConsoleRenderer.should_render_frame",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_شاولد_ريندير_فرام_ين_جمّع": "pyinstrument.renderers.console.ConsoleRenderer.should_render_frame_in_group",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_شاولد_يجنور_جمّع": "pyinstrument.renderers.console.ConsoleRenderer.should_ignore_group",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_فرام_بروبورتيون_من_إجمالي_وقت": "pyinstrument.renderers.console.ConsoleRenderer.frame_proportion_of_total_time",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_فرام_ديسكريبتيون": "pyinstrument.renderers.console.ConsoleRenderer.frame_description",
    "بايإنسترومنت_رينديريرس_كونسول_كونسول_رينديرير_ليبراريس_فور_فراميس": "pyinstrument.renderers.console.ConsoleRenderer.libraries_for_frames",
    "بايإنسترومنت_رينديريرس_هتمل_HTML_رينديرير": "pyinstrument.renderers.html.HTMLRenderer",
    "بايإنسترومنت_رينديريرس_هتمل_HTML_رينديرير_افتح_ين_بروسير": "pyinstrument.renderers.html.HTMLRenderer.open_in_browser",
    "بايإنسترومنت_رينديريرس_هتمل_HTML_رينديرير_ريندير": "pyinstrument.renderers.html.HTMLRenderer.render",
    "بايإنسترومنت_رينديريرس_هتمل_JSON_فور_HTML_رينديرير": "pyinstrument.renderers.html.JSONForHTMLRenderer",
    "بايإنسترومنت_رينديريرس_هتمل_JSON_فور_HTML_رينديرير_افتراضي_بروسيسورس": "pyinstrument.renderers.html.JSONForHTMLRenderer.default_processors",
    "بايإنسترومنت_رينديريرس_هتمل_JSON_فور_HTML_رينديرير_ريندير": "pyinstrument.renderers.html.JSONForHTMLRenderer.render",
    "بايإنسترومنت_ستاك_سامبلير_اسينك_حالة": "pyinstrument.stack_sampler.AsyncState",
    "بايإنسترومنت_ستاك_سامبلير_بويلد_استدعاء_ستاك": "pyinstrument.stack_sampler.build_call_stack",
    "بايإنسترومنت_ستاك_سامبلير_تيمينج_وفيرهيد": "pyinstrument.stack_sampler.timing_overhead",
    "بايإنسترومنت_ستاك_سامبلير_جلب_ستاك_سامبلير": "pyinstrument.stack_sampler.get_stack_sampler",
    "بايإنسترومنت_ستاك_سامبلير_ستاك_سامبلير": "pyinstrument.stack_sampler.StackSampler",
    "بايإنسترومنت_ستاك_سامبلير_ستاك_سامبلير_سوبسكريب": "pyinstrument.stack_sampler.StackSampler.subscribe",
    "بايإنسترومنت_ستاك_سامبلير_ستاك_سامبلير_سوبسكريبير": "pyinstrument.stack_sampler.StackSamplerSubscriber",
    "بايإنسترومنت_ستاك_سامبلير_ستاك_سامبلير_ونسوبسكريب": "pyinstrument.stack_sampler.StackSampler.unsubscribe",
    "بايإنسترومنت_سيسيون_سيسيون": "pyinstrument.session.Session",
    "بايإنسترومنت_سيسيون_سيسيون_إلى_جسون": "pyinstrument.session.Session.to_json",
    "بايإنسترومنت_سيسيون_سيسيون_حمّل": "pyinstrument.session.Session.load",
    "بايإنسترومنت_سيسيون_سيسيون_روت_فرام": "pyinstrument.session.Session.root_frame",
    "بايإنسترومنت_سيسيون_سيسيون_ريسامبل": "pyinstrument.session.Session.resample",
    "بايإنسترومنت_سيسيون_سيسيون_ساف": "pyinstrument.session.Session.save",
    "بايإنسترومنت_سيسيون_سيسيون_شورتين_مسار": "pyinstrument.session.Session.shorten_path",
    "بايإنسترومنت_سيسيون_سيسيون_فروم_جسون": "pyinstrument.session.Session.from_json",
    "بايإنسترومنت_سيسيون_سيسيون_كورينت_سيس_بريفيكسيس": "pyinstrument.session.Session.current_sys_prefixes",
    "بايإنسترومنت_سيسيون_سيسيون_كومبين": "pyinstrument.session.Session.combine",
    "بايإنسترومنت_فرام_فرام": "pyinstrument.frame.Frame",
    "بايإنسترومنت_فرام_فرام_أضف_تشيلد": "pyinstrument.frame.Frame.add_child",
    "بايإنسترومنت_فرام_فرام_أضف_تشيلدرين": "pyinstrument.frame.Frame.add_children",
    "بايإنسترومنت_فرام_فرام_إلى_جسون_نص": "pyinstrument.frame.Frame.to_json_str",
    "بايإنسترومنت_فرام_فرام_احذف_تشيلدرين": "pyinstrument.frame.Frame.remove_children",
    "بايإنسترومنت_فرام_فرام_احذف_فروم_بارينت": "pyinstrument.frame.Frame.remove_from_parent",
    "بايإنسترومنت_فرام_فرام_اويت_وقت": "pyinstrument.frame.Frame.await_time",
    "بايإنسترومنت_فرام_فرام_جديد_سوبكلاس_ويث_فرام_معلومات": "pyinstrument.frame.Frame.new_subclass_with_frame_info",
    "بايإنسترومنت_فرام_فرام_جلب_اتريبوت_قيمة": "pyinstrument.frame.Frame.get_attribute_value",
    "بايإنسترومنت_فرام_فرام_جمّع": "pyinstrument.frame.FrameGroup",
    "بايإنسترومنت_فرام_فرام_جمّع_أضف_فرام": "pyinstrument.frame.FrameGroup.add_frame",
    "بايإنسترومنت_فرام_فرام_جمّع_احذف_فرام": "pyinstrument.frame.FrameGroup.remove_frame",
    "بايإنسترومنت_فرام_فرام_ريكورد_وقت_فروم_فرام_معلومات": "pyinstrument.frame.Frame.record_time_from_frame_info",
    "بايإنسترومنت_فرام_فرام_سيلف_تشيك": "pyinstrument.frame.Frame.self_check",
    "بايإنسترومنت_فرام_فرام_ضبط_كونتيكست": "pyinstrument.frame.Frame.set_context",
    "بايإنسترومنت_فرام_فرام_كود_بوسيتيون_شورت": "pyinstrument.frame.Frame.code_position_short",
    "بايإنسترومنت_فرام_فرام_كونتيكست": "pyinstrument.frame.FrameContext",
    "بايإنسترومنت_فرام_فرام_كونتيكست_شورتين_مسار": "pyinstrument.frame.FrameContext.shorten_path",
    "بايإنسترومنت_فرام_معلومات_بارس_فرام_معلومات": "pyinstrument.frame_info.parse_frame_info",
    "بايإنسترومنت_فرام_معلومات_فرام_معلومات_جلب_يدينتيفير": "pyinstrument.frame_info.frame_info_get_identifier",
    "بايإنسترومنت_فرام_وبس_احذف_فرام_فروم_تري": "pyinstrument.frame_ops.delete_frame_from_tree",
    "بايإنسترومنت_فرام_وبس_احذف_فرام_فروم_جراوبس": "pyinstrument.frame_ops.remove_frame_from_groups",
    "بايإنسترومنت_فرام_وبس_بويلد_فرام_تري": "pyinstrument.frame_ops.build_frame_tree",
    "بايإنسترومنت_فرام_وبس_كومبين_ريبيتيد_تشيلدرين": "pyinstrument.frame_ops.combine_repeated_children",
    "بايإنسترومنت_فرام_وبس_يدينتيفير_دويسنت_طابق_استثناء": "pyinstrument.frame_ops.IdentifierDoesntMatchException",
    "بايإنسترومنت_فيندور_كيباث_ضبط_قيمة_عند_كيباث": "pyinstrument.vendor.keypath.set_value_at_keypath",
    "بايإنسترومنت_فيندور_كيباث_قيمة_عند_كيباث": "pyinstrument.vendor.keypath.value_at_keypath",
    "بايإنسترومنت_فيندور_مزخرف_ألحق": "pyinstrument.vendor.decorator.append",
    "بايإنسترومنت_فيندور_مزخرف_جلب_ينيت": "pyinstrument.vendor.decorator.get_init",
    "بايإنسترومنت_فيندور_مزخرف_ديسباتش_عند": "pyinstrument.vendor.decorator.dispatch_on",
    "بايإنسترومنت_فيندور_مزخرف_ديكورات": "pyinstrument.vendor.decorator.decorate",
    "بايإنسترومنت_فيندور_مزخرف_فونكتيون_ماكير": "pyinstrument.vendor.decorator.FunctionMaker",
    "بايإنسترومنت_فيندور_مزخرف_فونكتيون_ماكير_إنشاء": "pyinstrument.vendor.decorator.FunctionMaker.create",
    "بايإنسترومنت_فيندور_مزخرف_فونكتيون_ماكير_حدّث": "pyinstrument.vendor.decorator.FunctionMaker.update",
    "بايإنسترومنت_فيندور_مزخرف_فونكتيون_ماكير_ماك": "pyinstrument.vendor.decorator.FunctionMaker.make",
    "بايإنسترومنت_فيندور_مزخرف_كونتيكست_ماناجير": "pyinstrument.vendor.decorator.ContextManager",
    "بايإنسترومنت_فيندور_مزخرف_كونتيكستماناجير": "pyinstrument.vendor.decorator.contextmanager",
    "بايإنسترومنت_فيندور_مزخرف_مزخرف": "pyinstrument.vendor.decorator.decorator",
    "بايإنسترومنت_كونتيكست_ماناجير_بروفيل_كونتيكست": "pyinstrument.context_manager.ProfileContext",
    "بايإنسترومنت_كونتيكست_ماناجير_بروفيل_كونتيكست_خيارات": "pyinstrument.context_manager.ProfileContextOptions",
    "بايإنسترومنت_ماجيك_ماجيك_بينسترومينت_ماجيك": "pyinstrument.magic.magic.PyinstrumentMagic",
    "بايإنسترومنت_ماجيك_ماجيك_بينسترومينت_ماجيك_بينسترومينت": "pyinstrument.magic.magic.PyinstrumentMagic.pyinstrument",
    "بايإنسترومنت_ماجيك_ماجيك_بينسترومينت_ماجيك_ريكريت_ترانسفورمير": "pyinstrument.magic.magic.PyinstrumentMagic.recreate_transformer",
    "بايإنسترومنت_ماجيك_ماجيك_بينسترومينت_ماجيك_شغّل_سيل_اسينك": "pyinstrument.magic.magic.PyinstrumentMagic.run_cell_async",
    "بايإنسترومنت_ماجيك_ماجيك_ستريب_يبيثون_فراميس_بروسيسور": "pyinstrument.magic.magic.strip_ipython_frames_processor",
    "بايإنسترومنت_ماجيك_ماجيك_ينتيروبت_سيلينتلي": "pyinstrument.magic.magic.InterruptSilently",
    "بايإنسترومنت_ميدليوار_بروفيلير_ميدليوار": "pyinstrument.middleware.ProfilerMiddleware",
    "بايإنسترومنت_ميدليوار_بروفيلير_ميدليوار_بروسيس_ريسبونس": "pyinstrument.middleware.ProfilerMiddleware.process_response",
    "بايإنسترومنت_ميدليوار_بروفيلير_ميدليوار_بروسيس_ريكويست": "pyinstrument.middleware.ProfilerMiddleware.process_request",
    "بايإنسترومنت_ميدليوار_جلب_رينديرير": "pyinstrument.middleware.get_renderer",
    "بايإنسترومنت_وتيل_ترونكات": "pyinstrument.util.truncate",
    "بايإنسترومنت_وتيل_ديبريكاتيد": "pyinstrument.util.deprecated",
    "بايإنسترومنت_وتيل_ديبريكاتيد_خيار": "pyinstrument.util.deprecated_option",
    "بايإنسترومنت_وتيل_سترتوبول": "pyinstrument.util.strtobool",
    "بايإنسترومنت_وتيل_فورمات_عشري_ويث_سيج_فيجس": "pyinstrument.util.format_float_with_sig_figs",
    "بايإنسترومنت_وتيل_ملف_سوبورتس_كولور": "pyinstrument.util.file_supports_color",
    "بايإنسترومنت_وتيل_ملف_سوبورتس_ونيكود": "pyinstrument.util.file_supports_unicode",
    "بايإنسترومنت_وتيل_ملف_يس_ا_تي": "pyinstrument.util.file_is_a_tty",
    "بايإنسترومنت_وتيل_وبجيكت_ويث_يمبورت_مسار": "pyinstrument.util.object_with_import_path",
    "بايإنسترومنت_وتيل_ونوراب": "pyinstrument.util.unwrap",
}

PYINSTRUMENT_CONSTS = {
    "بايإنسترومنت_بروسيسورس_SELF_TIME_FRAME_يدينتيفير": "pyinstrument.processors.SELF_TIME_FRAME_IDENTIFIER",
    "بايإنسترومنت_بروفيلير_AWAIT_FRAME_يدينتيفير": "pyinstrument.profiler.AWAIT_FRAME_IDENTIFIER",
    "بايإنسترومنت_بروفيلير_OUT_OF_كونتيكست_FRAME_يدينتيفير": "pyinstrument.profiler.OUT_OF_CONTEXT_FRAME_IDENTIFIER",
    "بايإنسترومنت_تيبينج_TYPE_تشيكينج": "pyinstrument.typing.TYPE_CHECKING",
    "بايإنسترومنت_ستاك_سامبلير_يجنور_وفيرهيد_وارنينج": "pyinstrument.stack_sampler.IGNORE_OVERHEAD_WARNING",
    "بايإنسترومنت_سيسيون_اسيرتيون_ميساج": "pyinstrument.session.ASSERTION_MESSAGE",
    "بايإنسترومنت_فرام_AWAIT_FRAME_يدينتيفير": "pyinstrument.frame.AWAIT_FRAME_IDENTIFIER",
    "بايإنسترومنت_فرام_DUMMY_ROOT_FRAME_يدينتيفير": "pyinstrument.frame.DUMMY_ROOT_FRAME_IDENTIFIER",
    "بايإنسترومنت_فرام_OUT_OF_كونتيكست_FRAME_يدينتيفير": "pyinstrument.frame.OUT_OF_CONTEXT_FRAME_IDENTIFIER",
    "بايإنسترومنت_فرام_SELF_TIME_FRAME_يدينتيفير": "pyinstrument.frame.SELF_TIME_FRAME_IDENTIFIER",
    "بايإنسترومنت_فرام_اتريبوت_ماركير_CLASS_NAME": "pyinstrument.frame.ATTRIBUTE_MARKER_CLASS_NAME",
    "بايإنسترومنت_فرام_اتريبوت_ماركير_تراسيباكهيد": "pyinstrument.frame.ATTRIBUTE_MARKER_TRACEBACKHIDE",
    "بايإنسترومنت_فرام_معلومات_اتريبوت_ماركير_CLASS_NAME": "pyinstrument.frame_info.ATTRIBUTE_MARKER_CLASS_NAME",
    "بايإنسترومنت_فرام_معلومات_اتريبوت_ماركير_LINE_رقم": "pyinstrument.frame_info.ATTRIBUTE_MARKER_LINE_NUMBER",
    "بايإنسترومنت_فرام_معلومات_اتريبوت_ماركير_تراسيباكهيد": "pyinstrument.frame_info.ATTRIBUTE_MARKER_TRACEBACKHIDE",
    "بايإنسترومنت_فرام_معلومات_اتريبوتيس_SEP": "pyinstrument.frame_info.ATTRIBUTES_SEP",
    "بايإنسترومنت_فرام_معلومات_يدينتيفير_SEP": "pyinstrument.frame_info.IDENTIFIER_SEP",
    "بايإنسترومنت_فرام_وبس_DUMMY_ROOT_FRAME_يدينتيفير": "pyinstrument.frame_ops.DUMMY_ROOT_FRAME_IDENTIFIER",
    "بايإنسترومنت_فرام_وبس_SELF_TIME_FRAME_يدينتيفير": "pyinstrument.frame_ops.SELF_TIME_FRAME_IDENTIFIER",
    "بايإنسترومنت_وتيل_USER_DATA_DIR": "pyinstrument.util.USER_DATA_DIR",
}

IMPORT_MODULES = ['pyinstrument', 'pyinstrument.context_manager', 'pyinstrument.frame', 'pyinstrument.frame_info', 'pyinstrument.frame_ops', 'pyinstrument.magic.magic', 'pyinstrument.middleware', 'pyinstrument.processors', 'pyinstrument.profiler', 'pyinstrument.renderers.base', 'pyinstrument.renderers.console', 'pyinstrument.renderers.html', 'pyinstrument.renderers.jsonrenderer', 'pyinstrument.renderers.pstatsrenderer', 'pyinstrument.renderers.session', 'pyinstrument.renderers.speedscope', 'pyinstrument.session', 'pyinstrument.stack_sampler', 'pyinstrument.typing', 'pyinstrument.util', 'pyinstrument.vendor.decorator', 'pyinstrument.vendor.keypath']
IMPORT_CHECK = r"(?<![\w.])(?:pyinstrument)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYINSTRUMENT_HELP = [
    "# pyinstrument - محلل أداء",
]

_PYINSTRUMENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyinstrument_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYINSTRUMENT_CONSTS:
        return PYINSTRUMENT_CONSTS[word]
    if word in PYINSTRUMENT_FUNCS:
        return PYINSTRUMENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYINSTRUMENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYINSTRUMENT_TOKEN.sub(_pyinstrument_replace, text)
