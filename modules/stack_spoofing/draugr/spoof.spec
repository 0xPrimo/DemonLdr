setup.x64:
    # hook loader win32 api calls
    .attach

attach.x64:
    load "bin/spoof.x64.o"
        merge

    load "bin/draugr.x64.bin"
        linkfunc "draugr_stub"

    load "bin/hooks.x64.o"
        merge

    attach  "KERNEL32$WaitForSingleObjectEx"    "_spfWaitForSingleObjectEx"
    attach  "KERNEL32$VirtualAlloc"             "_spfVirtualAlloc"

hooks.x64:
    # hook dll's IAT
    .attach

    addhook "KERNEL32$VirtualAlloc"
    addhook "KERNEL32$WaitForSingleObjectEx"

