# مكتبة pytrie للغة APL

مكتبة pytrie للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytrie`.

## التثبيت

```
عمار مكتبة تحميل pytrie
```

أو من داخل مشروعك:

```apl
استورد pytrie
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytrie`، فلازم تكون متسطبة:

```
pip install PyTrie
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 22، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتري_NULL` | `pytrie.NULL` | دالة |
| `بيتري_تري` | `pytrie.Trie` | دالة |
| `بيتري_تري_الأطول_بريفيكس` | `pytrie.Trie.longest_prefix` | دالة |
| `بيتري_تري_الأطول_بريفيكس_عنصر` | `pytrie.Trie.longest_prefix_item` | دالة |
| `بيتري_تري_الأطول_بريفيكس_قيمة` | `pytrie.Trie.longest_prefix_value` | دالة |
| `بيتري_تري_امسح` | `pytrie.Trie.clear` | دالة |
| `بيتري_تري_انسخ` | `pytrie.Trie.copy` | دالة |
| `بيتري_تري_تكرار_بريفيكس_عناصر` | `pytrie.Trie.iter_prefix_items` | دالة |
| `بيتري_تري_تكرار_بريفيكس_قيم` | `pytrie.Trie.iter_prefix_values` | دالة |
| `بيتري_تري_تكرار_بريفيكسيس` | `pytrie.Trie.iter_prefixes` | دالة |
| `بيتري_تري_عناصر` | `pytrie.Trie.items` | دالة |
| `بيتري_تري_فرومكيس` | `pytrie.Trie.fromkeys` | دالة |
| `بيتري_تري_قيم` | `pytrie.Trie.values` | دالة |
| `بيتري_تري_مفاتيح` | `pytrie.Trie.keys` | دالة |
| `بيتري_تري_يتيرفالويس` | `pytrie.Trie.itervalues` | دالة |
| `بيتري_تري_يتيركيس` | `pytrie.Trie.iterkeys` | دالة |
| `بيتري_تري_يتيريتيمس` | `pytrie.Trie.iteritems` | دالة |
| `بيتري_مرتب_تري` | `pytrie.SortedTrie` | دالة |
| `بيتري_مرتب_نص_تري` | `pytrie.SortedStringTrie` | دالة |
| `بيتري_نص_تري` | `pytrie.StringTrie` | دالة |
| `بيتري_نص_تري_مفتاح_فاكتوري` | `pytrie.StringTrie.KeyFactory` | دالة |
| `بيتري_نود` | `pytrie.Node` | دالة |
