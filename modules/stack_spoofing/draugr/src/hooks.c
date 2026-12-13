#include <windows.h>

#define spoof_arg( x ) ( ULONG_PTR )( x )

typedef struct {
    PVOID     ptr;
    DWORD     ssn;
    int       argc;
    ULONG_PTR args[10];
} FUNCTION_CALL;

ULONG_PTR spoof_call( FUNCTION_CALL* call );

WINBASEAPI DWORD WINAPI  KERNEL32$WaitForSingleObjectEx( HANDLE hHandle, DWORD dwMilliseconds, WINBOOL bAlertable );
WINBASEAPI LPVOID WINAPI KERNEL32$VirtualAlloc( LPVOID lpAddress, SIZE_T dwSize, DWORD flAllocationType, DWORD flProtect );

DWORD WINAPI _spfWaitForSingleObjectEx( HANDLE hHandle, DWORD dwMilliseconds, WINBOOL bAlertable ) {
    FUNCTION_CALL call = { 0 };

    call.ptr  = (PVOID)( KERNEL32$WaitForSingleObjectEx );
    call.argc = 3;

    call.args[0] = spoof_arg( hHandle );
    call.args[1] = spoof_arg( dwMilliseconds );
    call.args[2] = spoof_arg( bAlertable );

    return (DWORD)spoof_call( &call );
}

LPVOID WINAPI _spfVirtualAlloc( LPVOID lpAddress, SIZE_T dwSize, DWORD flAllocationType, DWORD flProtect ) {
    FUNCTION_CALL call = { 0 };

    call.ptr  = (PVOID)( KERNEL32$VirtualAlloc );
    call.argc = 4;

    call.args[0] = spoof_arg( lpAddress );
    call.args[1] = spoof_arg( dwSize );
    call.args[2] = spoof_arg( flAllocationType );
    call.args[3] = spoof_arg( flProtect );

    return (LPVOID)spoof_call( &call );
}
