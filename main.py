import os

ENTRY = """// First record per id wins; later duplicates drop, fields untouched.
const fs = require('node:fs');
const records = JSON.parse(fs.readFileSync(0, 'utf8'));
const byId = new Map();
for (const record of records) {
  if (!byId.has(record.id)) byId.set(record.id, record);
}
// Direct comparison: exact for negative and large safe-integer ids.
const sorted = [...byId.values()].sort((a, b) =>
  (a.id > b.id) - (a.id < b.id));
process.stdout.write(JSON.stringify(sorted));
"""

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
