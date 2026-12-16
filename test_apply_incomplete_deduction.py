from app.rules import HELPERS


def _f():
    assert 'apply_incomplete_deduction' in HELPERS, 'helper apply_incomplete_deduction is not registered'
    return HELPERS['apply_incomplete_deduction']['fn']


def test_apply_incomplete_deduction_example_0():
    assert _f()(**{'item_price_cents': 10000, 'is_complete': False}) == 8500

def test_apply_incomplete_deduction_example_1():
    assert _f()(**{'item_price_cents': 10000, 'is_complete': True}) == 10000

def test_apply_incomplete_deduction_example_2():
    assert _f()(**{'item_price_cents': 2000, 'is_complete': False}) == 1700


# --- examiner's edge cases ---
def test_complete_returns_original_zero():
    assert _f()(item_price_cents=0, is_complete=True) == 0


def test_incomplete_returns_original_zero():
    assert _f()(item_price_cents=0, is_complete=False) == 0


def test_complete_returns_original_positive():
    assert _f()(item_price_cents=12345, is_complete=True) == 12345


def test_incomplete_standard_deduction():
    assert _f()(item_price_cents=10_000, is_complete=False) == 8_500
    assert _f()(item_price_cents=2_000, is_complete=False) == 1_700


def test_incomplete_no_deduction_for_small_prices():
    for price in range(1, 7):  # 1‑6 cents → 15% < 1 cent, floor to 0
        assert _f()(item_price_cents=price, is_complete=False) == price


def test_incomplete_boundary_one_cent_deduction():
    # 7 cents → 15% = 1.05 cents → floor to 1 cent deduction
    assert _f()(item_price_cents=7, is_complete=False) == 6


def test_incomplete_rounding_behavior():
    # 17 cents → 15% = 2.55 cents → floor to 2 cents deduction
    assert _f()(item_price_cents=17, is_complete=False) == 15
    # 99 cents → 15% = 14.85 cents → floor to 14 cents deduction
    assert _f()(item_price_cents=99, is_complete=False) == 85


def test_negative_price_complete():
    assert _f()(item_price_cents=-5_000, is_complete=True) == -5_000


def test_negative_price_incomplete():
    # int(-5000 * 0.15) == int(-750.0) == -750 (truncates toward zero)
    # deduction = -750 → price - (-750) = -4250
    assert _f()(item_price_cents=-5_000, is_complete=False) == -4_250
