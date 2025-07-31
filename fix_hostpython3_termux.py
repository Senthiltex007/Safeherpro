import os

files_to_patch = {
    "Modules/posixmodule.c": {
        "search": "getloadavg(loadavg, 3)!=3",
        "replace": "0  // getloadavg removed for Android termux"
    },
    "Python/thread_pthread.h": {
        "search": "sem_clockwait(thelock, CLOCK_MONOTONIC, &ts)",
        "replace": "sem_timedwait(thelock, &ts)"
    },
    "Include/internal/pycore_fileutils.h": {
        "search": "#ifdef HAVE_FEXECVE",
        "replace": "#if 0  // Disabled HAVE_FEXECVE for Termux"
    }
}

base_path = ".buildozer/android/platform/build-arm64-v8a_armeabi-v7a/build/other_builds/hostpython3/desktop/hostpython3"

patched = 0

for rel_path, patch in files_to_patch.items():
    full_path = os.path.join(base_path, rel_path)
    if not os.path.exists(full_path):
        print(f"File not found: {full_path}")
        continue

    with open(full_path, "r") as f:
        content = f.read()

    if patch["search"] not in content:
        print(f"Pattern not found in: {rel_path}")
        continue

    new_content = content.replace(patch["search"], patch["replace"])

    with open(full_path, "w") as f:
        f.write(new_content)
    patched += 1
    print(f"✅ Patched: {rel_path}")

print(f"\n✔️ Total files patched: {patched}")
