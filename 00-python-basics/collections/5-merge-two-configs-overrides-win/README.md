# Merge two configs: overrides win

`python-basics.collections.5` · Easy · code

The Maplestack app has default settings, and each customer can override some of them. The customer-settings form sends `None` for any field left blank, and last month a blank field wiped out a default and broke a customer's setup. Customers can also add settings that have no default. The defaults are shared by every customer, so they must never be changed. Write `merge` to combine the two safely.

**You get**
- `defaults`: a dict of default settings, e.g. `{"model": "small", "temp": 0.7}`.
- `overrides`: a dict of one customer's settings, e.g. `{"temp": 0.0, "top_p": None}`.

**Return** a new dict:
- it starts with every key and value from `defaults`;
- each key in `overrides` replaces or adds its value, including falsy values like `0.0` or `""`;
- an override of `None` for a key that has a default is ignored, so the default stays;
- an override of `None` for a key with no default is added as `None`;
- neither `defaults` nor `overrides` may be modified.

**Example**
`merge({"model": "small", "temp": 0.7}, {"temp": 0.0, "top_p": None})` returns `{"model": "small", "temp": 0.0, "top_p": None}`, because temp is overridden to 0.0 and top_p has no default, so it's added even though it's None.

**How would you combine the defaults with a customer's overrides?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2027-01-01 | 0.2 ms | 39.6 MB |  |

_Synced by MyTokenFlow._
