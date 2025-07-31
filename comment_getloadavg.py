path = ".buildozer/android/platform/build-arm64-v8a_armeabi-v7a/build/other_builds/" + \
       "hostpython3/desktop/hostpython3/Modules/posixmodule.c"

with open(path, "r") as f:
    lines = f.readlines()

with open(path, "w") as f:
    inside_block = False
    for line in lines:
        if "os_getloadavg_impl" in line:
            inside_block = True
        if inside_block:
            f.write("//" + line)
            if "}" in line:
                inside_block = False
        else:
            f.write(line)

print("✅ getloadavg block commented successfully")


