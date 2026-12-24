# Module 3 lab: BOM explosion (data structures and algorithms)

A new item, the Fajita Supreme (MNU-09), uses sub-recipes inside sub-recipes. Turn orders into raw ingredient quantities with recursion, then sort and search the results.

## How to work

Open bom.py and fill in every part marked `TODO`, top to bottom. After each step run:

```
cd module-03-bom-explosion
pytest -q
```

| Step | What you write | What you practise |
| --- | --- | --- |
| 1 | `explode` | Recursion, dictionaries, catching cycles |
| 2 | `requirements_for_orders`, `depth` | Combining results, recursion depth |
| 3 | `pick_list`, `binary_search`, `where_used` | Sorting with keys, O(log n) search |

## Hand in

1. All tests pass.
2. A `NOTES.md` file in this folder. In NOTES.md, write the CK pick list for 40 Fajita Supremes and say how many steps binary search needs for 1,000,000 codes.
3. One bug you hit and how you found it.
