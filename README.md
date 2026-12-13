# DemonLdr

A modular User-Defined Reflective Loader for Havoc Framework built with Crystal Palace.

## Demo

[demo.webm](https://github.com/user-attachments/assets/2c97fd2f-7843-47a6-9158-3f05b8c845c7)

## Setup

1. Clone my fork that supports User-Defined Reflective Loader.
```
git clone https://github.com/0xPrimo/Havoc.git
cd Havoc
```

2. Follow the installation [docs](https://havocframework.com/docs/installation).
3. Install Crystal Palace linker by following the installation [docs](https://tradecraftgarden.org/docs.html).
4. Start Crystal Palace server:
```sh
cpl server
```
5. Clone repo
```sh
git clone https://github.com/0xPrimo/DemonLdr.git
cd DemonLdr
```

6. Build
```sh
make 
```

- build with docker:
```
docker build -t ubuntu-build .
docker run --rm -v "$(pwd)":/build ubuntu-build make
```

7. Load `DemonLdr.py`
8. A tab will appear at the top of havoc client, use it to configure the loader.

### bring your own tradecraft

> dprintf, __debugbreak() and x64dbg/windbg is your friend here

#### hooks
1. Read [simplehook](https://tradecraftgarden.org/simplehook.html) example documentation and use [xorhooks](https://tradecraftgarden.org/xorhooks.html) module as a template to implement your tradecraft.
2. add name and path of your tradecraft to `config.yaml`
```
    other:
        xorhooks: /path/to/xorhooks.spec
```

To hook more win32 apis add your hooking function to `hooks.c` also add it to the tradecraft spec file:
```
attach.x64:
    ...
    attach  "MODULE$Func"             "_spfFunc"
    ...
    
hooks.x64:
    ...
    addhook "MODULE$Func"
    ...
```

#### transform
1. Read [simpletransform](https://tradecraftgarden.org/simpletransform.html) example documentation and use [xor](https://tradecraftgarden.org/xor.html) module as a template to implement your transform algorithm.
2. add name and path of your transform algorithm to `config.yaml`
```
    transform:
        aes: /path/to/aes.spec
```

## Credits:
- [Tradecraft Garden](https://tradecraftgarden.org/tradecraft.html)
- [simplehook](https://tradecraftgarden.org/simplehook.html)
- [simpletransform](https://tradecraftgarden.org/simpletransform.html)
- [@rasta-mouse's demo](https://www.youtube.com/watch?v=QfdTA1_yxao)
- [@rasta-mouse's crystal-kit](https://github.com/rasta-mouse/Crystal-Kit)
- [CRTO II](https://www.zeropointsecurity.co.uk/course/red-team-ops-ii)
