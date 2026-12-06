"""مولّد تلقائياً — مكتبة channels_rabbitmq لـ APL.

مكتبة channels_rabbitmq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية channels_rabbitmq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHANNELS_RABBITMQ_FUNCS = {
    "تشانيلس_رابيتمق_ريدير_استهلك_ينتو_مولتي_كويوي_ونتيل_كونيكتيون_أغلق": "channels_rabbitmq.reader.consume_into_multi_queue_until_connection_close",
    "تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير": "channels_rabbitmq.core.RabbitmqChannelLayer",
    "تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_أغلق": "channels_rabbitmq.core.RabbitmqChannelLayer.close",
    "تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جديد_تشانيل": "channels_rabbitmq.core.RabbitmqChannelLayer.new_channel",
    "تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جمّع_أضف": "channels_rabbitmq.core.RabbitmqChannelLayer.group_add",
    "تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جمّع_تجاهل": "channels_rabbitmq.core.RabbitmqChannelLayer.group_discard",
    "تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جمّع_سيند": "channels_rabbitmq.core.RabbitmqChannelLayer.group_send",
    "تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_ريسيف": "channels_rabbitmq.core.RabbitmqChannelLayer.receive",
    "تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_سيند": "channels_rabbitmq.core.RabbitmqChannelLayer.send",
    "تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي": "channels_rabbitmq.multiqueue.MultiQueue",
    "تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_أغلق": "channels_rabbitmq.multiqueue.MultiQueue.close",
    "تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_انتهاء_لوكالي_ونتيل_كلوسيد": "channels_rabbitmq.multiqueue.MultiQueue.expire_locally_until_closed",
    "تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_بوت_نويت": "channels_rabbitmq.multiqueue.MultiQueue.put_nowait",
    "تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_جلب": "channels_rabbitmq.multiqueue.MultiQueue.get",
    "تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_جمّع_أضف": "channels_rabbitmq.multiqueue.MultiQueue.group_add",
    "تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_جمّع_تجاهل": "channels_rabbitmq.multiqueue.MultiQueue.group_discard",
    "تشانيلس_رابيتمق_وتيل_تشانيل_ريسيبينت": "channels_rabbitmq.util.ChannelRecipient",
    "تشانيلس_رابيتمق_وتيل_جاثير_ويثاوت_ليكينج": "channels_rabbitmq.util.gather_without_leaking",
    "تشانيلس_رابيتمق_وتيل_جمّع_ريسيبينت": "channels_rabbitmq.util.GroupRecipient",
    "تشانيلس_رابيتمق_وتيل_ديسيرياليز_ميساج": "channels_rabbitmq.util.deserialize_message",
    "تشانيلس_رابيتمق_وتيل_ديسيرياليز_نتيجة": "channels_rabbitmq.util.DeserializeResult",
    "تشانيلس_رابيتمق_وتيل_سيرياليز_ميساج": "channels_rabbitmq.util.serialize_message",
}

CHANNELS_RABBITMQ_CONSTS = {
}

IMPORT_MODULES = ['channels_rabbitmq', 'channels_rabbitmq.core', 'channels_rabbitmq.multiqueue', 'channels_rabbitmq.reader', 'channels_rabbitmq.util']
IMPORT_CHECK = r"(?<![\w.])(?:channels_rabbitmq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHANNELS_RABBITMQ_HELP = [
    "# channels_rabbitmq - مكتبة channels_rabbitmq للغة APL",
]

_CHANNELS_RABBITMQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _channels_rabbitmq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHANNELS_RABBITMQ_CONSTS:
        return CHANNELS_RABBITMQ_CONSTS[word]
    if word in CHANNELS_RABBITMQ_FUNCS:
        return CHANNELS_RABBITMQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHANNELS_RABBITMQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHANNELS_RABBITMQ_TOKEN.sub(_channels_rabbitmq_replace, text)
