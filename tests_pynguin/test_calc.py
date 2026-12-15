#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[-2313, "E ,O.", -3295])


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[])


def test_2():
    var_10 = calc_.gpa(scores=b":")
    assert var_10 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_19 = calc_.letter_grade(score=var_10)
    assert var_19 == "F"


def test_3():
    var_19 = lambda *args, **kwargs: [True]
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1742,
            credits='\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\nD\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\nDADA',
            has_violation=var_19,
        )


def test_4():
    var_34 = False
    var_35 = calc_.scholarship(gpa_val=var_34, credits=var_34, has_violation=var_34)
    assert var_35 == 0


def test_5():
    var_0 = b"cAO\xee\x93 \xab\x01"
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_0)


def test_6():
    var_8 = bool
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=33.81, credits={50, -3463}, has_violation=var_8)


def test_7():
    var_34 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_34, lab=var_34, quiz1=True, quiz2=var_34, exam=-70.32)


def test_8():
    var_14 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3182.66, lab=var_14, quiz1=var_14, quiz2=var_14, exam=(False,)
        )


def test_9():
    var_34 = 3.960541187654599
    var_213 = calc_.scholarship(
        gpa_val=var_34, credits=10.33568761183189, has_violation=()
    )
    assert var_213 == 50
    var_222 = calc_.scholarship
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-3026.3, lab=True, quiz1=1641.77, quiz2=var_222, exam=var_222
        )


def test_10():
    var_0 = b"Q\x8b\xcb|\x0c\x8b\r\xb7\x9b:\xe3\xd8,C\xca\x0f"
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_0)


def test_11():
    var_34 = True
    var_100 = calc_.scholarship(gpa_val=var_34, credits=var_34, has_violation={3})
    assert var_100 == 0
    var_103 = calc_.scholarship(gpa_val=3.4, credits=var_34, has_violation=var_100)
    assert var_103 == 50


def test_12():
    var_34 = True
    var_116 = calc_.scholarship(gpa_val=var_34, credits=var_34, has_violation={})
    assert var_116 == 0
    var_117 = calc_.scholarship(gpa_val=3.4, credits=var_34, has_violation=var_116)
    assert var_117 == 50
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_116, credits=-1, has_violation=var_117)


def test_13():
    var_34 = True
    var_60 = calc_.scholarship(gpa_val=var_34, credits=var_34, has_violation=True)
    assert var_60 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_34, lab=-890.5, quiz1=tuple, quiz2=539.43, exam=True)


def test_14():
    var_34 = False
    var_63 = calc_.scholarship(gpa_val=var_34, credits=520.94, has_violation=None)
    assert var_63 == 0
    var_64 = object
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_34, lab=518.52, quiz1=var_64, quiz2=var_34, exam=var_34
        )


def test_15():
    var_34 = False
    var_118 = calc_.scholarship(gpa_val=var_34, credits=520.94, has_violation=None)
    assert var_118 == 0
    var_119 = calc_.total_score(
        att=var_34, lab=var_34, quiz1=var_34, quiz2=var_34, exam=var_34
    )
    assert var_119 == 0


def test_16():
    var_34 = False
    var_79 = calc_.scholarship(gpa_val=var_34, credits=520.94, has_violation=None)
    assert var_79 == 0
    var_86 = object
    with pytest.raises(ValueError):
        calc_.total_score(att=var_79, lab=var_79, quiz1=var_79, quiz2=60, exam=var_86)


def test_17():
    var_34 = False
    var_74 = 58
    var_89 = calc_.scholarship(gpa_val=var_34, credits=520.94, has_violation=None)
    assert var_89 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_34, lab=var_34, quiz1=var_89, quiz2=var_34, exam=var_74
        )


def test_18():
    var_34 = True
    var_91 = calc_.scholarship(gpa_val=var_34, credits=var_34, has_violation={3})
    assert var_91 == 0
    var_92 = calc_.scholarship(gpa_val=var_34, credits=520.94, has_violation=None)
    assert var_92 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_34, lab=var_92, quiz1=416, quiz2=var_91, exam=False)


def test_19():
    var_34 = False
    var_93 = float
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_34, lab=var_34, quiz1=var_34, quiz2=-3006, exam=var_93
        )


def test_20():
    var_34 = True
    var_93 = calc_.scholarship(gpa_val=var_34, credits=520.94, has_violation=None)
    assert var_93 == 0
    var_94 = list
    with pytest.raises(ValueError):
        calc_.total_score(att=var_34, lab=var_34, quiz1=-3647, quiz2=var_94, exam=3.8)


def test_21():
    var_34 = 3.8
    var_191 = calc_.scholarship(gpa_val=var_34, credits=var_34, has_violation={})
    assert var_191 == 50


def test_22():
    var_34 = 3.8
    var_193 = calc_.scholarship(gpa_val=var_34, credits=var_34, has_violation={})
    assert var_193 == 50
    var_194 = calc_.scholarship(gpa_val=var_34, credits=2669.25, has_violation=None)
    assert var_194 == 100


def test_23():
    var_34 = 3.532423532979359
    var_252 = calc_.scholarship(
        gpa_val=var_34, credits=10.33568761183189, has_violation=()
    )
    assert var_252 == 50
    var_253 = calc_.scholarship(gpa_val=var_34, credits=var_252, has_violation=set())
    assert var_253 == 70
