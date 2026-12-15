"""COM message filter: retry calls that PowerPoint rejects while it is busy, instead of failing.

PowerPoint runs one instance per user. When the user has it open and is working in it (typing, a dialog, an autosave),
an automation call can come back as RPC_E_CALL_REJECTED ("Call was rejected by callee"). COM retries such calls by
itself when the calling thread has registered an IMessageFilter whose RetryRejectedCall asks for a retry. This pywin32
build has no IMessageFilter support, so the filter is a small COM object built with ctypes.

    import com_retry
    com_retry.install()      # once, on the thread that drives PowerPoint, before the first call
"""
import ctypes
from ctypes import POINTER, Structure, WINFUNCTYPE, byref, c_long, c_ubyte, c_ulong, c_ushort, c_void_p

import pythoncom  # noqa: F401  (initialises COM on this thread as a single-threaded apartment)


class GUID(Structure):
    _fields_ = [("Data1", c_ulong), ("Data2", c_ushort), ("Data3", c_ushort), ("Data4", c_ubyte * 8)]


def _guid(text):
    g = GUID()
    ctypes.oledll.ole32.CLSIDFromString(ctypes.c_wchar_p(text), byref(g))
    return bytes(g)


IID_IUNKNOWN = _guid("{00000000-0000-0000-C000-000000000046}")
IID_IMESSAGEFILTER = _guid("{00000016-0000-0000-C000-000000000046}")
E_NOINTERFACE = -2147467262
LIMIT_MS = 180_000  # give up (and let the call fail) after three minutes of "busy"

QueryInterfaceT = WINFUNCTYPE(c_long, c_void_p, POINTER(GUID), POINTER(c_void_p))
AddRefT = WINFUNCTYPE(c_ulong, c_void_p)
ReleaseT = WINFUNCTYPE(c_ulong, c_void_p)
HandleInComingCallT = WINFUNCTYPE(c_ulong, c_void_p, c_ulong, c_void_p, c_ulong, c_void_p)
RetryRejectedCallT = WINFUNCTYPE(c_ulong, c_void_p, c_void_p, c_ulong, c_ulong)
MessagePendingT = WINFUNCTYPE(c_ulong, c_void_p, c_void_p, c_ulong, c_ulong)


class _VTable(Structure):
    _fields_ = [("QueryInterface", QueryInterfaceT), ("AddRef", AddRefT), ("Release", ReleaseT),
                ("HandleInComingCall", HandleInComingCallT), ("RetryRejectedCall", RetryRejectedCallT),
                ("MessagePending", MessagePendingT)]


class _Filter(Structure):
    _fields_ = [("lpVtbl", POINTER(_VTable))]


def _qi(this, riid, ppv):
    if bytes(riid.contents) in (IID_IUNKNOWN, IID_IMESSAGEFILTER):
        ppv[0] = this
        return 0
    ppv[0] = None
    return E_NOINTERFACE


def _retry(this, htask, tick, reject_type):
    # 1 = SERVERCALL_REJECTED, 2 = SERVERCALL_RETRYLATER: wait 200 ms and try again, up to LIMIT_MS
    return 200 if tick < LIMIT_MS else 0xFFFFFFFF


_KEEP = []  # the filter and its callbacks must outlive every COM call


def install():
    """Register the retrying message filter for this thread (idempotent)."""
    if _KEEP:
        return
    vt = _VTable(QueryInterfaceT(_qi), AddRefT(lambda this: 1), ReleaseT(lambda this: 1),
                 HandleInComingCallT(lambda this, call_type, task, tick, info: 0),  # SERVERCALL_ISHANDLED
                 RetryRejectedCallT(_retry),
                 MessagePendingT(lambda this, task, tick, kind: 2))  # PENDINGMSG_WAITDEFPROCESS
    obj = _Filter(ctypes.pointer(vt))
    old = c_void_p()
    hr = ctypes.windll.ole32.CoRegisterMessageFilter(byref(obj), byref(old))
    if hr != 0:
        raise OSError(f"CoRegisterMessageFilter failed: {hr:#x}")
    _KEEP.extend([vt, obj])
