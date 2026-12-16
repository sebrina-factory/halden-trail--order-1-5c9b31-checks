from app.rules import HELPERS


def _f():
    assert 'calculate_shipping_deduction' in HELPERS, 'helper calculate_shipping_deduction is not registered'
    return HELPERS['calculate_shipping_deduction']['fn']


def test_calculate_shipping_deduction_example_0():
    assert _f()(**{'is_merchant_error': False}) == 800

def test_calculate_shipping_deduction_example_1():
    assert _f()(**{'is_merchant_error': True}) == 0


# --- examiner's edge cases ---
def test_shipping_deduction_merchant_error_true():
    assert _f()(is_merchant_error=True) == 0


def test_shipping_deduction_merchant_error_false():
    assert _f()(is_merchant_error=False) == 800


def test_shipping_deduction_int_zero_behaves_like_false():
    # 0 is falsy; should be treated the same as False
    assert _f()(is_merchant_error=0) == 800


def test_shipping_deduction_int_one_behaves_like_true():
    # 1 is truthy; should be treated the same as True
    assert _f()(is_merchant_error=1) == 0


def test_shipping_deduction_none_raises_type_error():
    try:
        _f()(is_merchant_error=None)
    except TypeError:
        pass
    else:
        assert False, "TypeError not raised for None input"
