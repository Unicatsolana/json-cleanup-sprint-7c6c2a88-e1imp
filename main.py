import os
import sys

ENTRY = """// Keep the first record per id, then sort by numeric id.
// One Map pass drops later duplicates; total work is O(n log n),
// dominated by the sort, with every field of each survivor kept.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Direct comparison, never subtraction or string order, so negative
// and large safe-integer ids sort exactly.
const byNumericId = (a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0);
const cleaned = [...firstById.values()].sort(byNumericId);

process.stdout.write(JSON.stringify(cleaned) + "\\n");
"""


def main():
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
