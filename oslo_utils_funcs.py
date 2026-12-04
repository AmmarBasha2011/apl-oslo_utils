"""مولّد تلقائياً — مكتبة oslo_utils لـ APL.

مكتبة oslo_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_UTILS_FUNCS = {
    "وسلو_وتيلس_تيميوتيلس_إيقاف_واتش": "oslo_utils.timeutils.StopWatch",
    "وسلو_وتيلس_تيميوتيلس_إيقاف_واتش_إيقاف": "oslo_utils.timeutils.StopWatch.stop",
    "وسلو_وتيلس_تيميوتيلس_إيقاف_واتش_بدء": "oslo_utils.timeutils.StopWatch.start",
    "وسلو_وتيلس_تيميوتيلس_إيقاف_واتش_ريستارت": "oslo_utils.timeutils.StopWatch.restart",
    "وسلو_وتيلس_تيميوتيلس_إيقاف_واتش_ريسوم": "oslo_utils.timeutils.StopWatch.resume",
    "وسلو_وتيلس_تيميوتيلس_إيقاف_واتش_قسّم": "oslo_utils.timeutils.StopWatch.split",
    "وسلو_وتيلس_تيميوتيلس_إيقاف_واتش_ليفتوفير": "oslo_utils.timeutils.StopWatch.leftover",
    "وسلو_وتيلس_تيميوتيلس_إيقاف_واتش_منتهي": "oslo_utils.timeutils.StopWatch.expired",
    "وسلو_وتيلس_تيميوتيلس_إيقاف_واتش_منقضي": "oslo_utils.timeutils.StopWatch.elapsed",
    "وسلو_وتيلس_تيميوتيلس_إيقاف_واتش_يملك_ستارتيد": "oslo_utils.timeutils.StopWatch.has_started",
    "وسلو_وتيلس_تيميوتيلس_إيقاف_واتش_يملك_ستوبيد": "oslo_utils.timeutils.StopWatch.has_stopped",
    "وسلو_وتيلس_تيميوتيلس_ادفانك_وقت_ثوانٍ": "oslo_utils.timeutils.advance_time_seconds",
    "وسلو_وتيلس_تيميوتيلس_ادفانك_وقت_فرق": "oslo_utils.timeutils.advance_time_delta",
    "وسلو_وتيلس_تيميوتيلس_امسح_وقت_وفيريد": "oslo_utils.timeutils.clear_time_override",
    "وسلو_وتيلس_تيميوتيلس_بارس_سترتيم": "oslo_utils.timeutils.parse_strtime",
    "وسلو_وتيلس_تيميوتيلس_بارس_يسوتيم": "oslo_utils.timeutils.parse_isotime",
    "وسلو_وتيلس_تيميوتيلس_ضبط_وقت_وفيريد": "oslo_utils.timeutils.set_time_override",
    "وسلو_وتيلس_تيميوتيلس_فرق_ثوانٍ": "oslo_utils.timeutils.delta_seconds",
    "وسلو_وتيلس_تيميوتيلس_قسّم": "oslo_utils.timeutils.Split",
    "وسلو_وتيلس_تيميوتيلس_مارشال_نو": "oslo_utils.timeutils.marshall_now",
    "وسلو_وتيلس_تيميوتيلس_نورماليز_وقت": "oslo_utils.timeutils.normalize_time",
    "وسلو_وتيلس_تيميوتيلس_هل_سون": "oslo_utils.timeutils.is_soon",
    "وسلو_وتيلس_تيميوتيلس_هل_نيوير_ثان": "oslo_utils.timeutils.is_newer_than",
    "وسلو_وتيلس_تيميوتيلس_هل_ولدير_ثان": "oslo_utils.timeutils.is_older_than",
    "وسلو_وتيلس_تيميوتيلس_وتكنو": "oslo_utils.timeutils.utcnow",
    "وسلو_وتيلس_تيميوتيلس_وتكنو_تس": "oslo_utils.timeutils.utcnow_ts",
    "وسلو_وتيلس_تيميوتيلس_وقت_يت": "oslo_utils.timeutils.time_it",
    "وسلو_وتيلس_تيميوتيلس_ونمارشال_وقت": "oslo_utils.timeutils.unmarshall_time",
    "وسلو_وتيلس_ديكتوتيلس_سطّح_قاموس_إلى_كيبيرس": "oslo_utils.dictutils.flatten_dict_to_keypairs",
    "وسلو_وتيلس_ريفليكتيون_اكسيبتس_كوارجس": "oslo_utils.reflection.accepts_kwargs",
    "وسلو_وتيلس_ريفليكتيون_جلب_كالابل_ارجس": "oslo_utils.reflection.get_callable_args",
    "وسلو_وتيلس_ريفليكتيون_جلب_كالابل_اسم": "oslo_utils.reflection.get_callable_name",
    "وسلو_وتيلس_ريفليكتيون_جلب_كل_كلاس_ناميس": "oslo_utils.reflection.get_all_class_names",
    "وسلو_وتيلس_ريفليكتيون_جلب_كلاس_اسم": "oslo_utils.reflection.get_class_name",
    "وسلو_وتيلس_ريفليكتيون_جلب_ميثود_سيلف": "oslo_utils.reflection.get_method_self",
    "وسلو_وتيلس_ريفليكتيون_جلب_ميمبير_ناميس": "oslo_utils.reflection.get_member_names",
    "وسلو_وتيلس_ريفليكتيون_جلب_ميمبيرس": "oslo_utils.reflection.get_members",
    "وسلو_وتيلس_ريفليكتيون_هل_باوند_ميثود": "oslo_utils.reflection.is_bound_method",
    "وسلو_وتيلس_ريفليكتيون_هل_سام_رد_نداء": "oslo_utils.reflection.is_same_callback",
    "وسلو_وتيلس_ريفليكتيون_هل_سوبكلاس": "oslo_utils.reflection.is_subclass",
    "وسلو_وتيلس_سبيكس_ماتشير_طابق": "oslo_utils.specs_matcher.match",
    "وسلو_وتيلس_سبيكس_ماتشير_ماك_جرامار": "oslo_utils.specs_matcher.make_grammar",
    "وسلو_وتيلس_ستروتيلس_إلى_سلوج": "oslo_utils.strutils.to_slug",
    "وسلو_وتيلس_ستروتيلس_تشيك_نص_طول": "oslo_utils.strutils.check_string_length",
    "وسلو_وتيلس_ستروتيلس_صحيح_فروم_منطقي_اس_نص": "oslo_utils.strutils.int_from_bool_as_string",
    "وسلو_وتيلس_ستروتيلس_فاليدات_ينتيجير": "oslo_utils.strutils.validate_integer",
    "وسلو_وتيلس_ستروتيلس_قسّم_حسب_كوماس": "oslo_utils.strutils.split_by_commas",
    "وسلو_وتيلس_ستروتيلس_قسّم_مسار": "oslo_utils.strutils.split_path",
    "وسلو_وتيلس_ستروتيلس_ماسك_باسورد": "oslo_utils.strutils.mask_password",
    "وسلو_وتيلس_ستروتيلس_ماسك_قاموس_باسورد": "oslo_utils.strutils.mask_dict_password",
    "وسلو_وتيلس_ستروتيلس_منطقي_فروم_نص": "oslo_utils.strutils.bool_from_string",
    "وسلو_وتيلس_ستروتيلس_نص_إلى_بايتات": "oslo_utils.strutils.string_to_bytes",
    "وسلو_وتيلس_ستروتيلس_هل_صحيح_ليك": "oslo_utils.strutils.is_int_like",
    "وسلو_وتيلس_ستروتيلس_هل_فاليد_بولستر": "oslo_utils.strutils.is_valid_boolstr",
    "وسلو_وتيلس_سيكريتوتيلس_كريبت_باسورد": "oslo_utils.secretutils.crypt_password",
    "وسلو_وتيلس_سيكريتوتيلس_كريبت_مكسالت": "oslo_utils.secretutils.crypt_mksalt",
    "وسلو_وتيلس_فيرسيونوتيلس_فيرسيون_محمول": "oslo_utils.versionutils.VersionPredicate",
    "وسلو_وتيلس_فيرسيونوتيلس_فيرسيون_محمول_ساتيسفيد_حسب": "oslo_utils.versionutils.VersionPredicate.satisfied_by",
    "وسلو_وتيلس_فيرسيونوتيلس_كونفيرت_فيرسيون_إلى_صحيح": "oslo_utils.versionutils.convert_version_to_int",
    "وسلو_وتيلس_فيرسيونوتيلس_كونفيرت_فيرسيون_إلى_صف": "oslo_utils.versionutils.convert_version_to_tuple",
    "وسلو_وتيلس_فيرسيونوتيلس_كونفيرت_فيرسيون_إلى_نص": "oslo_utils.versionutils.convert_version_to_str",
    "وسلو_وتيلس_فيرسيونوتيلس_هل_كومباتيبل": "oslo_utils.versionutils.is_compatible",
    "وسلو_وتيلس_فيليوتيلس_آخر_بايتات": "oslo_utils.fileutils.last_bytes",
    "وسلو_وتيلس_فيليوتيلس_احذف_مسار_عند_خطأ": "oslo_utils.fileutils.remove_path_on_error",
    "وسلو_وتيلس_فيليوتيلس_احذف_يف_يكسيستس": "oslo_utils.fileutils.delete_if_exists",
    "وسلو_وتيلس_فيليوتيلس_اكتب_إلى_تيمبفيل": "oslo_utils.fileutils.write_to_tempfile",
    "وسلو_وتيلس_فيليوتيلس_كومبوت_ملف_تشيكسوم": "oslo_utils.fileutils.compute_file_checksum",
    "وسلو_وتيلس_فيليوتيلس_هل_جسون": "oslo_utils.fileutils.is_json",
    "وسلو_وتيلس_فيليوتيلس_هل_يامل": "oslo_utils.fileutils.is_yaml",
    "وسلو_وتيلس_فيليوتيلس_ينسور_تري": "oslo_utils.fileutils.ensure_tree",
    "وسلو_وتيلس_نيتوتيلس_بارس_هوست_بورت": "oslo_utils.netutils.parse_host_port",
    "وسلو_وتيلس_نيتوتيلس_جلب_ماك_ادر_حسب_يبف_6": "oslo_utils.netutils.get_mac_addr_by_ipv6",
    "وسلو_وتيلس_نيتوتيلس_جلب_مي_يبف_4": "oslo_utils.netutils.get_my_ipv4",
    "وسلو_وتيلس_نيتوتيلس_جلب_مي_يبف_6": "oslo_utils.netutils.get_my_ipv6",
    "وسلو_وتيلس_نيتوتيلس_جلب_نوسكوب_يبف_6": "oslo_utils.netutils.get_noscope_ipv6",
    "وسلو_وتيلس_نيتوتيلس_جلب_يبف_6_ادر_حسب_EUI64": "oslo_utils.netutils.get_ipv6_addr_by_EUI64",
    "وسلو_وتيلس_نيتوتيلس_ضبط_تكب_كيباليف": "oslo_utils.netutils.set_tcp_keepalive",
    "وسلو_وتيلس_نيتوتيلس_قسّم_نتيجة": "oslo_utils.netutils.SplitResult",
    "وسلو_وتيلس_نيتوتيلس_قسّم_نتيجة_بارامس": "oslo_utils.netutils.SplitResult.params",
    "وسلو_وتيلس_نيتوتيلس_هل_فاليد_بورت": "oslo_utils.netutils.is_valid_port",
    "وسلو_وتيلس_نيتوتيلس_هل_فاليد_سيدر": "oslo_utils.netutils.is_valid_cidr",
    "وسلو_وتيلس_نيتوتيلس_هل_فاليد_ماك": "oslo_utils.netutils.is_valid_mac",
    "وسلو_وتيلس_نيتوتيلس_هل_فاليد_يب": "oslo_utils.netutils.is_valid_ip",
    "وسلو_وتيلس_نيتوتيلس_هل_فاليد_يبف_4": "oslo_utils.netutils.is_valid_ipv4",
    "وسلو_وتيلس_نيتوتيلس_هل_فاليد_يبف_6": "oslo_utils.netutils.is_valid_ipv6",
    "وسلو_وتيلس_نيتوتيلس_هل_فاليد_يبف_6_سيدر": "oslo_utils.netutils.is_valid_ipv6_cidr",
    "وسلو_وتيلس_نيتوتيلس_هل_فاليد_يكمب_كود": "oslo_utils.netutils.is_valid_icmp_code",
    "وسلو_وتيلس_نيتوتيلس_هل_فاليد_يكمب_نوع": "oslo_utils.netutils.is_valid_icmp_type",
    "وسلو_وتيلس_نيتوتيلس_هل_يبف_6_ينابليد": "oslo_utils.netutils.is_ipv6_enabled",
    "وسلو_وتيلس_نيتوتيلس_ورلسبليت": "oslo_utils.netutils.urlsplit",
    "وسلو_وتيلس_نيتوتيلس_يسكاب_يبف_6": "oslo_utils.netutils.escape_ipv6",
    "وسلو_وتيلس_ويدوتيلس_جينيرات_ويد": "oslo_utils.uuidutils.generate_uuid",
    "وسلو_وتيلس_ويدوتيلس_هل_ويد_ليك": "oslo_utils.uuidutils.is_uuid_like",
    "وسلو_وتيلس_يكسكوتيلس_استثناء_صفّي": "oslo_utils.excutils.exception_filter",
    "وسلو_وتيلس_يكسكوتيلس_ريس_ويث_كاوس": "oslo_utils.excutils.raise_with_cause",
    "وسلو_وتيلس_يكسكوتيلس_ساف_اند_ريريس_استثناء": "oslo_utils.excutils.save_and_reraise_exception",
    "وسلو_وتيلس_يكسكوتيلس_ساف_اند_ريريس_استثناء_فورك_ريريس": "oslo_utils.excutils.save_and_reraise_exception.force_reraise",
    "وسلو_وتيلس_يكسكوتيلس_ساف_اند_ريريس_استثناء_كابتور": "oslo_utils.excutils.save_and_reraise_exception.capture",
    "وسلو_وتيلس_يكسكوتيلس_فوريفير_إعادة_محاولة_ونكاوغت_يكسيبتيونس": "oslo_utils.excutils.forever_retry_uncaught_exceptions",
    "وسلو_وتيلس_يكسكوتيلس_كاوسيد_حسب_استثناء": "oslo_utils.excutils.CausedByException",
    "وسلو_وتيلس_يكسكوتيلس_كاوسيد_حسب_استثناء_بفورمات": "oslo_utils.excutils.CausedByException.pformat",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_GPT_ينسبيكتور": "oslo_utils.imageutils.format_inspector.GPTInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_GPT_ينسبيكتور_تشيك_مبر_بارتيتيونس": "oslo_utils.imageutils.format_inspector.GPTInspector.check_mbr_partitions",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ISO_ينسبيكتور": "oslo_utils.imageutils.format_inspector.ISOInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_LUKS_ينسبيكتور": "oslo_utils.imageutils.format_inspector.LUKSInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_LUKS_ينسبيكتور_بوست_بروسيس": "oslo_utils.imageutils.format_inspector.LUKSInspector.post_process",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_LUKS_ينسبيكتور_تشيك_باسفراس": "oslo_utils.imageutils.format_inspector.LUKSInspector.check_passphrase",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_LUKS_ينسبيكتور_تشيك_فيرسيون": "oslo_utils.imageutils.format_inspector.LUKSInspector.check_version",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_LUKS_ينسبيكتور_ريجيون_كومبليت": "oslo_utils.imageutils.format_inspector.LUKSInspector.region_complete",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_QED_ينسبيكتور": "oslo_utils.imageutils.format_inspector.QEDInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_QEMU_هيدير": "oslo_utils.imageutils.format_inspector.QEMUHeader",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VDI_ينسبيكتور": "oslo_utils.imageutils.format_inspector.VDIInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VHDX_ينسبيكتور": "oslo_utils.imageutils.format_inspector.VHDXInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VHDX_ينسبيكتور_بوست_بروسيس": "oslo_utils.imageutils.format_inspector.VHDXInspector.post_process",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VHD_ينسبيكتور": "oslo_utils.imageutils.format_inspector.VHDInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور": "oslo_utils.imageutils.format_inspector.VMDKInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور_بوست_بروسيس": "oslo_utils.imageutils.format_inspector.VMDKInspector.post_process",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور_تشيك_ديسكريبتور": "oslo_utils.imageutils.format_inspector.VMDKInspector.check_descriptor",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور_تشيك_فوتير": "oslo_utils.imageutils.format_inspector.VMDKInspector.check_footer",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور_ريجيون_كومبليت": "oslo_utils.imageutils.format_inspector.VMDKInspector.region_complete",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_جلب_ينسبيكتور": "oslo_utils.imageutils.format_inspector.get_inspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ديتيكت_ملف_فورمات": "oslo_utils.imageutils.format_inspector.detect_file_format",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_راو_ملف_ينسبيكتور": "oslo_utils.imageutils.format_inspector.RawFileInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_سافيتي_تشيك": "oslo_utils.imageutils.format_inspector.SafetyCheck",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_سافيتي_تشيك_بانيد": "oslo_utils.imageutils.format_inspector.SafetyCheck.banned",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_سافيتي_تشيك_فيليد": "oslo_utils.imageutils.format_inspector.SafetyCheckFailed",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_سافيتي_تشيك_نول": "oslo_utils.imageutils.format_inspector.SafetyCheck.null",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_سافيتي_فيولاتيون": "oslo_utils.imageutils.format_inspector.SafetyViolation",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور": "oslo_utils.imageutils.format_inspector.QcowInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور_تشيك_باكينج_ملف": "oslo_utils.imageutils.format_inspector.QcowInspector.check_backing_file",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور_تشيك_بيانات_ملف": "oslo_utils.imageutils.format_inspector.QcowInspector.check_data_file",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور_تشيك_ونكنون_فيتوريس": "oslo_utils.imageutils.format_inspector.QcowInspector.check_unknown_features",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور_ريجيون_كومبليت": "oslo_utils.imageutils.format_inspector.QcowInspector.region_complete",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_كابتور_ريجيون": "oslo_utils.imageutils.format_inspector.CaptureRegion",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_كابتور_ريجيون_كابتور": "oslo_utils.imageutils.format_inspector.CaptureRegion.capture",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_كونتينير_ملف_ينسبيكتور": "oslo_utils.imageutils.format_inspector.ContainerFileInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_كونتينير_ملف_ينسبيكتور_تشيك_ينير_سافيتي": "oslo_utils.imageutils.format_inspector.ContainerFileInspector.check_inner_safety",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور": "oslo_utils.imageutils.format_inspector.FileInspector",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_أضف_سافيتي_تشيك": "oslo_utils.imageutils.format_inspector.FileInspector.add_safety_check",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_احذف_ريجيون": "oslo_utils.imageutils.format_inspector.FileInspector.delete_region",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_بوست_بروسيس": "oslo_utils.imageutils.format_inspector.FileInspector.post_process",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_جديد_ريجيون": "oslo_utils.imageutils.format_inspector.FileInspector.new_region",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_ريجيون": "oslo_utils.imageutils.format_inspector.FileInspector.region",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_ريجيون_اسم": "oslo_utils.imageutils.format_inspector.FileInspector.region_name",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_ريجيون_كومبليت": "oslo_utils.imageutils.format_inspector.FileInspector.region_complete",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_سافيتي_تشيك": "oslo_utils.imageutils.format_inspector.FileInspector.safety_check",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_فروم_ملف": "oslo_utils.imageutils.format_inspector.FileInspector.from_file",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_فينيش": "oslo_utils.imageutils.format_inspector.FileInspector.finish",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_يت_مقطع": "oslo_utils.imageutils.format_inspector.FileInspector.eat_chunk",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_يملك_ريجيون": "oslo_utils.imageutils.format_inspector.FileInspector.has_region",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_نهاية_كابتور_ريجيون": "oslo_utils.imageutils.format_inspector.EndCaptureRegion",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_نهاية_كابتور_ريجيون_فينيش": "oslo_utils.imageutils.format_inspector.EndCaptureRegion.finish",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_نهاية_كابتور_ريجيون_كابتور": "oslo_utils.imageutils.format_inspector.EndCaptureRegion.capture",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_يماج_فورمات_خطأ": "oslo_utils.imageutils.format_inspector.ImageFormatError",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ينسبيكت_غلاف": "oslo_utils.imageutils.format_inspector.InspectWrapper",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ينسبيكت_غلاف_أغلق": "oslo_utils.imageutils.format_inspector.InspectWrapper.close",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ينسبيكت_غلاف_اقرأ": "oslo_utils.imageutils.format_inspector.InspectWrapper.read",
    "وسلو_وتيلس_يماجيوتيلس_قيمو_قيمو_يمج_معلومات": "oslo_utils.imageutils.qemu.QemuImgInfo",
    "وسلو_وتيلس_يماجيوتيلس_كلي_مين": "oslo_utils.imageutils.cli.main",
    "وسلو_وتيلس_يمبورتوتيلس_تري_يمبورت": "oslo_utils.importutils.try_import",
    "وسلو_وتيلس_يمبورتوتيلس_يمبورت_أي": "oslo_utils.importutils.import_any",
    "وسلو_وتيلس_يمبورتوتيلس_يمبورت_فيرسيونيد_مودول": "oslo_utils.importutils.import_versioned_module",
    "وسلو_وتيلس_يمبورتوتيلس_يمبورت_كلاس": "oslo_utils.importutils.import_class",
    "وسلو_وتيلس_يمبورتوتيلس_يمبورت_مودول": "oslo_utils.importutils.import_module",
    "وسلو_وتيلس_يمبورتوتيلس_يمبورت_وبجيكت": "oslo_utils.importutils.import_object",
    "وسلو_وتيلس_يمبورتوتيلس_يمبورت_وبجيكت_نس": "oslo_utils.importutils.import_object_ns",
    "وسلو_وتيلس_ينكوديوتيلس_إلى_وتف_8": "oslo_utils.encodeutils.to_utf8",
    "وسلو_وتيلس_ينكوديوتيلس_استثناء_إلى_ونيكود": "oslo_utils.encodeutils.exception_to_unicode",
    "وسلو_وتيلس_ينكوديوتيلس_ساف_ديكود": "oslo_utils.encodeutils.safe_decode",
    "وسلو_وتيلس_ينكوديوتيلس_ساف_ينكود": "oslo_utils.encodeutils.safe_encode",
}

OSLO_UTILS_CONSTS = {
    "وسلو_وتيلس_تيميوتيلس_بيرفيكت_TIME_فورمات": "oslo_utils.timeutils.PERFECT_TIME_FORMAT",
    "وسلو_وتيلس_نيتوتيلس_INET_ATON": "oslo_utils.netutils.INET_ATON",
    "وسلو_وتيلس_نيتوتيلس_INET_PTON": "oslo_utils.netutils.INET_PTON",
    "وسلو_وتيلس_ونيتس_E": "oslo_utils.units.E",
    "وسلو_وتيلس_ونيتس_G": "oslo_utils.units.G",
    "وسلو_وتيلس_ونيتس_M": "oslo_utils.units.M",
    "وسلو_وتيلس_ونيتس_P": "oslo_utils.units.P",
    "وسلو_وتيلس_ونيتس_Q": "oslo_utils.units.Q",
    "وسلو_وتيلس_ونيتس_R": "oslo_utils.units.R",
    "وسلو_وتيلس_ونيتس_T": "oslo_utils.units.T",
    "وسلو_وتيلس_ونيتس_Y": "oslo_utils.units.Y",
    "وسلو_وتيلس_ونيتس_Z": "oslo_utils.units.Z",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_GPT_ينسبيكتور_MBR_PTE_START": "oslo_utils.imageutils.format_inspector.GPTInspector.MBR_PTE_START",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_GPT_ينسبيكتور_MBR_سيجناتور": "oslo_utils.imageutils.format_inspector.GPTInspector.MBR_SIGNATURE",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_GPT_ينسبيكتور_MEDIA_TYPE_FDISK": "oslo_utils.imageutils.format_inspector.GPTInspector.MEDIA_TYPE_FDISK",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_GPT_ينسبيكتور_NAME": "oslo_utils.imageutils.format_inspector.GPTInspector.NAME",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ISO_ينسبيكتور_NAME": "oslo_utils.imageutils.format_inspector.ISOInspector.NAME",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_LUKS_ينسبيكتور_NAME": "oslo_utils.imageutils.format_inspector.LUKSInspector.NAME",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_QED_ينسبيكتور_NAME": "oslo_utils.imageutils.format_inspector.QEDInspector.NAME",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VDI_ينسبيكتور_NAME": "oslo_utils.imageutils.format_inspector.VDIInspector.NAME",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VHDX_ينسبيكتور_NAME": "oslo_utils.imageutils.format_inspector.VHDXInspector.NAME",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VHDX_ينسبيكتور_VHDX_ميتاداتا_TABLE_MAX_SIZE": "oslo_utils.imageutils.format_inspector.VHDXInspector.VHDX_METADATA_TABLE_MAX_SIZE",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VHDX_ينسبيكتور_فيرتوال_DISK_SIZE": "oslo_utils.imageutils.format_inspector.VHDXInspector.VIRTUAL_DISK_SIZE",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VHDX_ينسبيكتور_ميتاريجيون": "oslo_utils.imageutils.format_inspector.VHDXInspector.METAREGION",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VHD_ينسبيكتور_NAME": "oslo_utils.imageutils.format_inspector.VHDInspector.NAME",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور_DESC_MAX_SIZE": "oslo_utils.imageutils.format_inspector.VMDKInspector.DESC_MAX_SIZE",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور_DESC_وفسيت": "oslo_utils.imageutils.format_inspector.VMDKInspector.DESC_OFFSET",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور_GD_AT_END": "oslo_utils.imageutils.format_inspector.VMDKInspector.GD_AT_END",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور_MIN_سبارس_هيدير": "oslo_utils.imageutils.format_inspector.VMDKInspector.MIN_SPARSE_HEADER",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور_NAME": "oslo_utils.imageutils.format_inspector.VMDKInspector.NAME",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور_ماركير_EOS": "oslo_utils.imageutils.format_inspector.VMDKInspector.MARKER_EOS",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_VMDK_ينسبيكتور_ماركير_فوتير": "oslo_utils.imageutils.format_inspector.VMDKInspector.MARKER_FOOTER",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_راو_ملف_ينسبيكتور_NAME": "oslo_utils.imageutils.format_inspector.RawFileInspector.NAME",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور_BF_وفسيت": "oslo_utils.imageutils.format_inspector.QcowInspector.BF_OFFSET",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور_BF_وفسيت_LEN": "oslo_utils.imageutils.format_inspector.QcowInspector.BF_OFFSET_LEN",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور_I_فيتوريس": "oslo_utils.imageutils.format_inspector.QcowInspector.I_FEATURES",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور_I_فيتوريس_LEN": "oslo_utils.imageutils.format_inspector.QcowInspector.I_FEATURES_LEN",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور_I_فيتوريس_MAX_BIT": "oslo_utils.imageutils.format_inspector.QcowInspector.I_FEATURES_MAX_BIT",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور_I_فيتوريس_داتافيل_BIT": "oslo_utils.imageutils.format_inspector.QcowInspector.I_FEATURES_DATAFILE_BIT",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_قكو_ينسبيكتور_NAME": "oslo_utils.imageutils.format_inspector.QcowInspector.NAME",
    "وسلو_وتيلس_يماجيوتيلس_فورمات_ينسبيكتور_ملف_ينسبيكتور_NAME": "oslo_utils.imageutils.format_inspector.FileInspector.NAME",
}

IMPORT_MODULES = ['oslo_utils', 'oslo_utils.dictutils', 'oslo_utils.encodeutils', 'oslo_utils.excutils', 'oslo_utils.fileutils', 'oslo_utils.imageutils.cli', 'oslo_utils.imageutils.format_inspector', 'oslo_utils.imageutils.qemu', 'oslo_utils.importutils', 'oslo_utils.netutils', 'oslo_utils.reflection', 'oslo_utils.secretutils', 'oslo_utils.specs_matcher', 'oslo_utils.strutils', 'oslo_utils.timeutils', 'oslo_utils.units', 'oslo_utils.uuidutils', 'oslo_utils.versionutils']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_UTILS_HELP = [
    "# oslo_utils - مكتبة oslo_utils للغة APL",
]

_OSLO_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_UTILS_CONSTS:
        return OSLO_UTILS_CONSTS[word]
    if word in OSLO_UTILS_FUNCS:
        return OSLO_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_UTILS_TOKEN.sub(_oslo_utils_replace, text)
