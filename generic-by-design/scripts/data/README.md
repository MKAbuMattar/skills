# Scanner wordlists

Tool data, not skill content — the scanner reads these the way a spell checker
reads a dictionary. Keeping concrete vendor and org names here is what lets the
skill's own markdown stay abstract.

## Enable a category

Each `*.txt.example` ships with synthetic placeholders. Copy it and edit:

```bash
cd scripts/data
for f in *.txt.example; do cp -n "$f" "${f%.example}"; done
$EDITOR vendor-saas.txt
```

The populated `*.txt` files are gitignored, because they name the exact orgs
and handles your repo needs masked. The `.example` templates are committed.

## Why a missing wordlist is not a pass

Five of the scanner's ten categories are wordlist-driven. With no wordlist they
cannot run, so `scan-fingerprints.sh` reports them as **skipped** and withholds
the clean verdict. A partial scan that printed "clean" would be a false
all-clear immediately before publishing — the one outcome this tool exists to
prevent.
