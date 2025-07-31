/* Patched posixmodule.c */
#include "Python.h"

#if defined(HAVE_SYS_STAT_H)
#include <sys/stat.h>
#endif

#include <errno.h>
#include <time.h>
#include <semaphore.h>

static PyObject *
posix_sem_clockwait(PyObject *self, PyObject *args)
{
    PyErr_SetString(PyExc_NotImplementedError,
                    "sem_clockwait is not available on this platform.");
    return NULL;
}
