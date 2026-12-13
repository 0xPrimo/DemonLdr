x64:
    load "bin/pico.x64.o"
        make object +optimize

        mergelib "./libs/libtcg/libtcg.x64.zip"

        foreach %HOOKS: call %_ "hooks"

        addhook "KERNEL32$GetProcAddress" "_GetProcAddress"

        # export function that will free loader and run the dll
        exportfunc "FreeAndRun"

        export