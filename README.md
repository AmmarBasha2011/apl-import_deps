Last updated: 2026-12-04

# مكتبة import_deps للغة APL

مكتبة import_deps للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `import_deps`.

## التثبيت

```
عمار مكتبة تحميل import_deps
```

أو من داخل مشروعك:

```apl
استورد import_deps
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `import_deps`، فلازم تكون متسطبة:

```
pip install import_deps
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 15، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يمبورت_ديبس_جراف_توبولوجيكال_رتّب` | `import_deps.graph.topological_sort` | دالة |
| `يمبورت_ديبس_جراف_جلب_كل_يمبورتس` | `import_deps.graph.get_all_imports` | دالة |
| `يمبورت_ديبس_جراف_ديتيكت_سيكليس` | `import_deps.graph.detect_cycles` | دالة |
| `يمبورت_ديبس_جراف_رتّب_نتيجة` | `import_deps.graph.SortResult` | دالة |
| `يمبورت_ديبس_جراف_مودول_نتيجة` | `import_deps.graph.ModuleResult` | دالة |
| `يمبورت_ديبس_كور_است_ديفينيد_ناميس` | `import_deps.core.ast_defined_names` | دالة |
| `يمبورت_ديبس_كور_است_يمبورتس` | `import_deps.core.ast_imports` | دالة |
| `يمبورت_ديبس_كور_است_ينير_يمبورتس` | `import_deps.core.ast_inner_imports` | دالة |
| `يمبورت_ديبس_كور_بي_مودول` | `import_deps.core.PyModule` | دالة |
| `يمبورت_ديبس_كور_بي_مودول_بكج_مسار` | `import_deps.core.PyModule.pkg_path` | دالة |
| `يمبورت_ديبس_كور_بي_مودول_هل_بكج` | `import_deps.core.PyModule.is_pkg` | دالة |
| `يمبورت_ديبس_كور_مودول_ضبط` | `import_deps.core.ModuleSet` | دالة |
| `يمبورت_ديبس_كور_مودول_ضبط_جلب_يمبورتس` | `import_deps.core.ModuleSet.get_imports` | دالة |
| `يمبورت_ديبس_كور_مودول_ضبط_جلب_يمبورتس_ديتيليد` | `import_deps.core.ModuleSet.get_imports_detailed` | دالة |
| `يمبورت_ديبس_كور_مودول_ضبط_مود_يمبورتس` | `import_deps.core.ModuleSet.mod_imports` | دالة |
