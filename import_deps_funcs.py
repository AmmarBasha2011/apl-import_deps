"""مولّد تلقائياً — مكتبة import_deps لـ APL.

مكتبة import_deps للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية import_deps، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMPORT_DEPS_FUNCS = {
    "يمبورت_ديبس_جراف_توبولوجيكال_رتّب": "import_deps.graph.topological_sort",
    "يمبورت_ديبس_جراف_جلب_كل_يمبورتس": "import_deps.graph.get_all_imports",
    "يمبورت_ديبس_جراف_ديتيكت_سيكليس": "import_deps.graph.detect_cycles",
    "يمبورت_ديبس_جراف_رتّب_نتيجة": "import_deps.graph.SortResult",
    "يمبورت_ديبس_جراف_مودول_نتيجة": "import_deps.graph.ModuleResult",
    "يمبورت_ديبس_كور_است_ديفينيد_ناميس": "import_deps.core.ast_defined_names",
    "يمبورت_ديبس_كور_است_يمبورتس": "import_deps.core.ast_imports",
    "يمبورت_ديبس_كور_است_ينير_يمبورتس": "import_deps.core.ast_inner_imports",
    "يمبورت_ديبس_كور_بي_مودول": "import_deps.core.PyModule",
    "يمبورت_ديبس_كور_بي_مودول_بكج_مسار": "import_deps.core.PyModule.pkg_path",
    "يمبورت_ديبس_كور_بي_مودول_هل_بكج": "import_deps.core.PyModule.is_pkg",
    "يمبورت_ديبس_كور_مودول_ضبط": "import_deps.core.ModuleSet",
    "يمبورت_ديبس_كور_مودول_ضبط_جلب_يمبورتس": "import_deps.core.ModuleSet.get_imports",
    "يمبورت_ديبس_كور_مودول_ضبط_جلب_يمبورتس_ديتيليد": "import_deps.core.ModuleSet.get_imports_detailed",
    "يمبورت_ديبس_كور_مودول_ضبط_مود_يمبورتس": "import_deps.core.ModuleSet.mod_imports",
}

IMPORT_DEPS_CONSTS = {
}

IMPORT_MODULES = ['import_deps', 'import_deps.core', 'import_deps.graph']
IMPORT_CHECK = r"(?<![\w.])(?:import_deps)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMPORT_DEPS_HELP = [
    "# import_deps - مكتبة import_deps للغة APL",
]

_IMPORT_DEPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _import_deps_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMPORT_DEPS_CONSTS:
        return IMPORT_DEPS_CONSTS[word]
    if word in IMPORT_DEPS_FUNCS:
        return IMPORT_DEPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMPORT_DEPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMPORT_DEPS_TOKEN.sub(_import_deps_replace, text)
