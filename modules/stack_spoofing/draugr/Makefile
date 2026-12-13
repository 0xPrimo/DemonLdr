CYRSTAL_LINKER	= cpl link
CC_64			= x86_64-w64-mingw32-gcc
CFLAGS			= -O1 -fno-jump-tables -shared -Wall -Wno-pointer-arith
NASM			= nasm

.PHONY: all x64 clean

all: x64

bin:
	mkdir -p bin

x64: bin
	@echo "[*] Compiling draugr stack spoofing module..."
	$(CC_64) -DWIN_X64 $(CFLAGS) -Iinclude -c src/hooks.c -o bin/hooks.x64.o
	$(CC_64) -DWIN_X64 $(CFLAGS) -Iinclude -c src/spoof.c -o bin/spoof.x64.o

	$(NASM) src/draugr.asm -o bin/draugr.x64.bin


clean:
	rm -rf bin
