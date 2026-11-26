from checkpy import *
from _pyprog_tools import *

import _catch_syntax_error
from _catch_syntax_error import no_syntax_error
_catch_syntax_error.MAX_SYNTAX_ERRORS = 2

def defined(name):
    assert function_defined_in_module(name)
    return get_function(name)

@test()
def test_list_duplicates():
    """functie `list_duplicates` werkt correct"""
    f = defined("list_duplicates")
    assert f([3, 5, 6, 2, 2, 3, 3, 1]) == {2, 3}
    assert f([1]) == set()
    assert f([]) == set()

@test()
def test_mating_pairs():
    """functie `mating_pairs` werkt correct"""
    f = defined("mating_pairs")
    pairs = list(f({1, 2, 3}, {4, 5, 6}))
    assert len(pairs) == 3, f"verwachtte 3 paren maar kreeg {pairs!r}"
    assert sorted(pair[0] for pair in pairs) == [1, 2, 3]
    assert sorted(pair[1] for pair in pairs) == [4, 5, 6]

@test()
def test_count_values():
    """functie `count_values` werkt correct"""
    f = defined("count_values")
    assert f({'red': 1, 'green': 1, 'blue': 2}) == 2
    assert f({}) == 0

@test()
def test_minst_voorkomende():
    """functie `minst_voorkomende` werkt correct"""
    f = defined("minst_voorkomende")
    assert f({'biefstukzwam': 5, 'gewone oesterzwam': 12, 'gewoon eekhoorntjesbrood': 2, 'porseleinzwam': 22, 'judasoor': 4}) == 'gewoon eekhoorntjesbrood'
    assert f({'biefstukzwam': 5}) == 'biefstukzwam'

@test()
def test_tel_dubbele():
    """functie `tel_dubbele` werkt correct"""
    f = defined("tel_dubbele")
    assert f({'raar': 'bn', 'tafel': 'zn', 'woord': 'zn', 'ruimte': 'zn', 'erg': 'bw', 'aardig': 'bn'}) == 2
    assert f({}) == 0

@test()
def test_is_normal():
    """functie `is_normal` werkt correct"""
    f = defined("is_normal")
    assert f({'R': 0.2, 'G': 0.4, 'B': 0.4}).is_(True)
    assert f({'R': 0.0}).is_(False)

@test()
def test_dict_intersect():
    """functie `dict_intersect` werkt correct"""
    f = defined("dict_intersect")
    assert f({'on': 'zin', 'waar': 'heid'}, {}) == {}
    assert f({'on': 'zin', 'waar': 'heid'}, {'on': 'zin'}) == {'on': 'zin'}
    assert f({'on': 'zin', 'waar': 'heid'}, {'roos': 'kleurig'}) == {}
    assert f({'on': 'zin'}, {'on': 'zeker'}) == {}

@test()
def test_get_valuable_letters():
    """functie `get_valuable_letters` werkt correct"""
    f = defined("get_valuable_letters")
    assert f(1) == 26
    assert f(10) == 1
    assert f(8) == 3

@test()
def test_emmeren():
    """functie `emmeren` werkt correct"""
    f = defined("emmeren")
    assert f([[1, 2, 3], [3, 4], [4, 5]]) == {3: [[1, 2, 3]], 2: [[3, 4], [4, 5]]}
    assert f([[]]) == {0: [[]]}
    assert f([[1, 2, 3]]) == {3: [[1, 2, 3]]}
