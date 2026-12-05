"""مولّد تلقائياً — مكتبة sailthru_client لـ APL.

مكتبة sailthru للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sailthru، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SAILTHRU_CLIENT_FUNCS = {
    "سيلثرو_سيلثرو_خطأ_سيلثرو_كلينت_خطأ": "sailthru.sailthru_error.SailthruClientError",
    "سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس": "sailthru.sailthru_response.SailthruResponse",
    "سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_جلب_بودي": "sailthru.sailthru_response.SailthruResponse.get_body",
    "سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_جلب_خطأ": "sailthru.sailthru_response.SailthruResponse.get_error",
    "سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_جلب_ريسبونس": "sailthru.sailthru_response.SailthruResponse.get_response",
    "سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_جلب_ستاتوس_كود": "sailthru.sailthru_response.SailthruResponse.get_status_code",
    "سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_جلب_معدل_حد_هيديرس": "sailthru.sailthru_response.SailthruResponse.get_rate_limit_headers",
    "سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_خطأ": "sailthru.sailthru_response.SailthruResponseError",
    "سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_خطأ_جلب_خطأ_كود": "sailthru.sailthru_response.SailthruResponseError.get_error_code",
    "سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_خطأ_جلب_ميساج": "sailthru.sailthru_response.SailthruResponseError.get_message",
    "سيلثرو_سيلثرو_ريسبونس_سيلثرو_ريسبونس_هل_وك": "sailthru.sailthru_response.SailthruResponse.is_ok",
    "سيلثرو_سيلثرو_كلينت_جلب_سيجناتور_نص": "sailthru.sailthru_client.get_signature_string",
    "سيلثرو_سيلثرو_كلينت_جلب_سيجناتور_هاش": "sailthru.sailthru_client.get_signature_hash",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت": "sailthru.sailthru_client.SailthruClient",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_إحصاءات_بلاست": "sailthru.sailthru_client.SailthruClient.stats_blast",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_إحصاءات_سيند": "sailthru.sailthru_client.SailthruClient.stats_send",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_إحصاءات_قائمة": "sailthru.sailthru_client.SailthruClient.stats_list",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ابي_احذف": "sailthru.sailthru_client.SailthruClient.api_delete",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ابي_بوست": "sailthru.sailthru_client.SailthruClient.api_post",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ابي_بوست_مولتيبارت": "sailthru.sailthru_client.SailthruClient.api_post_multipart",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ابي_جلب": "sailthru.sailthru_client.SailthruClient.api_get",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_احذف_اليرت": "sailthru.sailthru_client.SailthruClient.delete_alert",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_احذف_بلاست": "sailthru.sailthru_client.SailthruClient.delete_blast",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_احذف_تيمبلات": "sailthru.sailthru_client.SailthruClient.delete_template",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_احذف_قائمة": "sailthru.sailthru_client.SailthruClient.delete_list",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_بورتشاس": "sailthru.sailthru_client.SailthruClient.purchase",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_بوش_كونتينت": "sailthru.sailthru_client.SailthruClient.push_content",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_تشيك_فور_فاليد_بوستباك_اكتيونس": "sailthru.sailthru_client.SailthruClient.check_for_valid_postback_actions",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_آخر_معدل_حد_معلومات": "sailthru.sailthru_client.SailthruClient.get_last_rate_limit_info",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_اليرت": "sailthru.sailthru_client.SailthruClient.get_alert",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_بلاست": "sailthru.sailthru_client.SailthruClient.get_blast",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_بورتشاس": "sailthru.sailthru_client.SailthruClient.get_purchase",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_تيمبلات": "sailthru.sailthru_client.SailthruClient.get_template",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_تيمبلاتيس": "sailthru.sailthru_client.SailthruClient.get_templates",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_سيند": "sailthru.sailthru_client.SailthruClient.get_send",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_قائمة": "sailthru.sailthru_client.SailthruClient.get_list",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_ليستس": "sailthru.sailthru_client.SailthruClient.get_lists",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_وسير": "sailthru.sailthru_client.SailthruClient.get_user",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_جلب_يميل": "sailthru.sailthru_client.SailthruClient.get_email",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_حدّث_بلاست": "sailthru.sailthru_client.SailthruClient.update_blast",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ريسيف_حدّث_بوست": "sailthru.sailthru_client.SailthruClient.receive_update_post",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ريسيف_فيريفي_بوست": "sailthru.sailthru_client.SailthruClient.receive_verify_post",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ريسيف_هاردباونك_بوست": "sailthru.sailthru_client.SailthruClient.receive_hardbounce_post",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ريسيف_وبتاوت_بوست": "sailthru.sailthru_client.SailthruClient.receive_optout_post",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ساف_اليرت": "sailthru.sailthru_client.SailthruClient.save_alert",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ساف_تيمبلات": "sailthru.sailthru_client.SailthruClient.save_template",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ساف_قائمة": "sailthru.sailthru_client.SailthruClient.save_list",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ساف_وسير": "sailthru.sailthru_client.SailthruClient.save_user",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ستشيدول_بلاست": "sailthru.sailthru_client.SailthruClient.schedule_blast",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ستشيدول_بلاست_فروم_بلاست": "sailthru.sailthru_client.SailthruClient.schedule_blast_from_blast",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ستشيدول_بلاست_فروم_تيمبلات": "sailthru.sailthru_client.SailthruClient.schedule_blast_from_template",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_سيند": "sailthru.sailthru_client.SailthruClient.send",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_ضبط_يميل": "sailthru.sailthru_client.SailthruClient.set_email",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_كانسيل_بلاست": "sailthru.sailthru_client.SailthruClient.cancel_blast",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_كانسيل_سيند": "sailthru.sailthru_client.SailthruClient.cancel_send",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_مولتي_سيند": "sailthru.sailthru_client.SailthruClient.multi_send",
    "سيلثرو_سيلثرو_كلينت_سيلثرو_كلينت_يمبورت_كونتاكتس": "sailthru.sailthru_client.SailthruClient.import_contacts",
    "سيلثرو_سيلثرو_كلينت_يكستراكت_بارامس": "sailthru.sailthru_client.extract_params",
    "سيلثرو_سيلثرو_هتب_سطّح_نيستيد_هاش": "sailthru.sailthru_http.flatten_nested_hash",
    "سيلثرو_سيلثرو_هتب_سيلثرو_هتب_ريكويست": "sailthru.sailthru_http.sailthru_http_request",
}

SAILTHRU_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['sailthru', 'sailthru.sailthru_client', 'sailthru.sailthru_error', 'sailthru.sailthru_http', 'sailthru.sailthru_response']
IMPORT_CHECK = r"(?<![\w.])(?:sailthru)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SAILTHRU_CLIENT_HELP = [
    "# sailthru_client - مكتبة sailthru للغة APL",
]

_SAILTHRU_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sailthru_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SAILTHRU_CLIENT_CONSTS:
        return SAILTHRU_CLIENT_CONSTS[word]
    if word in SAILTHRU_CLIENT_FUNCS:
        return SAILTHRU_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SAILTHRU_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SAILTHRU_CLIENT_TOKEN.sub(_sailthru_client_replace, text)
