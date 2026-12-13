#include <windows.h>
#include "tcg.h"

typedef void ( *PICO_CONFIG_HOOKS )( char* dllBase, DWORD dllsz );
DWORD __ror13_ConfigureMask();

void setupHooks( char* srchooks, char* dsthooks, DLLDATA* data, char* dstdll );

/* called by the loader to initialize the sleep mask */
void setupMaskHooks( char* srchooks, char* dsthooks, DLLDATA* data, char* dstdll ) {

    /* grab the configuration function exported by our PICO */
    PICO_CONFIG_HOOKS pConfig = (PICO_CONFIG_HOOKS)PicoGetExport( srchooks, dsthooks, __ror13_ConfigureMask() );

    /* call the configuration function exported by our PICO */
    pConfig( dstdll, SizeOfDLL( data ) );

    /* continue the chain */
    setupHooks( srchooks, dsthooks, data, dstdll );
}
