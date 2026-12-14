# =====================================================================
# JAVOBLAR / ANSWERS — avval o'zing yech, keyin solishtir!
# Solve it yourself first, then compare!
# (Bu faylni todo-list repoga push qilma / don't push this file)
# =====================================================================

# 01
MAX_TASKS = 5
PRIORITIES = ("past", "o'rta", "yuqori")
DEFAULT_PRIORITY = "o'rta"
DONE_ICON = "✅"
TODO_ICON = "⬜"


# 02 — `in` tuple ichida qidiradi / `in` searches the tuple
def ustuvorlik_togrimi(ustuvorlik):
    return ustuvorlik in PRIORITIES


# 03
def belgi(bajarildi):
    if bajarildi:
        return DONE_ICON
    return TODO_ICON


# 04 — f-string (JS: `${}`)
def vazifa_matni(nom, bajarildi=False):
    return f"{belgi(bajarildi)} {nom}"


# 05 — method chaining: strip() keyin capitalize()
def nomni_tozala(nom):
    return nom.strip().capitalize()


# 06
def vazifa_yarat(nom, ustuvorlik=None):
    if not ustuvorlik_togrimi(ustuvorlik):
        ustuvorlik = DEFAULT_PRIORITY
    return {"nom": nomni_tozala(nom), "ustuvorlik": ustuvorlik, "bajarildi": False}


# 07 — guard clause (JS'dagi kabi erta return / early return)
def qosh(vazifalar, nom, ustuvorlik=None):
    vazifa = vazifa_yarat(nom, ustuvorlik)
    if vazifa["nom"] == "" or len(vazifalar) >= MAX_TASKS:
        return False
    vazifalar.append(vazifa)
    return True


# 08 — dict mutable: o'zgarish ro'yxatda ham ko'rinadi
def bajarildi_qil(vazifalar, nom):
    for vazifa in vazifalar:
        if vazifa["nom"].lower() == nom.lower():
            vazifa["bajarildi"] = True
            return True
    return False


# 09
def qolganlar_soni(vazifalar):
    soni = 0
    for vazifa in vazifalar:
        if not vazifa.get("bajarildi", False):
            soni += 1
    return soni


# 10
def guruhla(vazifalar):
    natija = {}
    for vazifa in vazifalar:
        kalit = vazifa["ustuvorlik"]
        if kalit not in natija:
            natija[kalit] = []
        natija[kalit].append(vazifa["nom"])
    return natija


# 11
def takroriy_nomlar(vazifalar):
    korilgan = set()
    takror = set()
    for vazifa in vazifalar:
        nom = vazifa["nom"].lower()
        if nom in korilgan:
            takror.add(nom)
        korilgan.add(nom)
    return takror


# 12 — self = JS'dagi this
class Task:
    def __init__(self, nom, ustuvorlik=None):
        self.nom = nom
        self.ustuvorlik = ustuvorlik or DEFAULT_PRIORITY
        self.bajarildi = False

    def bajar(self):
        self.bajarildi = True

    def matn(self):
        return f"{belgi(self.bajarildi)} [{self.ustuvorlik}] {self.nom}"


# 13 — obyekt ichida obyektlar ro'yxati (composition)
class TodoList:
    def __init__(self, egasi):
        self.egasi = egasi
        self.vazifalar = []

    def qosh(self, nom, ustuvorlik=None):
        if len(self.vazifalar) >= MAX_TASKS:
            return None
        vazifa = Task(nom, ustuvorlik)
        self.vazifalar.append(vazifa)
        return vazifa

    def bajar(self, nom):
        for vazifa in self.vazifalar:
            if vazifa.nom.lower() == nom.lower():
                vazifa.bajar()
                return True
        return False

    def hisobot(self):
        bajarilgan = 0
        for vazifa in self.vazifalar:
            if vazifa.bajarildi:
                bajarilgan += 1
        return f"{self.egasi}: {bajarilgan}/{len(self.vazifalar)} bajarildi"

    # 15 BONUS
    def chop_et(self):
        print(f"=== {self.egasi} ===")
        for i, vazifa in enumerate(self.vazifalar, start=1):
            print(f"{i}. {vazifa.matn()}")
        print(self.hisobot())


# 14 — super() = ota class / parent class (JS: super(...))
class DeadlineTask(Task):
    def __init__(self, nom, muddat, ustuvorlik=None):
        super().__init__(nom, ustuvorlik)
        self.muddat = muddat

    def matn(self):
        return f"{super().matn()} (muddat: {self.muddat})"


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
    print()
    todo = TodoList("BRUCE")
    todo.qosh("Kitob", "yuqori"); todo.qosh("Sport"); todo.qosh("Kod")
    todo.bajar("Sport")
    todo.chop_et()
