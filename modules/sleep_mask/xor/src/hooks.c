#include <windows.h>
#include "tcg.h"

void mask();
void unmask();

WINBASEAPI DWORD WINAPI  KERNEL32$WaitForSingleObjectEx( HANDLE hHandle, DWORD dwMilliseconds, WINBOOL bAlertable );
WINBASEAPI LPVOID WINAPI KERNEL32$VirtualAlloc( LPVOID lpAddress, SIZE_T dwSize, DWORD flAllocationType, DWORD flProtect );

DWORD WINAPI _mskWaitForSingleObjectEx( HANDLE hHandle, DWORD dwMilliseconds, WINBOOL bAlertable ) {
    mask();
    int result = KERNEL32$WaitForSingleObjectEx( hHandle, dwMilliseconds, bAlertable );
    unmask();
    return result;
}