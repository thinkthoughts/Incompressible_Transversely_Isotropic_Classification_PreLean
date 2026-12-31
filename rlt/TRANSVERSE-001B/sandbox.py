"""Kernel file isolation for one process and its children, through Linux Landlock.

restrict(read, write) is called after fork and before exec. From then on, opening
any file outside the given paths fails with EACCES, for reading, listing and
writing. No privilege is needed and nothing can lift it again. Path metadata
(stat) stays visible. TCP is refused from Landlock ABI 4.
"""
import ctypes, os, struct
_libc = ctypes.CDLL(None, use_errno=True)
READ_FILE, READ_DIR, EXECUTE = 4, 8, 1

def abi():
    return _libc.syscall(444, None, ctypes.c_size_t(0), ctypes.c_uint32(1))

def restrict(read, write=()):
    v = abi()
    if v < 1:
        raise OSError("SANDBOX_UNAVAILABLE")
    every = (1 << (13 if v == 1 else 14 if v == 2 else 15 if v < 5 else 16)) - 1
    attr = struct.pack("Q", every) + (struct.pack("Q", 3) if v >= 4 else b"") + (struct.pack("Q", 3) if v >= 6 else b"")
    fd = _libc.syscall(444, attr, ctypes.c_size_t(len(attr)), ctypes.c_uint32(0))
    if fd < 0:
        raise OSError(ctypes.get_errno(), "landlock_create_ruleset")
    for paths, access in ((read, READ_FILE | READ_DIR | EXECUTE), (write, every)):
        for p in paths:
            q = os.open(p, os.O_PATH | os.O_CLOEXEC)
            a = access if os.path.isdir(p) else access & (1 | 2 | 4 | (1 << 14) | (1 << 15)) & every
            if _libc.syscall(445, fd, 1, struct.pack("=Qi", a, q), ctypes.c_uint32(0)):
                raise OSError(ctypes.get_errno(), "landlock_add_rule " + p)
            os.close(q)
    if _libc.prctl(38, 1, 0, 0, 0) or _libc.syscall(446, fd, ctypes.c_uint32(0)):
        raise OSError(ctypes.get_errno(), "landlock_restrict_self")
    os.close(fd)
