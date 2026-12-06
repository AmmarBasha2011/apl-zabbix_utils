"""مولّد تلقائياً — مكتبة zabbix_utils لـ APL.

مكتبة zabbix_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zabbix_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZABBIX_UTILS_FUNCS = {
    "زابيكس_وتيلس_أنواع_API_فيرسيون": "zabbix_utils.types.APIVersion",
    "زابيكس_وتيلس_أنواع_API_فيرسيون_هل_لتس": "zabbix_utils.types.APIVersion.is_lts",
    "زابيكس_وتيلس_أنواع_اجينت_ريسبونس": "zabbix_utils.types.AgentResponse",
    "زابيكس_وتيلس_أنواع_ترابير_ريسبونس": "zabbix_utils.types.TrapperResponse",
    "زابيكس_وتيلس_أنواع_ترابير_ريسبونس_أضف": "zabbix_utils.types.TrapperResponse.add",
    "زابيكس_وتيلس_أنواع_ترابير_ريسبونس_بارس": "zabbix_utils.types.TrapperResponse.parse",
    "زابيكس_وتيلس_أنواع_عنصر_قيمة": "zabbix_utils.types.ItemValue",
    "زابيكس_وتيلس_أنواع_عنصر_قيمة_إلى_جسون": "zabbix_utils.types.ItemValue.to_json",
    "زابيكس_وتيلس_أنواع_كلوستير": "zabbix_utils.types.Cluster",
    "زابيكس_وتيلس_أنواع_نود": "zabbix_utils.types.Node",
    "زابيكس_وتيلس_ابي_API_وبجيكت": "zabbix_utils.api.APIObject",
    "زابيكس_وتيلس_ابي_زابيكس_API": "zabbix_utils.api.ZabbixAPI",
    "زابيكس_وتيلس_ابي_زابيكس_API_ابي_فيرسيون": "zabbix_utils.api.ZabbixAPI.api_version",
    "زابيكس_وتيلس_ابي_زابيكس_API_تشيك_اوث": "zabbix_utils.api.ZabbixAPI.check_auth",
    "زابيكس_وتيلس_ابي_زابيكس_API_سيند_ابي_ريكويست": "zabbix_utils.api.ZabbixAPI.send_api_request",
    "زابيكس_وتيلس_ابي_زابيكس_API_لوجاوت": "zabbix_utils.api.ZabbixAPI.logout",
    "زابيكس_وتيلس_ابي_زابيكس_API_لوجين": "zabbix_utils.api.ZabbixAPI.login",
    "زابيكس_وتيلس_جيتير_جيتير": "zabbix_utils.getter.Getter",
    "زابيكس_وتيلس_جيتير_جيتير_جلب": "zabbix_utils.getter.Getter.get",
    "زابيكس_وتيلس_سيندير_سيندير": "zabbix_utils.sender.Sender",
    "زابيكس_وتيلس_سيندير_سيندير_سيند": "zabbix_utils.sender.Sender.send",
    "زابيكس_وتيلس_سيندير_سيندير_سيند_قيمة": "zabbix_utils.sender.Sender.send_value",
    "زابيكس_وتيلس_كومون_زابيكس_بروتوكول": "zabbix_utils.common.ZabbixProtocol",
    "زابيكس_وتيلس_كومون_زابيكس_بروتوكول_إنشاء_باكيت": "zabbix_utils.common.ZabbixProtocol.create_packet",
    "زابيكس_وتيلس_كومون_زابيكس_بروتوكول_بارس_اسينك_باكيت": "zabbix_utils.common.ZabbixProtocol.parse_async_packet",
    "زابيكس_وتيلس_كومون_زابيكس_بروتوكول_بارس_تزامن_باكيت": "zabbix_utils.common.ZabbixProtocol.parse_sync_packet",
    "زابيكس_وتيلس_كومون_زابيكس_بروتوكول_ريسيف_باكيت": "zabbix_utils.common.ZabbixProtocol.receive_packet",
    "زابيكس_وتيلس_كومون_مودول_وتيلس": "zabbix_utils.common.ModuleUtils",
    "زابيكس_وتيلس_كومون_مودول_وتيلس_تشيك_ورل": "zabbix_utils.common.ModuleUtils.check_url",
    "زابيكس_وتيلس_كومون_مودول_وتيلس_ماسك_سيكريت": "zabbix_utils.common.ModuleUtils.mask_secret",
    "زابيكس_وتيلس_كومون_مودول_وتيلس_هيد_بريفات": "zabbix_utils.common.ModuleUtils.hide_private",
    "زابيكس_وتيلس_لوجير_سينسيتيف_صفّي": "zabbix_utils.logger.SensitiveFilter",
    "زابيكس_وتيلس_لوجير_سينسيتيف_صفّي_صفّي": "zabbix_utils.logger.SensitiveFilter.filter",
    "زابيكس_وتيلس_لوجير_يمبتي_هاندلير": "zabbix_utils.logger.EmptyHandler",
    "زابيكس_وتيلس_لوجير_يمبتي_هاندلير_يميت": "zabbix_utils.logger.EmptyHandler.emit",
    "زابيكس_وتيلس_يكسيبتيونس_API_ريكويست_خطأ": "zabbix_utils.exceptions.APIRequestError",
    "زابيكس_وتيلس_يكسيبتيونس_API_نوت_سوبورتيد": "zabbix_utils.exceptions.APINotSupported",
    "زابيكس_وتيلس_يكسيبتيونس_بروسيسينج_خطأ": "zabbix_utils.exceptions.ProcessingError",
    "زابيكس_وتيلس_يكسيبتيونس_مودول_أساس_استثناء": "zabbix_utils.exceptions.ModuleBaseException",
    "زابيكس_وتيلس_يوبي_API_وبجيكت": "zabbix_utils.aioapi.APIObject",
    "زابيكس_وتيلس_يوبي_اسينك_زابيكس_API": "zabbix_utils.aioapi.AsyncZabbixAPI",
    "زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_ابي_فيرسيون": "zabbix_utils.aioapi.AsyncZabbixAPI.api_version",
    "زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_تشيك_اوث": "zabbix_utils.aioapi.AsyncZabbixAPI.check_auth",
    "زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_سيند_اسينك_ريكويست": "zabbix_utils.aioapi.AsyncZabbixAPI.send_async_request",
    "زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_سيند_تزامن_ريكويست": "zabbix_utils.aioapi.AsyncZabbixAPI.send_sync_request",
    "زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_لوجاوت": "zabbix_utils.aioapi.AsyncZabbixAPI.logout",
    "زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_لوجين": "zabbix_utils.aioapi.AsyncZabbixAPI.login",
    "زابيكس_وتيلس_يوجيتير_اسينك_جيتير": "zabbix_utils.aiogetter.AsyncGetter",
    "زابيكس_وتيلس_يوجيتير_اسينك_جيتير_جلب": "zabbix_utils.aiogetter.AsyncGetter.get",
    "زابيكس_وتيلس_يوسيندير_اسينك_سيندير": "zabbix_utils.aiosender.AsyncSender",
    "زابيكس_وتيلس_يوسيندير_اسينك_سيندير_سيند": "zabbix_utils.aiosender.AsyncSender.send",
    "زابيكس_وتيلس_يوسيندير_اسينك_سيندير_سيند_قيمة": "zabbix_utils.aiosender.AsyncSender.send_value",
}

ZABBIX_UTILS_CONSTS = {
    "زابيكس_وتيلس_كومون_زابيكس_بروتوكول_زابيكس_بروتوكول": "zabbix_utils.common.ZabbixProtocol.ZABBIX_PROTOCOL",
    "زابيكس_وتيلس_كومون_زابيكس_بروتوكول_هيدير_SIZE": "zabbix_utils.common.ZabbixProtocol.HEADER_SIZE",
    "زابيكس_وتيلس_كومون_مودول_وتيلس_جسونربك_FILE": "zabbix_utils.common.ModuleUtils.JSONRPC_FILE",
    "زابيكس_وتيلس_كومون_مودول_وتيلس_هيدينج_MASK": "zabbix_utils.common.ModuleUtils.HIDING_MASK",
}

IMPORT_MODULES = ['zabbix_utils', 'zabbix_utils.aioapi', 'zabbix_utils.aiogetter', 'zabbix_utils.aiosender', 'zabbix_utils.api', 'zabbix_utils.common', 'zabbix_utils.exceptions', 'zabbix_utils.getter', 'zabbix_utils.logger', 'zabbix_utils.sender', 'zabbix_utils.types']
IMPORT_CHECK = r"(?<![\w.])(?:zabbix_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZABBIX_UTILS_HELP = [
    "# zabbix_utils - مكتبة zabbix_utils للغة APL",
]

_ZABBIX_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zabbix_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZABBIX_UTILS_CONSTS:
        return ZABBIX_UTILS_CONSTS[word]
    if word in ZABBIX_UTILS_FUNCS:
        return ZABBIX_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZABBIX_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZABBIX_UTILS_TOKEN.sub(_zabbix_utils_replace, text)
