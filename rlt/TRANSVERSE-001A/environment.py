#!/usr/bin/env python3
"""T-A02: assert and record the interpreter, pinned packages and host."""
import importlib, importlib.metadata as md, json, locale, os, platform, re, subprocess, sys, sysconfig
from pathlib import Path
req, pip_report, out = map(Path, sys.argv[1:4])
problems = []
def need(ok, what):
    if not ok:
        problems.append(what)
need(sys.implementation.name == "cpython" and sys.version_info[:2] == (3, 12), "CPython 3.12")
need(__debug__ and sys.flags.optimize == 0, "assertions enabled")
need(sys.prefix != sys.base_prefix, "virtual environment")
need(os.geteuid() != 0, "unprivileged user")
pins = dict(l.split("==") for l in req.read_text().split())
need(len(pins) == 5, "five pinned packages")
modules = {"PyMuPDF": "fitz"}
packages = {}
for name, want in pins.items():
    got = md.version(name)
    mod = importlib.import_module(modules.get(name, name))
    inside = Path(mod.__file__).resolve().is_relative_to(Path(sys.prefix).resolve())
    need(got == want, f"{name}=={want}, found {got}")
    need(inside, f"{name} imported from outside the environment")
    packages[name] = dict(required=want, installed=got, imported_from_venv=inside)
installed = sorted(({"name": i["metadata"]["name"], "version": i["metadata"]["version"],
                     "file": i["download_info"]["url"].rsplit("/", 1)[-1],
                     "sha256": i["download_info"].get("archive_info", {}).get("hashes", {}).get("sha256")}
                    for i in json.loads(pip_report.read_text())["install"]), key=lambda r: r["name"].lower())
def first(*cmd):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout.split("\n")[0]
def grep(path, key):
    m = re.search(rf"^{key}\s*:\s*(.+)$", Path(path).read_text(), re.M)
    return m[1] if m else None
rec = dict(python=sys.version, assertions=__debug__, executable=sys.executable, base_prefix=sys.base_prefix,
           packages=packages, wheels=installed, locale=locale.setlocale(locale.LC_ALL, ""),
           preferred_encoding=locale.getpreferredencoding(False), utf8_mode=sys.flags.utf8_mode,
           hash_seed=os.environ.get("PYTHONHASHSEED", "random"), platform=platform.platform(),
           libc=" ".join(platform.libc_ver()), machine=platform.machine(), cpu=grep("/proc/cpuinfo", "model name"),
           cpus=os.cpu_count(), memory=grep("/proc/meminfo", "MemTotal"), euid_is_root=os.geteuid() == 0,
           make=first("make", "--version"), git=first("git", "--version"), problems=problems)
out.write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n")
print(json.dumps(rec, indent=1, sort_keys=True))
sys.exit(1 if problems else 0)
