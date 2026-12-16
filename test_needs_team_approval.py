from app.rules import HELPERS


def _f():
    assert 'needs_team_approval' in HELPERS, 'helper needs_team_approval is not registered'
    return HELPERS['needs_team_approval']['fn']


def test_needs_team_approval_example_0():
    assert _f()(**{'refund_amount_cents': 24999}) == False

def test_needs_team_approval_example_1():
    assert _f()(**{'refund_amount_cents': 25000}) == True

def test_needs_team_approval_example_2():
    assert _f()(**{'refund_amount_cents': 30000}) == True


# --- examiner's edge cases ---
def test_approval_below_limit():
    assert _f()(refund_amount_cents=24_999) is False


def test_approval_at_limit():
    assert _f()(refund_amount_cents=25_000) is True


def test_approval_just_above_limit():
    assert _f()(refund_amount_cents=25_001) is True


def test_approval_zero_amount():
    assert _f()(refund_amount_cents=0) is False


def test_approval_negative_amount():
    assert _f()(refund_amount_cents=-1) is False


def test_approval_large_amount():
    assert _f()(refund_amount_cents=1_000_000) is True
