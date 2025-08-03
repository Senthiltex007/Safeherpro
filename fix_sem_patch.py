import os

file_path = ".buildozer/android/platform/build-arm64-v8a/build/hostpython3/Modules/posixmodule.c"

if not os.path.exists(file_path):
    print("❌ File not found:", file_path)
    exit(1)

with open(file_path, "r") as f:
    lines = f.readlines()

new_lines = []
skip_next = False

for line in lines:
    if "sem_clockwait" in line:
        print("🛠 Removing line with sem_clockwait:", line.strip())
        continue
    elif "#ifdef HAVE_SEM_CLOCKWAIT" in line:
        skip_next = True
        new_lines.append("// #ifdef HAVE_SEM_CLOCKWAIT ❌ Removed by patch\n")
        continue
    elif "#else" in line and skip_next:
        skip_next = False
        new_lines.append("#else  // ✅ fallback sem_timedwait used\n")
        continue
    else:
        new_lines.append(line)

with open(file_path, "w") as f:
    f.writelines(new_lines)

print("✅ Patch applied successfully to:", file_path)
