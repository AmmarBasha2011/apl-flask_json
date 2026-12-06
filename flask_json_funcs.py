"""مولّد تلقائياً — مكتبة flask_json لـ APL.

مكتبة flask_json للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_json، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_JSON_FUNCS = {
    "فلاسك_جسون_اس_جسون": "flask_json.as_json",
    "فلاسك_جسون_اس_جسون_ب": "flask_json.as_json_p",
    "فلاسك_جسون_جسون_خطأ": "flask_json.JsonError",
    "فلاسك_جسون_جسون_ريسبونس": "flask_json.json_response",
    "فلاسك_جسون_فلاسك_JSON": "flask_json.FlaskJSON",
    "فلاسك_جسون_فلاسك_JSON_بروفيدير": "flask_json.FlaskJSONProvider",
    "فلاسك_جسون_فلاسك_JSON_بروفيدير_افتراضي": "flask_json.FlaskJSONProvider.default",
    "فلاسك_جسون_فلاسك_JSON_خطأ_هاندلير": "flask_json.FlaskJSON.error_handler",
    "فلاسك_جسون_فلاسك_JSON_ريكويست": "flask_json.FlaskJSONRequest",
    "فلاسك_جسون_فلاسك_JSON_ريكويست_عند_جسون_لودينج_فيليد": "flask_json.FlaskJSONRequest.on_json_loading_failed",
    "فلاسك_جسون_فلاسك_JSON_ينفاليد_جسون_خطأ": "flask_json.FlaskJSON.invalid_json_error",
    "فلاسك_جسون_فلاسك_JSON_ينكودير": "flask_json.FlaskJSON.encoder",
    "فلاسك_جسون_فلاسك_JSON_ينيت_اب": "flask_json.FlaskJSON.init_app",
}

FLASK_JSON_CONSTS = {
}

IMPORT_MODULES = ['flask_json']
IMPORT_CHECK = r"(?<![\w.])(?:flask_json)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_JSON_HELP = [
    "# flask_json - مكتبة flask_json للغة APL",
]

_FLASK_JSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_json_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_JSON_CONSTS:
        return FLASK_JSON_CONSTS[word]
    if word in FLASK_JSON_FUNCS:
        return FLASK_JSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_JSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_JSON_TOKEN.sub(_flask_json_replace, text)
