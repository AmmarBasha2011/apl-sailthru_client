# مكتبة sailthru_client للغة APL

مكتبة sailthru للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sailthru`.

## التثبيت

```
عمار مكتبة تحميل sailthru_client
```

أو من داخل مشروعك:

```apl
استورد sailthru
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sailthru`، فلازم تكون متسطبة:

```
pip install sailthru-client
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 60، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيلثرو_سيلثرو_خطأ_سيلثرو_كلينت_خطأ` | `sailthru.sailthru_error.SailthruClientError` | دالة |
| `سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس` | `sailthru.sailthru_response.SailthruResponse` | دالة |
| `سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_جلب_بودي` | `sailthru.sailthru_response.SailthruResponse.get_body` | دالة |
| `سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_جلب_خطأ` | `sailthru.sailthru_response.SailthruResponse.get_error` | دالة |
| `سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_جلب_ريسبونس` | `sailthru.sailthru_response.SailthruResponse.get_response` | دالة |
| `سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_جلب_ستاتوس_كود` | `sailthru.sailthru_response.SailthruResponse.get_status_code` | دالة |
| `سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_جلب_معدل_حد_هيديرس` | `sailthru.sailthru_response.SailthruResponse.get_rate_limit_headers` | دالة |
| `سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_خطأ` | `sailthru.sailthru_response.SailthruResponseError` | دالة |
| `سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_خطأ_جلب_خطأ_كود` | `sailthru.sailthru_response.SailthruResponseError.get_error_code` | دالة |
| `سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_خطأ_جلب_ميساج` | `sailthru.sailthru_response.SailthruResponseError.get_message` | دالة |
| `سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_هل_وك` | `sailthru.sailthru_response.SailthruResponse.is_ok` | دالة |
| `سيلثرو_سيلثرو_كلينت_جلب_سيجناتور_نص` | `sailthru.sailthru_client.get_signature_string` | دالة |
| `سيلثرو_سيلثرو_كلينت_جلب_سيجناتور_هاش` | `sailthru.sailthru_client.get_signature_hash` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت` | `sailthru.sailthru_client.SailthruClient` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_إحصاءات_بلاست` | `sailthru.sailthru_client.SailthruClient.stats_blast` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_إحصاءات_سيند` | `sailthru.sailthru_client.SailthruClient.stats_send` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_إحصاءات_قائمة` | `sailthru.sailthru_client.SailthruClient.stats_list` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ابي_احذف` | `sailthru.sailthru_client.SailthruClient.api_delete` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ابي_بوست` | `sailthru.sailthru_client.SailthruClient.api_post` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ابي_بوست_مولتيبارت` | `sailthru.sailthru_client.SailthruClient.api_post_multipart` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ابي_جلب` | `sailthru.sailthru_client.SailthruClient.api_get` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_احذف_اليرت` | `sailthru.sailthru_client.SailthruClient.delete_alert` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_احذف_بلاست` | `sailthru.sailthru_client.SailthruClient.delete_blast` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_احذف_تيمبلات` | `sailthru.sailthru_client.SailthruClient.delete_template` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_احذف_قائمة` | `sailthru.sailthru_client.SailthruClient.delete_list` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_بورتشاس` | `sailthru.sailthru_client.SailthruClient.purchase` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_بوش_كونتينت` | `sailthru.sailthru_client.SailthruClient.push_content` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_تشيك_فور_فاليد_بوستباك_اكتيونس` | `sailthru.sailthru_client.SailthruClient.check_for_valid_postback_actions` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_آخر_معدل_حد_معلومات` | `sailthru.sailthru_client.SailthruClient.get_last_rate_limit_info` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_اليرت` | `sailthru.sailthru_client.SailthruClient.get_alert` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_بلاست` | `sailthru.sailthru_client.SailthruClient.get_blast` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_بورتشاس` | `sailthru.sailthru_client.SailthruClient.get_purchase` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_تيمبلات` | `sailthru.sailthru_client.SailthruClient.get_template` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_تيمبلاتيس` | `sailthru.sailthru_client.SailthruClient.get_templates` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_سيند` | `sailthru.sailthru_client.SailthruClient.get_send` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_قائمة` | `sailthru.sailthru_client.SailthruClient.get_list` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_ليستس` | `sailthru.sailthru_client.SailthruClient.get_lists` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_وسير` | `sailthru.sailthru_client.SailthruClient.get_user` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_يميل` | `sailthru.sailthru_client.SailthruClient.get_email` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_حدّث_بلاست` | `sailthru.sailthru_client.SailthruClient.update_blast` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ريسيف_حدّث_بوست` | `sailthru.sailthru_client.SailthruClient.receive_update_post` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ريسيف_فيريفي_بوست` | `sailthru.sailthru_client.SailthruClient.receive_verify_post` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ريسيف_هاردباونك_بوست` | `sailthru.sailthru_client.SailthruClient.receive_hardbounce_post` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ريسيف_وبتاوت_بوست` | `sailthru.sailthru_client.SailthruClient.receive_optout_post` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ساف_اليرت` | `sailthru.sailthru_client.SailthruClient.save_alert` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ساف_تيمبلات` | `sailthru.sailthru_client.SailthruClient.save_template` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ساف_قائمة` | `sailthru.sailthru_client.SailthruClient.save_list` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ساف_وسير` | `sailthru.sailthru_client.SailthruClient.save_user` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ستشيدول_بلاست` | `sailthru.sailthru_client.SailthruClient.schedule_blast` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ستشيدول_بلاست_فروم_بلاست` | `sailthru.sailthru_client.SailthruClient.schedule_blast_from_blast` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ستشيدول_بلاست_فروم_تيمبلات` | `sailthru.sailthru_client.SailthruClient.schedule_blast_from_template` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_سيند` | `sailthru.sailthru_client.SailthruClient.send` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ضبط_يميل` | `sailthru.sailthru_client.SailthruClient.set_email` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_كانسيل_بلاست` | `sailthru.sailthru_client.SailthruClient.cancel_blast` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_كانسيل_سيند` | `sailthru.sailthru_client.SailthruClient.cancel_send` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_مولتي_سيند` | `sailthru.sailthru_client.SailthruClient.multi_send` | دالة |
| `سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_يمبورت_كونتاكتس` | `sailthru.sailthru_client.SailthruClient.import_contacts` | دالة |
| `سيلثرو_سيلثرو_كلينت_يكستراكت_بارامس` | `sailthru.sailthru_client.extract_params` | دالة |
| `سيلثرو_سيلثرو_هتب_سطّح_نيستيد_هاش` | `sailthru.sailthru_http.flatten_nested_hash` | دالة |
| `سيلثرو_سيلثرو_هتب_سيلثرو_هتب_ريكويست` | `sailthru.sailthru_http.sailthru_http_request` | دالة |
