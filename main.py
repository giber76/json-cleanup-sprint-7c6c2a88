"""Writes the JSON cleanup program (Node.js 22, standard library only)
to /output/entry.txt for the judge.

The program itself: one pass indexing the first record seen per id in a
Map (later duplicates never replace it), then a numeric sort by id and
exactly one JSON array on stdout. The comparator subtracts nothing, so
large safe-integer ids cannot overflow it.
"""
import os

PROGRAM = """\
const fs = require('node:fs');

// Read the whole input: a JSON array of records, each with an id.
// An empty array simply flows through and prints as [].
const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// One pass: keep the first record for each id, drop later duplicates.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Sort by ascending numeric id (negatives included). Comparing with
// < and > instead of subtracting keeps large safe integers exact.
const sorted = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

// Every field is preserved: the original record objects are printed.
process.stdout.write(JSON.stringify(sorted));
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as fh:
        fh.write(PROGRAM)


if __name__ == "__main__":
    main()
