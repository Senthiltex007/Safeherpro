from pythonforandroid.recipe import CPython3Recipe

class HostPython3Recipe(CPython3Recipe):
    version = "3.8.10"
    url = "https://www.python.org/ftp/python/{version}/Python-{version}.tar.xz"
    depends = []
    patches = ["disable-sem-clockwait.patch"]

recipe = HostPython3Recipe()
