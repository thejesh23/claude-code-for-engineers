# settle prints a payment of $0.00

**What I did**

Four of us split a weekend. The balances came out as:

| Member | Balance |
|---|---|
| asha | is owed $5.00 |
| ben | owes $5.00 |
| chen | is owed $3.00 |
| dev | owes $3.00 |

Then I ran `ledgerly settle`.

**What I expected**

Two payments: ben pays asha $5.00, dev pays chen $3.00.

**What happened**

Three payments. The middle one is for nothing:

```
ben pays asha $5.00
ben pays chen $0.00
dev pays chen $3.00
```

It only seems to happen when someone owes exactly what someone else is owed.
