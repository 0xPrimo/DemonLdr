#include <windows.h>
#include "tcg.h"

char   g_xorkey[128] = { 1 };
char*  g_address;
DWORD  g_size;

void ConfigureMask( char* dllcode, DWORD dllsize ) {
    g_address = dllcode;
    g_size    = dllsize;
}

void applyxor(char * data, DWORD len) {
    for (DWORD x = 0; x < len; x++) {
        data[x] ^= g_xorkey[x % 128];
    }
}

void mask() {
    dprintf( "mask memory\n" );
    if (g_address)
        applyxor( g_address, g_size );
}

void unmask() {
    dprintf( "unmask memory\n" );
    if (g_address)
        applyxor( g_address, g_size );
}