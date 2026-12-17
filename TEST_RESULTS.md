# Test results

Entry extracted with `python3 main.py /tmp/out-json`, then run as
`node /tmp/out-json/entry.txt` (Node v24.22.1 locally; the program
uses only `node:fs`, `Map`, and JSON, all present in Node 22).
Entry size: 719 characters / 719 bytes (gate: 1-1000).

| Case | Input | Output | Result |
| --- | --- | --- | --- |
| Empty array | `[]` | `[]` | PASS |
| Duplicates, first wins, fields kept | `[{"id":2,"v":"first","nested":{"a":[1,2]}},{"id":1},{"id":2,"v":"later"}]` | `[{"id":1},{"id":2,"v":"first","nested":{"a":[1,2]}}]` | PASS |
| Negative + large safe integers | ids 9007199254740991, -9007199254740991, 0, -1, 10, 2 | sorted -9007199254740991, -1, 0, 2, 10, 9007199254740991 | PASS |
| Whitespace around input | `  [ { "id" : 3 } , { "id" : -5 } ] ` | `[{"id":-5},{"id":3}]` | PASS |
| Random dup-heavy (seed 7) | 5,000 records over 7 ids | matches first-wins + numeric-sort reference, 7 survivors | PASS |

Inputs are always valid per the rules, so there is no empty-stdin
branch; an empty array is the empty case and returns `[]`.
