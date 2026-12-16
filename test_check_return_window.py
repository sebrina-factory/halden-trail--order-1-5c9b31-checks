from app.rules import HELPERS


def _f():
    assert 'check_return_window' in HELPERS, 'helper check_return_window is not registered'
    return HELPERS['check_return_window']['fn']


def test_check_return_window_example_0():
    assert _f()(**{'days_since_delivery': 15}) == 'full_refund'

def test_check_return_window_example_1():
    assert _f()(**{'days_since_delivery': 45}) == 'store_credit_or_exchange_only'

def test_check_return_window_example_2():
    assert _f()(**{'days_since_delivery': 65}) == 'deny'

def test_check_return_window_example_3():
    assert _f()(**{'days_since_delivery': 200}) == 'defect_check_up_to_1_year'


# --- examiner's edge cases ---
def test_full_refund_day_zero():
    assert _f()(days_since_delivery=0) == "full_refund"


def test_full_refund_before_limit():
    assert _f()(days_since_delivery=29) == "full_refund"


def test_full_refund_on_limit():
    assert _f()(days_since_delivery=30) == "full_refund"


def test_late_returns_start_boundary():
    assert _f()(days_since_delivery=31) == "store_credit_or_exchange_only"


def test_late_returns_end_boundary():
    assert _f()(days_since_delivery=60) == "store_credit_or_exchange_only"


def test_late_returns_just_after():
    # Day 61 is no longer in the late‑return window; expect the next rule to apply
    assert _f()(days_since_delivery=61) == "defect_check_up_to_1_year"


def test_defect_check_before_year_end():
    assert _f()(days_since_delivery=364) == "defect_check_up_to_1_year"


def test_defect_check_on_year_end():
    assert _f()(days_since_delivery=365) == "defect_check_up_to_1_year"


def test_defect_check_just_past_year():
    # After the 1‑year defect window the request should be denied
    assert _f()(days_since_delivery=366) == "deny"


def test_example_full_refund():
    assert _f()(days_since_delivery=15) == "full_refund"


def test_example_store_credit():
    assert _f()(days_since_delivery=45) == "store_credit_or_exchange_only"


def test_example_deny():
    assert _f()(days_since_delivery=65) == "deny"


def test_example_defect_check():
    assert _f()(days_since_delivery=200) == "defect_check_up_to_1_year"
