import random

from ledgerly.settle import Transfer, suggest


def test_the_reported_case():
    assert suggest({"asha": 500, "ben": -500, "chen": 300, "dev": -300}) == [
        Transfer("ben", "asha", 500),
        Transfer("dev", "chen", 300),
    ]


def test_never_a_zero_payment_and_everything_settles():
    rng = random.Random(5)
    for _ in range(300):
        names = [f"m{i}" for i in range(rng.randint(2, 7))]
        amounts = [rng.choice([-500, -300, -100, 0, 100, 300, 500]) for _ in names[:-1]]
        balances = dict(zip(names, [*amounts, -sum(amounts)], strict=True))
        transfers = suggest(balances)
        assert all(t.amount > 0 for t in transfers)
        assert len(transfers) <= max(len(names) - 1, 0)
        after = dict(balances)
        for t in transfers:
            after[t.sender] += t.amount
            after[t.receiver] -= t.amount
        assert all(value == 0 for value in after.values())


def test_existing_order_is_kept():
    assert suggest({"asha": 300, "ben": -150, "chen": -150}) == [
        Transfer("ben", "asha", 150),
        Transfer("chen", "asha", 150),
    ]
    assert suggest({}) == []
