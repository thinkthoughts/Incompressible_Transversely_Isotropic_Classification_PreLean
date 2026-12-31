import compileall, os, re, sys
site = sys.argv[1]
lib = os.path.dirname(os.__file__)
skip = re.compile(r"/(tests?|testing/data|idlelib|lib2to3|turtledemo|ensurepip)/")
compileall.compile_dir(lib, quiet=2, maxlevels=20, rx=skip)
for name in ("sympy", "mpmath", "numpy", "matplotlib", "PIL", "contourpy", "cycler", "dateutil", "fontTools", "kiwisolver", "packaging", "pyparsing"):
    d = os.path.join(site, name)
    if os.path.isdir(d):
        compileall.compile_dir(d, quiet=2, maxlevels=20, rx=skip)
print("compiled")
