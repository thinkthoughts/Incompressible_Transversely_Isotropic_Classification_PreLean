#!/bin/sh
# Audit a private interpreter tree with shell tools only. No Python is started.
#   audit_interpreter.sh TREE EXPECTED_TREE_SHA256
# Exit 0 if clean, 20 if rejected. Reasons: INTERP_HOOK, INTERP_TREE, INTERP_FORMAT.
set -u
LC_ALL=C; export LC_ALL
tree=$1; want=$2; bad=0
bin=$tree/usr/bin/python3.12
echo "audit of the interpreter tree. Python processes started by this audit: 0"
magic=$(dd if="$bin" bs=4 count=1 2>/dev/null | od -An -tx1 | tr -d ' \n')
if [ -L "$bin" ] || [ "$magic" != 7f454c46 ]; then echo "REASON INTERP_FORMAT $bin is not a regular ELF file"; bad=1; fi
hooks=$(cd "$tree" && find . \( -iname 'sitecustomize*' -o -iname 'usercustomize*' -o -name '*.pth' -o -name '*._pth' \
        -o -name 'pyvenv.cfg' -o -name '__pycache__' -o -name '*.pyc' \) | sort)
if [ -n "$hooks" ]; then echo "$hooks" | sed 's/^/REASON INTERP_HOOK /'; bad=1; fi
got=$( (cd "$tree" && find usr/bin usr/lib/python3.12 \( -type f -o -type l \) | sort | while IFS= read -r f; do
          if [ -L "$f" ]; then printf 'link %s  %s\n' "$(readlink "$f")" "$f"; else sha256sum "$f"; fi; done) | sha256sum | cut -d' ' -f1)
echo "tree sha256 $got"
if [ "$got" != "$want" ]; then echo "REASON INTERP_TREE expected $want"; bad=1; fi
if [ $bad = 0 ]; then echo "INTERPRETER CLEAN: no startup hook, tree as frozen"; exit 0; fi
echo "INTERPRETER REJECTED"; exit 20
