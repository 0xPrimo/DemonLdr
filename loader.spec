initpic.x64:
		make pic +optimize +gofirst
        run "services.spec"
        mergelib "./libs/libtcg/libtcg.x64.zip"

x64:
    load "bin/loader.x64.o"
        .initpic

        foreach %HOOKS: call %_ "setup"

        run "pico.spec"
            link "pico"

        foreach %TRANSFORMS : call %_ "init"
        push $DLL
            foreach %TRANSFORMS : call %_ "apply"
            prepend "length"
            link "dll"

        export


