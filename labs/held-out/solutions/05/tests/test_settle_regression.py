from ledgerly.settle import Transfer, suggest


def test_no_zero_payment_when_a_debt_matches_a_credit():
    assert suggest({"asha": 500, "ben": -500, "chen": 300, "dev": -300}) == [
        Transfer("ben", "asha", 500),
        Transfer("dev", "chen", 300),
    ]
