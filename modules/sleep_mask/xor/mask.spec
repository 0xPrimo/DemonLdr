setup.x64:
    # hook loader win32 api calls
    .attach

    load "bin/setup.x64.o"
        merge

    # interface to our setup function
    redirect "setupHooks" "setupMaskHooks"

attach.x64:
    load "bin/mask.x64.o"
        merge

    load "bin/hooks.x64.o"
        merge

    generate $HKEY 128
    patch "g_xorkey" $HKEY

    attach  "KERNEL32$WaitForSingleObjectEx"    "_mskWaitForSingleObjectEx"

    protect "mask"
    protect "unmask"

hooks.x64:
    # hook dll's IAT
    .attach

    # export this to setupMaskHooks to pass configurations from the loader
    exportfunc "ConfigureMask"

    addhook "KERNEL32$WaitForSingleObjectEx"

