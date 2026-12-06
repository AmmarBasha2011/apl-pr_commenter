"""مولّد تلقائياً — مكتبة pr_commenter لـ APL.

مكتبة pr_commenter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pr_commenter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PR_COMMENTER_FUNCS = {
    "بر_كومينتير_جرافقل_كلينت": "pr_commenter.GraphqlClient",
    "بر_كومينتير_جرافقل_كلينت_مينيميز_كومينت": "pr_commenter.GraphqlClient.minimize_comment",
    "بر_كومينتير_جرافقل_كلينت_هل_مينيميزيد": "pr_commenter.GraphqlClient.is_minimized",
    "بر_كومينتير_جلب_بر_اند_وسير": "pr_commenter.get_pr_and_user",
    "بر_كومينتير_ريندير": "pr_commenter.render",
    "بر_كومينتير_سيتوب_لوجير": "pr_commenter.setup_logger",
    "بر_كومينتير_مين": "pr_commenter.main",
}

PR_COMMENTER_CONSTS = {
}

IMPORT_MODULES = ['pr_commenter']
IMPORT_CHECK = r"(?<![\w.])(?:pr_commenter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PR_COMMENTER_HELP = [
    "# pr_commenter - مكتبة pr_commenter للغة APL",
]

_PR_COMMENTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pr_commenter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PR_COMMENTER_CONSTS:
        return PR_COMMENTER_CONSTS[word]
    if word in PR_COMMENTER_FUNCS:
        return PR_COMMENTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PR_COMMENTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PR_COMMENTER_TOKEN.sub(_pr_commenter_replace, text)
