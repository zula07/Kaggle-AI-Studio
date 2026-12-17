import ctypes as ct
from ctypes import wintypes

class Blob(ct.Structure):
    _fields_ = [("size",wintypes.DWORD),("data",ct.c_void_p)]

def protect(data, encrypt=True):
    buf = ct.create_string_buffer(data)
    src = Blob(len(data),ct.addressof(buf))
    dst = Blob()
    api = ct.windll.crypt32
    func = api.CryptProtectData if encrypt else api.CryptUnprotectData
    if not func(ct.byref(src),None,None,None,None,1,ct.byref(dst)):
        raise ct.WinError()
    try:
        return ct.string_at(dst.data,dst.size)
    finally:
        ct.windll.kernel32.LocalFree(ct.c_void_p(dst.data))
