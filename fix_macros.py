for s in """
FCHDIR
FCHMOD
FCHOWN
FDOPENDIR
FEXECVE
FPATHCONF
FSTATVFS
FTRUNCATE
GETLOADAVG
SEM_CLOCKWAIT
""".strip().split():
    s = s.strip()
    print(f"""#ifdef HAVE_{s}
// Disabled due to Termux compatibility issues
#undef HAVE_{s}
#endif
""")
