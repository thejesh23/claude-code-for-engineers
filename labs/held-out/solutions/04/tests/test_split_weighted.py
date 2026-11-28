from ledgerly.split import split_weighted


def test_weights_that_divide_exactly():
    assert split_weighted(900, {"asha": 2, "ben": 1}, payer="ben") == {"asha": 600, "ben": 300}


def test_shares_add_up():
    assert sum(split_weighted(1000, {"asha": 1, "ben": 1, "chen": 1}, payer="asha").values()) == 1000
