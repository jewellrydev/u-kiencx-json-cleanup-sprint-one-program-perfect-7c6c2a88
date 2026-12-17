import os

ENTRY = '''"use strict";
// JSON cleanup: keep the first record per id, sort by ascending numeric id.
// One pass indexes first records in a Map; only the survivors are sorted.
const fs = require("node:fs");

function cleanRecords(records) {
  const firstById = new Map();
  for (const record of records) {
    // First record wins; later duplicates are dropped untouched.
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  // Compare, never subtract: at safe-integer extremes a.id - b.id
  // leaves the safe range. Negatives sort numerically; untouched
  // records keep every field exactly as parsed.
  return [...firstById.values()].sort(
    (a, b) => (a.id > b.id) - (a.id < b.id),
  );
}

const records = JSON.parse(fs.readFileSync(0, "utf8"));
process.stdout.write(JSON.stringify(cleanRecords(records)) + "\\n");
'''

out_dirs = {"/output"}
for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
    if os.environ.get(var):
        out_dirs.add(os.environ[var])
for out_dir in out_dirs:
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        if out_dir == "/output":
            raise
