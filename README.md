# مكتبة zabbix_utils للغة APL

مكتبة zabbix_utils للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `zabbix_utils`.

## التثبيت

```
عمار مكتبة تحميل zabbix_utils
```

أو من داخل مشروعك:

```apl
استورد zabbix_utils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `zabbix_utils`، فلازم تكون متسطبة:

```
pip install zabbix_utils
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 52، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `زابيكس_وتيلس_أنواع_API_فيرسيون` | `zabbix_utils.types.APIVersion` | دالة |
| `زابيكس_وتيلس_أنواع_API_فيرسيون_هل_لتس` | `zabbix_utils.types.APIVersion.is_lts` | دالة |
| `زابيكس_وتيلس_أنواع_اجينت_ريسبونس` | `zabbix_utils.types.AgentResponse` | دالة |
| `زابيكس_وتيلس_أنواع_ترابير_ريسبونس` | `zabbix_utils.types.TrapperResponse` | دالة |
| `زابيكس_وتيلس_أنواع_ترابير_ريسبونس_أضف` | `zabbix_utils.types.TrapperResponse.add` | دالة |
| `زابيكس_وتيلس_أنواع_ترابير_ريسبونس_بارس` | `zabbix_utils.types.TrapperResponse.parse` | دالة |
| `زابيكس_وتيلس_أنواع_عنصر_قيمة` | `zabbix_utils.types.ItemValue` | دالة |
| `زابيكس_وتيلس_أنواع_عنصر_قيمة_إلى_جسون` | `zabbix_utils.types.ItemValue.to_json` | دالة |
| `زابيكس_وتيلس_أنواع_كلوستير` | `zabbix_utils.types.Cluster` | دالة |
| `زابيكس_وتيلس_أنواع_نود` | `zabbix_utils.types.Node` | دالة |
| `زابيكس_وتيلس_ابي_API_وبجيكت` | `zabbix_utils.api.APIObject` | دالة |
| `زابيكس_وتيلس_ابي_زابيكس_API` | `zabbix_utils.api.ZabbixAPI` | دالة |
| `زابيكس_وتيلس_ابي_زابيكس_API_ابي_فيرسيون` | `zabbix_utils.api.ZabbixAPI.api_version` | دالة |
| `زابيكس_وتيلس_ابي_زابيكس_API_تشيك_اوث` | `zabbix_utils.api.ZabbixAPI.check_auth` | دالة |
| `زابيكس_وتيلس_ابي_زابيكس_API_سيند_ابي_ريكويست` | `zabbix_utils.api.ZabbixAPI.send_api_request` | دالة |
| `زابيكس_وتيلس_ابي_زابيكس_API_لوجاوت` | `zabbix_utils.api.ZabbixAPI.logout` | دالة |
| `زابيكس_وتيلس_ابي_زابيكس_API_لوجين` | `zabbix_utils.api.ZabbixAPI.login` | دالة |
| `زابيكس_وتيلس_جيتير_جيتير` | `zabbix_utils.getter.Getter` | دالة |
| `زابيكس_وتيلس_جيتير_جيتير_جلب` | `zabbix_utils.getter.Getter.get` | دالة |
| `زابيكس_وتيلس_سيندير_سيندير` | `zabbix_utils.sender.Sender` | دالة |
| `زابيكس_وتيلس_سيندير_سيندير_سيند` | `zabbix_utils.sender.Sender.send` | دالة |
| `زابيكس_وتيلس_سيندير_سيندير_سيند_قيمة` | `zabbix_utils.sender.Sender.send_value` | دالة |
| `زابيكس_وتيلس_كومون_زابيكس_بروتوكول` | `zabbix_utils.common.ZabbixProtocol` | دالة |
| `زابيكس_وتيلس_كومون_زابيكس_بروتوكول_إنشاء_باكيت` | `zabbix_utils.common.ZabbixProtocol.create_packet` | دالة |
| `زابيكس_وتيلس_كومون_زابيكس_بروتوكول_بارس_اسينك_باكيت` | `zabbix_utils.common.ZabbixProtocol.parse_async_packet` | دالة |
| `زابيكس_وتيلس_كومون_زابيكس_بروتوكول_بارس_تزامن_باكيت` | `zabbix_utils.common.ZabbixProtocol.parse_sync_packet` | دالة |
| `زابيكس_وتيلس_كومون_زابيكس_بروتوكول_ريسيف_باكيت` | `zabbix_utils.common.ZabbixProtocol.receive_packet` | دالة |
| `زابيكس_وتيلس_كومون_مودول_وتيلس` | `zabbix_utils.common.ModuleUtils` | دالة |
| `زابيكس_وتيلس_كومون_مودول_وتيلس_تشيك_ورل` | `zabbix_utils.common.ModuleUtils.check_url` | دالة |
| `زابيكس_وتيلس_كومون_مودول_وتيلس_ماسك_سيكريت` | `zabbix_utils.common.ModuleUtils.mask_secret` | دالة |
| `زابيكس_وتيلس_كومون_مودول_وتيلس_هيد_بريفات` | `zabbix_utils.common.ModuleUtils.hide_private` | دالة |
| `زابيكس_وتيلس_لوجير_سينسيتيف_صفّي` | `zabbix_utils.logger.SensitiveFilter` | دالة |
| `زابيكس_وتيلس_لوجير_سينسيتيف_صفّي_صفّي` | `zabbix_utils.logger.SensitiveFilter.filter` | دالة |
| `زابيكس_وتيلس_لوجير_يمبتي_هاندلير` | `zabbix_utils.logger.EmptyHandler` | دالة |
| `زابيكس_وتيلس_لوجير_يمبتي_هاندلير_يميت` | `zabbix_utils.logger.EmptyHandler.emit` | دالة |
| `زابيكس_وتيلس_يكسيبتيونس_API_ريكويست_خطأ` | `zabbix_utils.exceptions.APIRequestError` | دالة |
| `زابيكس_وتيلس_يكسيبتيونس_API_نوت_سوبورتيد` | `zabbix_utils.exceptions.APINotSupported` | دالة |
| `زابيكس_وتيلس_يكسيبتيونس_بروسيسينج_خطأ` | `zabbix_utils.exceptions.ProcessingError` | دالة |
| `زابيكس_وتيلس_يكسيبتيونس_مودول_أساس_استثناء` | `zabbix_utils.exceptions.ModuleBaseException` | دالة |
| `زابيكس_وتيلس_يوبي_API_وبجيكت` | `zabbix_utils.aioapi.APIObject` | دالة |
| `زابيكس_وتيلس_يوبي_اسينك_زابيكس_API` | `zabbix_utils.aioapi.AsyncZabbixAPI` | دالة |
| `زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_ابي_فيرسيون` | `zabbix_utils.aioapi.AsyncZabbixAPI.api_version` | دالة |
| `زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_تشيك_اوث` | `zabbix_utils.aioapi.AsyncZabbixAPI.check_auth` | دالة |
| `زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_سيند_اسينك_ريكويست` | `zabbix_utils.aioapi.AsyncZabbixAPI.send_async_request` | دالة |
| `زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_سيند_تزامن_ريكويست` | `zabbix_utils.aioapi.AsyncZabbixAPI.send_sync_request` | دالة |
| `زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_لوجاوت` | `zabbix_utils.aioapi.AsyncZabbixAPI.logout` | دالة |
| `زابيكس_وتيلس_يوبي_اسينك_زابيكس_API_لوجين` | `zabbix_utils.aioapi.AsyncZabbixAPI.login` | دالة |
| `زابيكس_وتيلس_يوجيتير_اسينك_جيتير` | `zabbix_utils.aiogetter.AsyncGetter` | دالة |
| `زابيكس_وتيلس_يوجيتير_اسينك_جيتير_جلب` | `zabbix_utils.aiogetter.AsyncGetter.get` | دالة |
| `زابيكس_وتيلس_يوسيندير_اسينك_سيندير` | `zabbix_utils.aiosender.AsyncSender` | دالة |
| `زابيكس_وتيلس_يوسيندير_اسينك_سيندير_سيند` | `zabbix_utils.aiosender.AsyncSender.send` | دالة |
| `زابيكس_وتيلس_يوسيندير_اسينك_سيندير_سيند_قيمة` | `zabbix_utils.aiosender.AsyncSender.send_value` | دالة |
| `زابيكس_وتيلس_كومون_زابيكس_بروتوكول_زابيكس_بروتوكول` | `zabbix_utils.common.ZabbixProtocol.ZABBIX_PROTOCOL` | ثابت |
| `زابيكس_وتيلس_كومون_زابيكس_بروتوكول_هيدير_SIZE` | `zabbix_utils.common.ZabbixProtocol.HEADER_SIZE` | ثابت |
| `زابيكس_وتيلس_كومون_مودول_وتيلس_جسونربك_FILE` | `zabbix_utils.common.ModuleUtils.JSONRPC_FILE` | ثابت |
| `زابيكس_وتيلس_كومون_مودول_وتيلس_هيدينج_MASK` | `zabbix_utils.common.ModuleUtils.HIDING_MASK` | ثابت |
