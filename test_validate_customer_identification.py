from app.rules import HELPERS


def _f():
    assert 'validate_customer_identification' in HELPERS, 'helper validate_customer_identification is not registered'
    return HELPERS['validate_customer_identification']['fn']


def test_validate_customer_identification_example_0():
    assert _f()(**{'has_order_number': True, 'has_matching_email': True}) == True

def test_validate_customer_identification_example_1():
    assert _f()(**{'has_order_number': False, 'has_matching_email': True}) == False

def test_validate_customer_identification_example_2():
    assert _f()(**{'has_order_number': True, 'has_matching_email': False}) == False

def test_validate_customer_identification_example_3():
    assert _f()(**{'has_order_number': False, 'has_matching_email': False}) == False


# --- examiner's edge cases ---
def test_identification_both_true():
    assert _f()(has_order_number=True, has_matching_email=True) is True


def test_identification_order_number_false():
    assert _f()(has_order_number=False, has_matching_email=True) is False


def test_identification_matching_email_false():
    assert _f()(has_order_number=True, has_matching_email=False) is False


def test_identification_both_false():
    assert _f()(has_order_number=False, has_matching_email=False) is False
