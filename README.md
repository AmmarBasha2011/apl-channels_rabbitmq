# مكتبة channels_rabbitmq للغة APL

مكتبة channels_rabbitmq للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `channels_rabbitmq`.

## التثبيت

```
عمار مكتبة تحميل channels_rabbitmq
```

أو من داخل مشروعك:

```apl
استورد channels_rabbitmq
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `channels_rabbitmq`، فلازم تكون متسطبة:

```
pip install channels-rabbitmq
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 22، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشانيلس_رابيتمق_ريدير_استهلك_ينتو_مولتي_كويوي_ونتيل_كونيكتيون_أغلق` | `channels_rabbitmq.reader.consume_into_multi_queue_until_connection_close` | دالة |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير` | `channels_rabbitmq.core.RabbitmqChannelLayer` | دالة |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_أغلق` | `channels_rabbitmq.core.RabbitmqChannelLayer.close` | دالة |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جديد_تشانيل` | `channels_rabbitmq.core.RabbitmqChannelLayer.new_channel` | دالة |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جمّع_أضف` | `channels_rabbitmq.core.RabbitmqChannelLayer.group_add` | دالة |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جمّع_تجاهل` | `channels_rabbitmq.core.RabbitmqChannelLayer.group_discard` | دالة |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جمّع_سيند` | `channels_rabbitmq.core.RabbitmqChannelLayer.group_send` | دالة |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_ريسيف` | `channels_rabbitmq.core.RabbitmqChannelLayer.receive` | دالة |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_سيند` | `channels_rabbitmq.core.RabbitmqChannelLayer.send` | دالة |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي` | `channels_rabbitmq.multiqueue.MultiQueue` | دالة |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_أغلق` | `channels_rabbitmq.multiqueue.MultiQueue.close` | دالة |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_انتهاء_لوكالي_ونتيل_كلوسيد` | `channels_rabbitmq.multiqueue.MultiQueue.expire_locally_until_closed` | دالة |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_بوت_نويت` | `channels_rabbitmq.multiqueue.MultiQueue.put_nowait` | دالة |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_جلب` | `channels_rabbitmq.multiqueue.MultiQueue.get` | دالة |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_جمّع_أضف` | `channels_rabbitmq.multiqueue.MultiQueue.group_add` | دالة |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_جمّع_تجاهل` | `channels_rabbitmq.multiqueue.MultiQueue.group_discard` | دالة |
| `تشانيلس_رابيتمق_وتيل_تشانيل_ريسيبينت` | `channels_rabbitmq.util.ChannelRecipient` | دالة |
| `تشانيلس_رابيتمق_وتيل_جاثير_ويثاوت_ليكينج` | `channels_rabbitmq.util.gather_without_leaking` | دالة |
| `تشانيلس_رابيتمق_وتيل_جمّع_ريسيبينت` | `channels_rabbitmq.util.GroupRecipient` | دالة |
| `تشانيلس_رابيتمق_وتيل_ديسيرياليز_ميساج` | `channels_rabbitmq.util.deserialize_message` | دالة |
| `تشانيلس_رابيتمق_وتيل_ديسيرياليز_نتيجة` | `channels_rabbitmq.util.DeserializeResult` | دالة |
| `تشانيلس_رابيتمق_وتيل_سيرياليز_ميساج` | `channels_rabbitmq.util.serialize_message` | دالة |
