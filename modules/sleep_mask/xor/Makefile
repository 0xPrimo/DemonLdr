CYRSTAL_LINKER	= cpl link
CC_64			= x86_64-w64-mingw32-gcc
CFLAGS			= -O1 -fno-jump-tables -shared -Wall -Wno-pointer-arith
NASM			= nasm

.PHONY: all x64 clean

all: x64

bin:
	mkdir -p bin


x64: bin
	@echo "[*] Compiling xor sleep mask module..."
	$(CC_64) -DWIN_X64 $(CFLAGS) -Iinclude -c src/mask.c -o bin/mask.x64.o
	$(CC_64) -DWIN_X64 $(CFLAGS) -Iinclude -c src/setup.c -o bin/setup.x64.o
	$(CC_64) -DWIN_X64 $(CFLAGS) -Iinclude -c src/hooks.c -o bin/hooks.x64.o

clean:
	rm -rf bin
