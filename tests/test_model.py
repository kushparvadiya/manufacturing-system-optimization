from src.model import *
def test_capacity():
    assert sum(TIMES)==70
    assert [capacity(g) for g in GROUPS.values()]==[840,1260]
def test_precedence():
    for g in GROUPS.values(): assert sum(g,[])==list(range(7))
def test_deterministic():
    for g in GROUPS.values():
        expected=1+int((420*60-70)//max(loads(g)))
        assert simulate(g,42,0,420,1)==(expected,expected)
def test_repeatability():
    assert simulate(GROUPS['Baseline'],42)==simulate(GROUPS['Baseline'],42)
def test_economics():
    assert economics(840,1260)[0]==58
