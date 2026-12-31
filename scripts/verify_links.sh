#!/usr/bin/env bash
# Checks every external URL and local asset path used in README.md
cd "$(dirname "$0")/.." || exit 1
grep -oE 'https://[^") ]+' README.md | sort -u | while read -r u; do
  echo "$(curl -sL -o /dev/null -w '%{http_code}' --max-time 20 "$u")  $u"
done
grep -oE '(src|srcset)="assets/[^"]+"' README.md | cut -d'"' -f2 | sort -u | while read -r f; do [ -f "$f" ] || echo "MISSING $f"; done
