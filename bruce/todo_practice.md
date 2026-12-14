# Python amaliyoti: Todo List

**14 ta mashq + 1 bonus · Metodlar eslatmasi**

Konstantalar, funksiyalar, obyekt (`dict`), `list`, `set` va `class` bilan bitta todo list ilovasini bosqichma-bosqich yasaymiz. Har bir mashq oldingisidan foydalanadi.

> Mashqlarni `todo_practice.py` faylida yeching: har bir `pass` o‘rniga o‘z kodingizni yozing. Keyin `python3 todo_practice.py` ni ishga tushiring, pastda ✅/❌ va `Natija: 14/14` chiqadi (`npm run train` kabi). Avval AI’siz yozing.

## A. Konstantalar

### 01. Konstantalarni yarating

Quyidagi konstantalarni yarating. Konstanta nomi **KATTA_HARF** bilan yoziladi, bu boshqa dasturchiga “bu qiymatni o‘zgartirma” degan belgi. Python buni majburlamaydi, bu kelishuv.

| Nom                | Qiymat                          | Turi    |
| ------------------ | ------------------------------- | ------- |
| `MAX_TASKS`        | `5`                             | `int`   |
| `PRIORITIES`       | `("past", "o'rta", "yuqori")`   | `tuple` |
| `DEFAULT_PRIORITY` | `"o'rta"`                       | `str`   |
| `DONE_ICON`        | `"✅"`                          | `str`   |
| `TODO_ICON`        | `"⬜"`                          | `str`   |

---

### 02. Ustuvorlik to‘g‘rimi?

`ustuvorlik_togrimi(ustuvorlik)` funksiyasini yozing. Qiymat `PRIORITIES` ichida bo‘lsa `True`, aks holda `False` qaytarsin. Bitta qator yetadi.

```python
ustuvorlik_togrimi("yuqori")       # True
ustuvorlik_togrimi("shoshilinch")  # False
```

---

## B. Funksiyalar

### 03. Belgi tanlash

`belgi(bajarildi)` funksiyasini yozing. `True` bo‘lsa `DONE_ICON`, `False` bo‘lsa `TODO_ICON` qaytarsin. Belgilarni qo‘lda yozmang, konstantani ishlating.

```python
belgi(True)   # "✅"
belgi(False)  # "⬜"
```

---

### 04. Vazifa matni (default parametr)

`vazifa_matni(nom, bajarildi=False)` funksiyasini yozing. Natija `"<belgi> <nom>"` ko‘rinishida bo‘lsin. 03-mashqdagi `belgi()` ni chaqiring va f-string ishlating.

```python
vazifa_matni("Kitob o'qish")  # "⬜ Kitob o'qish"
vazifa_matni("Python", True)  # "✅ Python"
```

---

### 05. Nomni tozalash

`nomni_tozala(nom)` funksiyasini yozing. Ikki chetdagi bo‘sh joyni olib tashlang va birinchi harfni katta qiling.

```python
nomni_tozala("   python darsi  ")  # "Python darsi"
nomni_tozala("   ")                # ""
```

---

## C. Obyekt (`dict`) va ro‘yxat

Bitta vazifa bitta `dict`:

```python
{"nom": "Kitob", "ustuvorlik": "yuqori", "bajarildi": False}
```

### 06. Vazifa yaratish

`vazifa_yarat(nom, ustuvorlik=None)` funksiyasini yozing. Nomni `nomni_tozala()` bilan tozalang. Ustuvorlik berilmagan yoki noto‘g‘ri bo‘lsa, `DEFAULT_PRIORITY` ishlating. `"bajarildi"` doim `False` bilan boshlanadi.

```python
vazifa_yarat(" kitob ", "yuqori")
# {"nom": "Kitob", "ustuvorlik": "yuqori", "bajarildi": False}

vazifa_yarat("sport")
# {"nom": "Sport", "ustuvorlik": "o'rta", "bajarildi": False}

vazifa_yarat("uy", "juda zarur")
# {"nom": "Uy", "ustuvorlik": "o'rta", "bajarildi": False}
```

---

### 07. Ro‘yxatga qo‘shish

`qosh(vazifalar, nom, ustuvorlik=None)` funksiyasini yozing. `vazifa_yarat()` bilan `dict` yasab, ro‘yxat oxiriga qo‘shing va `True` qaytaring. Nom bo‘sh bo‘lsa **yoki** ro‘yxatda allaqachon `MAX_TASKS` ta vazifa bo‘lsa, hech narsa qo‘shmang va `False` qaytaring.

```python
v = []
qosh(v, "kitob")  # True   -> len(v) == 1
qosh(v, "   ")    # False  -> len(v) == 1
# yana 4 ta qo'shildi -> len(v) == 5
qosh(v, "ortiqcha")  # False
```

---

### 08. Bajarildi deb belgilash

`bajarildi_qil(vazifalar, nom)` funksiyasini yozing. Nomi mos kelgan **birinchi** vazifaning `"bajarildi"` qiymatini `True` qiling va `True` qaytaring. Topilmasa `False`. Katta-kichik harf farq qilmasin.

```python
bajarildi_qil(v, "KITOB")   # True
bajarildi_qil(v, "suzish")  # False
```

---

### 09. Qolgan vazifalar soni

`qolganlar_soni(vazifalar)` funksiyasini yozing. Bajarilmagan vazifalarni sanang. `"bajarildi"` kaliti yo‘q vazifa bajarilmagan hisoblanadi.

```python
qolganlar_soni([{"nom": "A", "bajarildi": True}, {"nom": "B"}])  # 1
qolganlar_soni([])  # 0
```

---

### 10. Ustuvorlik bo‘yicha guruhlash

`guruhla(vazifalar)` funksiyasini yozing. Natija `{ustuvorlik: [nomlar]}` ko‘rinishidagi `dict`. Nomlar dastlabki tartibda. Faqat kamida bitta vazifasi bor ustuvorliklar chiqsin.

```python
guruhla([
    {"nom": "Kitob", "ustuvorlik": "yuqori", "bajarildi": False},
    {"nom": "Sport", "ustuvorlik": "past", "bajarildi": True},
    {"nom": "Kod", "ustuvorlik": "yuqori", "bajarildi": False},
])
# {"yuqori": ["Kitob", "Kod"], "past": ["Sport"]}

guruhla([])  # {}
```

---

### 11. Takroriy nomlar (`set`)

`takroriy_nomlar(vazifalar)` funksiyasini yozing. Ikki va undan ko‘p marta uchragan nomlarni kichik harfda `set` qilib qaytaring. Ikkita `set` ishlating: `korilgan` va `takror`.

```python
takroriy_nomlar([{"nom": "Kod"}, {"nom": "Sport"}, {"nom": "kod"}])  # {"kod"}
takroriy_nomlar([{"nom": "A"}])  # set()
```

---

## D. Class

### 12. `Task` classi

`Task` classini yozing.

- `__init__(self, nom, ustuvorlik=None)`: `self.nom`, `self.ustuvorlik` (berilmasa `DEFAULT_PRIORITY`), `self.bajarildi = False`
- `bajar(self)`: `self.bajarildi` ni `True` qiladi
- `matn(self)`: `"<belgi> [<ustuvorlik>] <nom>"` qaytaradi, `belgi()` ni ishlating

```python
t = Task("Kitob", "yuqori")
t.matn()   # "⬜ [yuqori] Kitob"
t.bajar()
t.matn()   # "✅ [yuqori] Kitob"
Task("Sport").ustuvorlik  # "o'rta"
```

---

### 13. `TodoList` classi

`TodoList` classini yozing. Ichida `Task` obyektlari ro‘yxati saqlanadi.

- `__init__(self, egasi)`: `self.egasi`, `self.vazifalar = []`
- `qosh(self, nom, ustuvorlik=None)`: `MAX_TASKS` ga yetgan bo‘lsa `None`; aks holda `Task` yaratib, qo‘shib, o‘sha `Task` ni qaytaradi
- `bajar(self, nom)`: nomi mos `Task` ning `bajar()` metodini chaqiradi; topilsa `True`, aks holda `False`
- `hisobot(self)`: `"BRUCE: 1/3 bajarildi"` ko‘rinishidagi matn

```python
todo = TodoList("BRUCE")
todo.qosh("Kitob", "yuqori")
todo.qosh("Sport")
todo.qosh("Kod")
todo.bajar("Sport")   # True
todo.bajar("Suzish")  # False
todo.hisobot()        # "BRUCE: 1/3 bajarildi"
```

---

### 14. Meros: `DeadlineTask(Task)`

`Task` dan meros oluvchi `DeadlineTask` classini yozing. Qo‘shimcha maydon: `muddat`. `__init__` ichida `super().__init__(...)` ni chaqiring. `matn()` ni qayta yozing (override) va oxiriga muddatni qo‘shing. Ota classning `matn()` ini `super().matn()` bilan qayta ishlating.

```python
d = DeadlineTask("Hisobot", "20.12", "yuqori")
d.matn()                  # "⬜ [yuqori] Hisobot (muddat: 20.12)"
isinstance(d, Task)       # True
```

---

### 15. Bonus: `chop_et()`

`TodoList` ga `chop_et()` metodini qo‘shing. U butun ro‘yxatni raqamlab chiqarsin. `enumerate()` sizga yordam beradi. Bu mashq avtomatik tekshirilmaydi.

```text
=== BRUCE ===
1. ⬜ [yuqori] Kitob
2. ✅ [o'rta] Sport
3. ⬜ [o'rta] Kod
BRUCE: 1/3 bajarildi
```

---

## Eslatma: metodlar va sintaksis

### Matn, ro‘yxat, lug‘at, to‘plam

| Metod / sintaksis      | Nima qiladi?                                                   | Misol                                   |
| ---------------------- | -------------------------------------------------------------- | --------------------------------------- |
| `str.strip()`          | Ikki chetdagi bo‘sh joyni olib tashlaydi.                      | `"  a ".strip()` → `"a"`                |
| `str.capitalize()`     | Birinchi harfni katta, qolganini kichik qiladi.                | `"kod"` → `"Kod"`                       |
| `str.lower()`          | Hammasini kichik harfga o‘tkazadi. Taqqoslashda qulay.         | `"KOD".lower()` → `"kod"`               |
| `f"..."`               | Matn ichiga qiymat qo‘yadi (JS: `` `${x}` ``).                 | `f"{nom}: {soni}"`                      |
| `x in tuple/list/dict` | Element bormi? `dict` da kalitni tekshiradi.                   | `"past" in PRIORITIES` → `True`         |
| `list.append()`        | Ro‘yxat oxiriga qo‘shadi.                                      | `vazifalar.append(v)`                   |
| `len()`                | Elementlar soni.                                               | `len(vazifalar)`                        |
| `enumerate(r, start=1)`| Indeks va elementni birga beradi.                              | `for i, v in enumerate(r, start=1):`    |
| `dict.get(k, standart)`| Kalit yo‘q bo‘lsa standart qiymat qaytaradi.                   | `v.get("bajarildi", False)`             |
| `d[k] = qiymat`        | Kalit qo‘shadi yoki yangilaydi.                                | `natija["past"] = []`                   |
| `set()` / `set.add()`  | Bo‘sh to‘plam / element qo‘shish. Takrorlar saqlanmaydi.       | `korilgan.add("kod")`                   |

### Class

| Sintaksis                   | Ma’nosi                                                      |
| --------------------------- | ------------------------------------------------------------ |
| `class Task:`               | Yangi class (JS: `class Task {}`)                            |
| `def __init__(self, ...):`  | Konstruktor, obyekt yaratilganda ishlaydi (JS: `constructor`)|
| `self.nom = nom`            | Obyekt maydoni (JS: `this.nom = nom`)                        |
| `Task("Kitob")`             | Obyekt yaratish, `new` kerak emas                            |
| `class B(A):`               | Meros (JS: `class B extends A`)                              |
| `super().__init__(...)`     | Ota class konstruktorini chaqirish                           |
| `super().matn()`            | Ota class metodini chaqirish                                 |
| `isinstance(obj, Task)`     | Obyekt shu classdanmi (yoki undan meros olganmi)?            |

> **Ko‘zdan qochadigan joylar**
>
> - Har bir metodning birinchi parametri `self`. `def bajar():` yozsangiz, chaqirganda `TypeError` chiqadi.
> - Funksiya `return` qilmasa `None` qaytaradi. `print()` bilan `return` bir xil emas: tekshiruv `return` qilinganni ko‘radi.
> - Default parametrga `[]` qo‘ymang (`def f(r=[])`), ro‘yxat barcha chaqiruvlarda umumiy bo‘lib qoladi. `None` qo‘yib, ichida yarating.
> - `dict` va `list` o‘zgaruvchan (mutable): funksiya ichida `vazifa["bajarildi"] = True` qilsangiz, tashqaridagi ro‘yxat ham o‘zgaradi.
> - `"Kod" == "kod"` → `False`. Taqqoslashdan oldin ikkalasini `.lower()` qiling.

> ✦ _by BRUCE (Rafael uslubida)_
