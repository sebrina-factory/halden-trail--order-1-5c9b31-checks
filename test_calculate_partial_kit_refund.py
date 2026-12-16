from app.rules import HELPERS


def _f():
    assert 'calculate_partial_kit_refund' in HELPERS, 'helper calculate_partial_kit_refund is not registered'
    return HELPERS['calculate_partial_kit_refund']['fn']


def test_calculate_partial_kit_refund_example_0():
    assert _f()(**{'kit_price_cents': 10000, 'part_list_price_cents': 3000, 'sum_of_kit_list_prices_cents': 15000}) == 2000

def test_calculate_partial_kit_refund_example_1():
    assert _f()(**{'kit_price_cents': 8000, 'part_list_price_cents': 4000, 'sum_of_kit_list_prices_cents': 8000}) == 4000
