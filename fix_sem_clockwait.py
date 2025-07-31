path = ".buildozer/android/platform/build-arm64-v8a_armeabi-v7a/" + \
       "build/other_builds/hostpython3/desktop/hostpython3/Python/thread_pthread.h"

with open(path, "r") as f:
    lines = f.readlines()

with open(path, "w") as f:
    for line in lines:
        if "sem_clockwait(" in line:
            f.write("//" + line)
        else:
            f.write(line)

print("✅ sem_clockwait() line commented successfully.")
