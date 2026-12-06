"""مولّد تلقائياً — مكتبة pytrie لـ APL.

مكتبة pytrie للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytrie، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTRIE_FUNCS = {
    "بيتري_NULL": "pytrie.NULL",
    "بيتري_تري": "pytrie.Trie",
    "بيتري_تري_الأطول_بريفيكس": "pytrie.Trie.longest_prefix",
    "بيتري_تري_الأطول_بريفيكس_عنصر": "pytrie.Trie.longest_prefix_item",
    "بيتري_تري_الأطول_بريفيكس_قيمة": "pytrie.Trie.longest_prefix_value",
    "بيتري_تري_امسح": "pytrie.Trie.clear",
    "بيتري_تري_انسخ": "pytrie.Trie.copy",
    "بيتري_تري_تكرار_بريفيكس_عناصر": "pytrie.Trie.iter_prefix_items",
    "بيتري_تري_تكرار_بريفيكس_قيم": "pytrie.Trie.iter_prefix_values",
    "بيتري_تري_تكرار_بريفيكسيس": "pytrie.Trie.iter_prefixes",
    "بيتري_تري_عناصر": "pytrie.Trie.items",
    "بيتري_تري_فرومكيس": "pytrie.Trie.fromkeys",
    "بيتري_تري_قيم": "pytrie.Trie.values",
    "بيتري_تري_مفاتيح": "pytrie.Trie.keys",
    "بيتري_تري_يتيرفالويس": "pytrie.Trie.itervalues",
    "بيتري_تري_يتيركيس": "pytrie.Trie.iterkeys",
    "بيتري_تري_يتيريتيمس": "pytrie.Trie.iteritems",
    "بيتري_مرتب_تري": "pytrie.SortedTrie",
    "بيتري_مرتب_نص_تري": "pytrie.SortedStringTrie",
    "بيتري_نص_تري": "pytrie.StringTrie",
    "بيتري_نص_تري_مفتاح_فاكتوري": "pytrie.StringTrie.KeyFactory",
    "بيتري_نود": "pytrie.Node",
}

PYTRIE_CONSTS = {
}

IMPORT_MODULES = ['pytrie']
IMPORT_CHECK = r"(?<![\w.])(?:pytrie)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTRIE_HELP = [
    "# pytrie - مكتبة pytrie للغة APL",
]

_PYTRIE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytrie_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTRIE_CONSTS:
        return PYTRIE_CONSTS[word]
    if word in PYTRIE_FUNCS:
        return PYTRIE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTRIE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTRIE_TOKEN.sub(_pytrie_replace, text)
