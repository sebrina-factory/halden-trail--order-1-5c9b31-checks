from app.rules import HELPERS


def _f():
    assert 'calculate_refund_cap' in HELPERS, 'helper calculate_refund_cap is not registered'
    return HELPERS['calculate_refund_cap']['fn']


def test_calculate_refund_cap_example_0():
    assert _f()(**{'price_paid_cents': 5000, 'previous_refunds_cents': 0}) == 5000

def test_calculate_refund_cap_example_1():
    assert _f()(**{'price_paid_cents': 5000, 'previous_refunds_cents': 2000}) == 3000

def test_calculate_refund_cap_example_2():
    assert _f()(**{'price_paid_cents': 5000, 'previous_refunds_cents': 5000}) == 0


# --- examiner's edge cases ---
def test_cap_when_no_previous_refunds():
    result = _f()(price_paid_cents=1000, previous_refunds_cents=0)
    assert result == 1000


def test_cap_one_cent_before_limit():
    result = _f()(price_paid_cents=1000, previous_refunds_cents=999)
    assert result == 1


def test_cap_exact_limit():
    result = _f()(price_paid_cents=1000, previous_refunds_cents=1000)
    assert result == 0


def test_cap_one_cent_over_limit():
    result = _f()(price_paid_cents=1000, previous_refunds_cents=1001)
    assert result == 0


def test_cap_zero_price_and_zero_refunds():
    result = _f()(price_paid_cents=0, previous_refunds_cents=0)
    assert result == 0


def test_cap_zero_price_nonzero_refunds():
    result = _f()(price_paid_cents=0, previous_refunds_cents=1)
    assert result == 0


def test_cap_max_int_price_no_refunds():
    max_int = 2_147_483_647
    result = _f()(price_paid_cents=max_int, previous_refunds_cents=0)
    assert result == max_int


def test_cap_max_int_price_one_less_refund():
    max_int = 2_147_483_647
    result = _f()(price_paid_cents=max_int, previous_refunds_cents=max_int - 1)
    assert result == 1


def test_cap_large_values_one_over_limit():
    max_int = 2_147_483_647
    result = _f()(price_paid_cents=max_int, previous_refunds_cents=max_int + 1)
    assert result == 0
