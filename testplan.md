# Test Plan: Campus Device Monitor

This plan has 21 tests using normal, boundary and invalid data.
The first run found 4 failures, all caused by bugs in the `Computer` class.
After the 3 fixes below, all 21 tests pass.

## Test run 1 (before the fixes)

| # | Type | What is tested | Input | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|---|
| 1 | Normal | Sensor at a normal temperature | `sensor("S1","Lab","Room 101",24.5)` | Temperature 24.5; no attention needed | 24.5; `""` | Pass |
| 2 | Normal | Sensor that is too hot | Temperature `41` | `"Too hot (41.0°C)"` | `"Too hot (41.0°C)"` | Pass |
| 3 | Normal | Printer low on toner | Toner `8` | `"Low toner (8%)"` | `"Low toner (8%)"` | Pass |
| 4 | Normal | Create an online computer | `Computer("C1","A","B","yes")` | Computer created, `Status: Online` | `ValueError: Online must be yes or no .` | Fail |
| 5 | Normal | Offline computer needs attention | `Computer("C1","A","B","no")` | `"Computer is Offline"` | `ValueError: Online must be yes or no .` | Fail |
| 6 | Normal | `create_device` builds the right class | `create_device("printer","P2","Hall","Hall","50")` | A `Printer` object | A `Printer` object | Pass |
| 7 | Normal | Search by keyword | `"library"` | Only `P1` found | `["P1"]` | Pass |
| 8 | Normal | Save then load keeps data | Save sensor at 30 °C, then load it | 30.0 | 30.0 | Pass |
| 9 | Boundary | Sensor exactly at the 35 °C limit | `35` | Not too hot (`""`) | `""` | Pass |
| 10 | Boundary | Toner either side of the 20% limit | `20`, then `19` | 20 OK; 19 low | `""`; `"Low toner (19%)"` | Pass |
| 11 | Boundary | Lowest and highest allowed toner | `0`, then `100` | Both accepted | 0; 100 | Pass |
| 12 | Boundary | Just above the highest toner | `101` | `ValueError` | `ValueError` | Pass |
| 13 | Boundary | Just below the lowest temperature | `-41` | `ValueError` | `ValueError` | Pass |
| 14 | Invalid | Text instead of a number | Toner `"ten"` | `ValueError` | `ValueError` | Pass |
| 15 | Invalid | Empty name | `"  "` | `ValueError` | `ValueError` | Pass |
| 16 | Invalid | Online is not yes or no | `"maybe"` | `ValueError` | `ValueError` | Pass |
| 17 | Invalid | Unknown device type | `"fridge"` | `ValueError` | `ValueError` | Pass |
| 18 | Invalid | A failed update keeps the old value | Toner 50, then `set_toner(500)` | Still 50 | 50 | Pass |
| 19 | Invalid | Bad line in the CSV file is skipped | A printer line with toner `abc` | Only `S1` loaded | `["S1"]` | Pass |
| 20 | Normal | Computer loaded from CSV | `Computer,C01,Lab PC 1,Room 101,yes` | `C01` loaded | Line skipped, nothing loaded | Fail |
| 21 | Normal | Update a computer through menu option 3 | `C1` → `3` → `no` | Device updated | `ValueError` | Fail |

**Result:** 17 passed, 4 failed.

## Bugs found and fixed

| Bug | File | Problem | Fix |
|---|---|---|---|
| 1 | `devices.py`, `Computer.__init__` | Calls `set_status("online")` and ignores `status`. `"online"` is not a valid value, so every computer raises `ValueError`. | `self.__online = True` then `self.set_status(status)` |
| 2 | `devices.py`, `Computer.needs_attention` | Checks `not self.__init__`, which is always `False`, so an offline computer is never reported. | `if not self.__online:` |
| 3 | `main.py`, `update_device` | Calls `device.set_online(value)`, but the method is named `set_status`. | `device.set_status(value)` |

Bug 1 also removed both computers from `devices.csv`. Their lines were skipped when the file loaded, and the next save wrote the file without them.

## Test run 2 (after the fixes)

| # | Run 1 | Run 2 | Actual result after the fix |
|---|---|---|---|
| 4 | Fail | Pass | `[C1] Computer \| A \| B \| Status: Online` |
| 5 | Fail | Pass | `"Computer is Offline"` |
| 20 | Fail | Pass | `["C01"]` loaded |
| 21 | Fail | Pass | Update returns `True` |
| 1–3, 6–19 | Pass | Pass | Same as run 1 |

**Result:** 21 passed, 0 failed.
