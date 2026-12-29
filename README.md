Last updated: 2026-12-25

# مكتبة gcop للغة APL

مكتبة gcop للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gcop`.

## التثبيت

```
عمار مكتبة تحميل gcop
```

أو من داخل مشروعك:

```apl
استورد gcop
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gcop`، فلازم تكون متسطبة:

```
pip install gcop
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 15، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إعداد_جكوب_إعداد` | `gcop.config.GcopConfig` | دالة |
| `مكتبة_إعداد_جكوب_إعداد_فروم_يامل` | `gcop.config.GcopConfig.from_yaml` | دالة |
| `مكتبة_إعداد_جلب_إعداد` | `gcop.config.get_config` | دالة |
| `مكتبة_إعداد_موديل_إعداد` | `gcop.config.ModelConfig` | دالة |
| `مكتبة_برومبت_جلب_كوميت_ينستركوتيون` | `gcop.prompt.get_commit_instrcution` | دالة |
| `مكتبة_جلب_فيرسيون` | `gcop.get_version` | دالة |
| `مكتبة_وتيلس_اقرأ_يامل` | `gcop.utils.read_yaml` | دالة |
| `مكتبة_وتيلس_تشيك_فيرسيون_حدّث` | `gcop.utils.check_version_update` | دالة |
| `مكتبة_وتيلس_جلب_افتراضي_ستوراج_مسار` | `gcop.utils.get_default_storage_path` | دالة |
| `مكتبة_وتيلس_جلب_ولد_افتراضي_ستوراج_مسار` | `gcop.utils.get_old_default_storage_path` | دالة |
| `مكتبة_وتيلس_فيرسيون_ميتاداتا` | `gcop.utils.VersionMetadata` | دالة |
| `مكتبة_وتيلس_فيرسيون_ميتاداتا_إلى_قاموس` | `gcop.utils.VersionMetadata.to_dict` | دالة |
| `مكتبة_وتيلس_فيرسيون_ميتاداتا_فروم_قاموس` | `gcop.utils.VersionMetadata.from_dict` | دالة |
| `مكتبة_وتيلس_كونفيرت_باكسلاشيس` | `gcop.utils.convert_backslashes` | دالة |
| `مكتبة_وتيلس_ميجرات_إعداد_يف_نيديد` | `gcop.utils.migrate_config_if_needed` | دالة |
