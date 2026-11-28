# Weighted splits

Status: accepted

```python
split_weighted(total: int, weights: dict[str, int], payer: str) -> dict[str, int]
```

- `total` is in minor units.
- `weights` maps each member to their number of shares. `{"asha": 2, "ben": 1}`
  means asha takes two thirds.
- `payer` is the member who paid. They are always one of the members.
- The result maps each member to what they owe, in minor units, in alphabetical
  order. The shares add up to `total` exactly.
- An empty `weights`, or a `payer` who is not a member, is a `ValueError`.

`split_even` and `allocate` do not change.
