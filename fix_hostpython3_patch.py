# File name: fix_hostpython3_patch.py
import os

# Path to problematic source file (update if needed)
posixmodule = '.buildozer/android/platform/build-arm64-v8a/build/hostpython3/Modules/posixmodule.c'

# Replacement block to comment out sem_clockwait, fexecve, getloadavg
replacements = [
    ('#ifdef HAVE_SEM_CLOCKWAIT', '#if 0 /* Disabled by patch */'),
    ('#ifdef HAVE_FEXECVE', '#if 0 /* Disabled by patch */'),
    ('#ifdef HAVE_GETLOADAVG', '#if 0 /* Disabled by patch */')
]

if os.path.exists(posixmodule):
    with open(posixmodule, 'r') as file:
        content = file.read()
    for old, new in replacements:
        content = content.replace(old, new)
    with open(posixmodule, 'w') as file:
        file.write(content)
    print("✅ Patch applied successfully to posixmodule.c")
else:
    print("❌ File not found:", posixmodule)
