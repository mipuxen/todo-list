# =====================================================================
# Todo List amaliyoti — BRUCE
# Todo List practice — BRUCE
#
# Mavzular / Topics: konstantalar, funksiyalar, obyekt (dict), class
# Ishga tushirish / Run:  python3 todo_practice.py
#
# Qoida / Rule: har bir `pass` o'rniga o'zing yoz. AI'siz!
#               Replace every `pass` with your own code. No AI!
# Pastdagi tekshiruv ✅/❌ ko'rsatadi (npm run train kabi).
# The checker at the bottom prints ✅/❌ (like `npm run train`).
# =====================================================================


# ---------------------------------------------------------------------
# A. KONSTANTALAR / CONSTANTS
# ---------------------------------------------------------------------

# 01. Konstantalarni yarat / Create the constants
# Nomlar KATTA_HARF bilan (UPPER_CASE) — bu "o'zgartirma" degani.
# UPPER_CASE names mean "do not change this value".
#
# MAX_TASKS        -> 5
# PRIORITIES       -> ("past", "o'rta", "yuqori")   # tuple
# DEFAULT_PRIORITY -> "o'rta"
# DONE_ICON        -> "✅"
# TODO_ICON        -> "⬜"

MAX_TASKS = None         # TODO
PRIORITIES = None        # TODO
DEFAULT_PRIORITY = None  # TODO
DONE_ICON = None         # TODO
TODO_ICON = None         # TODO


# 02. Ustuvorlik to'g'rimi? / Is the priority valid?
# ustuvorlik PRIORITIES ichida bo'lsa True, aks holda False.
# True if `ustuvorlik` is inside PRIORITIES, otherwise False.
#
# ustuvorlik_togrimi("yuqori")  # True
# ustuvorlik_togrimi("shoshilinch")  # False
def ustuvorlik_togrimi(ustuvorlik):
    pass


# ---------------------------------------------------------------------
# B. FUNKSIYALAR / FUNCTIONS
# ---------------------------------------------------------------------

# 03. Belgi tanlash / Pick an icon
# bajarildi True bo'lsa DONE_ICON, aks holda TODO_ICON qaytar.
# Return DONE_ICON if `bajarildi` is True, else TODO_ICON.
#
# belgi(True)   # "✅"
# belgi(False)  # "⬜"
def belgi(bajarildi):
    pass


# 04. Vazifa matni (default parametr) / Task text (default parameter)
# bajarildi berilmasa False bo'lsin. Natija: "<belgi> <nom>"
# `bajarildi` defaults to False. Result: "<icon> <name>"
#
# vazifa_matni("Kitob o'qish")        # "⬜ Kitob o'qish"
# vazifa_matni("Python", True)        # "✅ Python"
def vazifa_matni(nom, bajarildi=False):
    pass


# 05. Nomni tozalash / Clean the name
# Ikki chetdagi bo'sh joyni olib tashla va birinchi harfni katta qil.
# Strip spaces from both ends and capitalize the first letter.
#
# nomni_tozala("   python darsi  ")  # "Python darsi"
# nomni_tozala("   ")                # ""
def nomni_tozala(nom):
    pass


# ---------------------------------------------------------------------
# C. OBYEKT (dict) + RO'YXAT (list) / OBJECTS (dict) + LISTS
# Bitta vazifa = dict:  {"nom": "...", "ustuvorlik": "...", "bajarildi": False}
# One task = a dict like the one above.
# ---------------------------------------------------------------------

# 06. Vazifa yaratish / Create a task dict
# Nomni nomni_tozala() bilan tozala. Ustuvorlik noto'g'ri bo'lsa
# DEFAULT_PRIORITY ishlat. bajarildi doim False bilan boshlanadi.
# Clean the name with nomni_tozala(). If priority is invalid, use
# DEFAULT_PRIORITY. `bajarildi` always starts as False.
#
# vazifa_yarat(" kitob ", "yuqori")
#   # {"nom": "Kitob", "ustuvorlik": "yuqori", "bajarildi": False}
# vazifa_yarat("sport")
#   # {"nom": "Sport", "ustuvorlik": "o'rta", "bajarildi": False}
# vazifa_yarat("uy", "juda zarur")
#   # {"nom": "Uy", "ustuvorlik": "o'rta", "bajarildi": False}
def vazifa_yarat(nom, ustuvorlik=None):
    # Maslahat / Hint: ustuvorlik None bo'lishi mumkin.
    pass


# 07. Ro'yxatga qo'shish / Add to the list
# vazifa_yarat() bilan dict yasab, vazifalar ro'yxatiga qo'sh.
# Qo'shma (False qaytar), agar: nom bo'sh bo'lsa YOKI ro'yxatda
# allaqachon MAX_TASKS ta vazifa bo'lsa. Qo'shilsa True qaytar.
# Build a dict with vazifa_yarat() and append it. Return False (and
# don't add) if the name is empty OR the list already has MAX_TASKS.
#
# v = []
# qosh(v, "kitob")    # True   -> len(v) == 1
# qosh(v, "   ")      # False  -> len(v) == 1
def qosh(vazifalar, nom, ustuvorlik=None):
    pass


# 08. Bajarildi deb belgilash / Mark as done
# Nomi mos kelgan birinchi vazifaning "bajarildi"sini True qil va True
# qaytar. Topilmasa False. Katta-kichik harf farq qilmasin (.lower()).
# Set "bajarildi" to True on the first task with that name, return True.
# Not found -> False. Ignore upper/lower case.
#
# bajarildi_qil(v, "KITOB")   # True
# bajarildi_qil(v, "suzish")  # False
def bajarildi_qil(vazifalar, nom):
    pass


# 09. Qolgan vazifalar soni / Remaining tasks count
# "bajarildi" False bo'lganlarni sana. Kalit bo'lmasa — bajarilmagan.
# Count tasks that are not done. Missing key = not done (.get()).
#
# qolganlar_soni([{"nom": "A", "bajarildi": True}, {"nom": "B"}])  # 1
def qolganlar_soni(vazifalar):
    pass


# 10. Ustuvorlik bo'yicha guruhlash / Group by priority
# {"ustuvorlik": [nomlar...]} ko'rinishidagi dict qaytar.
# Faqat kamida bitta vazifasi bor ustuvorliklar chiqsin.
# Return {priority: [names]}; only priorities that have tasks.
#
# guruhla([
#     {"nom": "Kitob", "ustuvorlik": "yuqori", "bajarildi": False},
#     {"nom": "Sport", "ustuvorlik": "past", "bajarildi": True},
#     {"nom": "Kod", "ustuvorlik": "yuqori", "bajarildi": False},
# ])
#   # {"yuqori": ["Kitob", "Kod"], "past": ["Sport"]}
def guruhla(vazifalar):
    pass


# 11. Takroriy nomlar (set) / Duplicate names (set)
# Ikki va undan ko'p marta uchragan nomlarni set qilib qaytar.
# Taqqoslash kichik harfda. Ikkita set ishlat: korilgan va takror.
# Return a set of names (lowercase) that appear 2+ times.
# Use two sets: `korilgan` (seen) and `takror` (duplicates).
#
# takroriy_nomlar([{"nom": "Kod"}, {"nom": "Sport"}, {"nom": "kod"}])
#   # {"kod"}
def takroriy_nomlar(vazifalar):
    pass


# ---------------------------------------------------------------------
# D. CLASS
# ---------------------------------------------------------------------

# 12. Task class
# __init__(self, nom, ustuvorlik=None):   # None bo'lsa -> DEFAULT_PRIORITY
#     self.nom = nom, self.ustuvorlik = ustuvorlik, self.bajarildi = False
# bajar(self)  -> self.bajarildi ni True qiladi / sets done to True
# matn(self)   -> "<belgi> [<ustuvorlik>] <nom>"   (belgi() ni ishlat)
#
# t = Task("Kitob", "yuqori")
# t.matn()   # "⬜ [yuqori] Kitob"
# t.bajar()
# t.matn()   # "✅ [yuqori] Kitob"
class Task:
    def __init__(self, nom, ustuvorlik=None):
        pass

    def bajar(self):
        pass

    def matn(self):
        pass


# 13. TodoList class
# __init__(self, egasi): self.egasi = egasi, self.vazifalar = []  (Task lar)
# qosh(self, nom, ustuvorlik=None)
#     -> MAX_TASKS ga yetgan bo'lsa None qaytar; aks holda Task yaratib,
#        ro'yxatga qo'shib, o'sha Task ni qaytar.
#     -> If MAX_TASKS reached return None; else create a Task, append it,
#        and return it.
# bajar(self, nom) -> nomi mos Task ni bajar(), topilsa True, aks holda False
# hisobot(self)    -> "BRUCE: 1/3 bajarildi"
#
# todo = TodoList("BRUCE")
# todo.qosh("Kitob", "yuqori")
# todo.qosh("Sport")
# todo.qosh("Kod")
# todo.bajar("Sport")   # True
# todo.hisobot()        # "BRUCE: 1/3 bajarildi"
class TodoList:
    def __init__(self, egasi):
        pass

    def qosh(self, nom, ustuvorlik=None):
        pass

    def bajar(self, nom):
        pass

    def hisobot(self):
        pass


# 14. Meros (inheritance) / Inheritance: DeadlineTask(Task)
# Task dan meros ol. Qo'shimcha: muddat (matn, masalan "20.12").
# super().__init__(...) ni chaqir. matn() ni qayta yoz (override):
# Inherit from Task. Extra field `muddat`. Call super().__init__().
# Override matn() to add the deadline at the end:
#
# d = DeadlineTask("Hisobot", "20.12", "yuqori")
# d.matn()   # "⬜ [yuqori] Hisobot (muddat: 20.12)"
class DeadlineTask(Task):
    def __init__(self, nom, muddat, ustuvorlik=None):
        pass

    def matn(self):
        pass


# 15. BONUS: TodoList ga chop_et() metodi qo'sh (o'zing yoz)
# BONUS: add a chop_et() method to TodoList that prints:
#
# === BRUCE ===
# 1. ⬜ [yuqori] Kitob
# 2. ✅ [o'rta] Sport
# 3. ⬜ [o'rta] Kod
# BRUCE: 1/3 bajarildi
# (Tekshiruvda yo'q — o'zing print qilib ko'r / not auto-checked)


# =====================================================================
# TEKSHIRUV / CHECKER — bu qismni o'zgartirma / don't edit below
# =====================================================================
def _check(raqam, fn):
    try:
        ok = fn()
    except Exception as xato:
        print(f"❌ {raqam}  xato / error: {type(xato).__name__}: {xato}")
        return False
    print(("✅ " if ok else "❌ ") + raqam)
    return bool(ok)


def tekshiruv():
    natijalar = [
        _check("01 konstantalar", lambda: MAX_TASKS == 5
               and PRIORITIES == ("past", "o'rta", "yuqori")
               and type(PRIORITIES) is tuple
               and DEFAULT_PRIORITY == "o'rta"
               and DONE_ICON == "✅" and TODO_ICON == "⬜"),
        _check("02 ustuvorlik_togrimi", lambda: ustuvorlik_togrimi("yuqori") is True
               and ustuvorlik_togrimi("shoshilinch") is False),
        _check("03 belgi", lambda: belgi(True) == "✅" and belgi(False) == "⬜"),
        _check("04 vazifa_matni", lambda: vazifa_matni("Kitob o'qish") == "⬜ Kitob o'qish"
               and vazifa_matni("Python", True) == "✅ Python"),
        _check("05 nomni_tozala", lambda: nomni_tozala("   python darsi  ") == "Python darsi"
               and nomni_tozala("   ") == ""),
        _check("06 vazifa_yarat", lambda:
               vazifa_yarat(" kitob ", "yuqori") == {"nom": "Kitob", "ustuvorlik": "yuqori", "bajarildi": False}
               and vazifa_yarat("sport") == {"nom": "Sport", "ustuvorlik": "o'rta", "bajarildi": False}
               and vazifa_yarat("uy", "juda zarur")["ustuvorlik"] == "o'rta"),
        _check("07 qosh", _test_qosh),
        _check("08 bajarildi_qil", _test_bajarildi_qil),
        _check("09 qolganlar_soni", lambda:
               qolganlar_soni([{"nom": "A", "bajarildi": True}, {"nom": "B"}]) == 1
               and qolganlar_soni([]) == 0),
        _check("10 guruhla", lambda: guruhla([
            {"nom": "Kitob", "ustuvorlik": "yuqori", "bajarildi": False},
            {"nom": "Sport", "ustuvorlik": "past", "bajarildi": True},
            {"nom": "Kod", "ustuvorlik": "yuqori", "bajarildi": False},
        ]) == {"yuqori": ["Kitob", "Kod"], "past": ["Sport"]} and guruhla([]) == {}),
        _check("11 takroriy_nomlar", lambda:
               takroriy_nomlar([{"nom": "Kod"}, {"nom": "Sport"}, {"nom": "kod"}]) == {"kod"}
               and takroriy_nomlar([{"nom": "A"}]) == set()),
        _check("12 Task", _test_task),
        _check("13 TodoList", _test_todolist),
        _check("14 DeadlineTask", lambda:
               DeadlineTask("Hisobot", "20.12", "yuqori").matn() == "⬜ [yuqori] Hisobot (muddat: 20.12)"
               and isinstance(DeadlineTask("A", "1.1"), Task)
               and DeadlineTask("A", "1.1").ustuvorlik == "o'rta"),
    ]
    print(f"\nNatija / Score: {sum(natijalar)}/{len(natijalar)}")


def _test_qosh():
    v = []
    if qosh(v, "kitob") is not True or len(v) != 1:
        return False
    if qosh(v, "   ") is not False or len(v) != 1:
        return False
    for nom in ["a", "b", "c", "d"]:
        qosh(v, nom)
    return len(v) == 5 and qosh(v, "ortiqcha") is False and len(v) == 5


def _test_bajarildi_qil():
    v = [{"nom": "Kitob", "ustuvorlik": "o'rta", "bajarildi": False}]
    return (bajarildi_qil(v, "KITOB") is True and v[0]["bajarildi"] is True
            and bajarildi_qil(v, "suzish") is False)


def _test_task():
    t = Task("Kitob", "yuqori")
    if t.matn() != "⬜ [yuqori] Kitob":
        return False
    t.bajar()
    return t.matn() == "✅ [yuqori] Kitob" and Task("Sport").ustuvorlik == "o'rta"


def _test_todolist():
    todo = TodoList("BRUCE")
    birinchi = todo.qosh("Kitob", "yuqori")
    todo.qosh("Sport")
    todo.qosh("Kod")
    if not isinstance(birinchi, Task) or todo.bajar("Sport") is not True:
        return False
    if todo.bajar("Suzish") is not False or todo.hisobot() != "BRUCE: 1/3 bajarildi":
        return False
    todo.qosh("D")
    todo.qosh("E")
    return todo.qosh("F") is None and len(todo.vazifalar) == 5


if __name__ == "__main__":
    tekshiruv()
