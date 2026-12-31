#!/bin/sh
# Entry point of RLT-TRANSVERSE-001B.   ./preflight.sh NEW_WORK_DIRECTORY [DOWNLOAD_CACHE]
#
# 1 download, 2 verify digests, 3 unpack the private interpreter, 4 audit it for
# startup hooks, and only then 5 start it for the first time. Steps 1 to 4 use
# shell tools only. The system Python is never used.
set -eu
LC_ALL=C; export LC_ALL; umask 022
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
[ $# -ge 1 ] || { echo "usage: preflight.sh NEW_WORK_DIRECTORY [DOWNLOAD_CACHE]" >&2; exit 2; }
[ "$(id -u)" != 0 ] || { echo "run as an unprivileged user" >&2; exit 2; }
[ ! -e "$1" ] || { echo "the work directory must be new" >&2; exit 2; }
for t in curl sha256sum dpkg-deb git make find od ldd; do command -v $t >/dev/null || { echo "$t is missing" >&2; exit 2; }; done
mkdir -p "$1"; run=$(cd "$1" && pwd); cache=${2:-$run/downloads}; mkdir -p "$cache" "$run/results" "$run/wheels" "$run/alt"
log=$run/results/preflight.txt
say() { echo "$@" | tee -a "$log"; }
say "start $(date -u +%Y-%m-%dT%H:%M:%SZ)"
tab=$(printf '\t')
sed 1d "$here/lock.tsv" | while IFS="$tab" read -r kind file sha url; do
  [ -f "$cache/$file" ] || curl -fsSL --retry 3 --max-time 600 -o "$cache/$file" "$url"
  echo "$sha  $cache/$file" | sha256sum --check --status || { echo "DIGEST MISMATCH $file" >&2; exit 3; }
  echo "verified $kind $file" >> "$log"
  case $kind in wheel) cp "$cache/$file" "$run/wheels/";; control) cp "$cache/$file" "$run/alt/";; esac
done
say "all $(sed 1d "$here/lock.tsv" | wc -l | tr -d ' ') downloads match lock.tsv"
mkdir "$run/interp"
grep '^interpreter' "$here/lock.tsv" | cut -f2 | while read -r f; do dpkg-deb -x "$cache/$f" "$run/interp"; done
# Ubuntu ships one startup hook, a link to /etc on the host. It is removed here, by name.
hook=$run/interp/usr/lib/python3.12/sitecustomize.py
{ [ -L "$hook" ] || [ -f "$hook" ]; } || { echo "expected packaged hook is absent" >&2; exit 3; }
rm -f "$hook"; rm -rf "$run/interp/etc" "$run/interp/usr/share"
say "removed packaged hook usr/lib/python3.12/sitecustomize.py"
sh "$here/audit_interpreter.sh" "$run/interp" "$(cat "$here/interpreter_tree.sha256")" | tee -a "$log"
grep -q '^INTERPRETER CLEAN' "$log" || exit 20
# Host facts that a private interpreter cannot remove. They are reported.
say "host loader preload: $( [ -s /etc/ld.so.preload ] && tr '\n' ' ' < /etc/ld.so.preload || echo none)"
if [ -s /etc/ld.so.preload ]; then for l in $(cat /etc/ld.so.preload); do [ -f "$l" ] && sha256sum "$l" | tee -a "$log"; done; fi
say "LD_ variables in the caller: $(env | grep -c '^LD_' || true) (dropped)"
ldd "$run/interp/usr/bin/python3.12" | grep -o '/[^ ]*' | sort -u | while read -r l; do sha256sum "$l"; done >> "$log"
{ uname -srm; grep -m1 'model name' /proc/cpuinfo; grep MemTotal /proc/meminfo; nproc; grep PRETTY /etc/os-release; git --version; make --version | head -1; } >> "$log"
say "first start of the audited interpreter $(date -u +%Y-%m-%dT%H:%M:%SZ)"
exec env -i PATH=/usr/local/bin:/usr/bin:/bin HOME="$run" LANG=C.UTF-8 \
  ${HTTPS_PROXY:+HTTPS_PROXY="$HTTPS_PROXY"} ${https_proxy:+https_proxy="$https_proxy"} ${GIT_SSL_CAINFO:+GIT_SSL_CAINFO="$GIT_SSL_CAINFO"} \
  "$run/interp/usr/bin/python3.12" -I -S -B -X utf8 "$here/run_001b.py" "$run"
