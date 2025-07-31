import os

# Path to thread_pthread.h
target_file = ".buildozer/android/platform/build-arm64-v8a_armeabi-v7a/build/other_builds/hostpython3/desktop/hostpython3/Python/thread_pthread.h"

# Check if file exists
if not os.path.exists(target_file):
    print("❌ File not found:", target_file)
    exit(1)

# Read and patch
with open(target_file, "r") as f:
    lines = f.readlines()

patched_lines = []
for line in lines:
    if 'sem_clockwait(' in line:
        patched_lines.append('#ifdef HAVE_SEM_CLOCKWAIT\n')
        patched_lines.append(line)
        patched_lines.append('#else\n')
        patched_lines.append('    status = fix_status(ETIMEDOUT);  // fallback\n')
        patched_lines.append('#endif\n')
    else:
        patched_lines.append(line)

with open(target_file, "w") as f:
    f.writelines(patched_lines)

print("✅ sem_clockwait workaround applied.")
