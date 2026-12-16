from app.rules import HELPERS


def _f():
    assert 'check_handoff_condition' in HELPERS, 'helper check_handoff_condition is not registered'
    return HELPERS['check_handoff_condition']['fn']


def test_check_handoff_condition_example_0():
    assert _f()(**{'has_injury_or_safety': False, 'has_legal_threat': False, 'has_payment_dispute': False, 'recent_returns_count': 2}) == False

def test_check_handoff_condition_example_1():
    assert _f()(**{'has_injury_or_safety': True, 'has_legal_threat': False, 'has_payment_dispute': False, 'recent_returns_count': 1}) == True

def test_check_handoff_condition_example_2():
    assert _f()(**{'has_injury_or_safety': False, 'has_legal_threat': False, 'has_payment_dispute': False, 'recent_returns_count': 4}) == True


# --- examiner's edge cases ---
def test_all_false_zero_returns():
    assert _f()(
        has_injury_or_safety=False,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=0,
    ) is False


def test_all_false_exact_limit_three_returns():
    assert _f()(
        has_injury_or_safety=False,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=3,
    ) is False


def test_all_false_above_limit_four_returns():
    assert _f()(
        has_injury_or_safety=False,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=4,
    ) is True


def test_injury_flag_triggers_handoff():
    assert _f()(
        has_injury_or_safety=True,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=0,
    ) is True


def test_legal_threat_flag_triggers_handoff():
    assert _f()(
        has_injury_or_safety=False,
        has_legal_threat=True,
        has_payment_dispute=False,
        recent_returns_count=0,
    ) is True


def test_payment_dispute_flag_triggers_handoff():
    assert _f()(
        has_injury_or_safety=False,
        has_legal_threat=False,
        has_payment_dispute=True,
        recent_returns_count=0,
    ) is True


def test_multiple_flags_true_any_combination():
    assert _f()(
        has_injury_or_safety=True,
        has_legal_threat=True,
        has_payment_dispute=False,
        recent_returns_count=1,
    ) is True


def test_negative_returns_count_is_not_handoff():
    assert _f()(
        has_injury_or_safety=False,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=-1,
    ) is False


def test_high_returns_count_without_flags():
    assert _f()(
        has_injury_or_safety=False,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=10,
    ) is True


def test_flag_true_with_boundary_returns_count():
    assert _f()(
        has_injury_or_safety=True,
        has_legal_threat=False,
        has_payment_dispute=False,
        recent_returns_count=3,
    ) is True
