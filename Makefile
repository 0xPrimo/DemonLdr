CC_64			= x86_64-w64-mingw32-gcc
CFLAGS			= -O1 -fno-jump-tables -shared -Wall -Wno-pointer-arith

.PHONY: all x64 modules libtcg clean

all: x64

bin:
	mkdir -p bin

libtcg:
	@echo "[*] Compiling libtcg..."
	@make x64 -C libs/libtcg

modules:
	@echo "[*] Compiling modules..."
	@make x64 -C modules/sleep_mask/xor
	@make x64 -C modules/stack_spoofing/draugr
	@make x64 -C modules/transforms/base64
	@make x64 -C modules/transforms/xor

x64: bin modules libtcg
	@echo "[*] Compiling loader..."
	$(CC_64) -DWIN_X64 $(CFLAGS) -Iinclude -c src/loader.c -o bin/loader.x64.o
	$(CC_64) -DWIN_X64 $(CFLAGS) -Iinclude -c src/pico.c -o bin/pico.x64.o
	$(CC_64) -DWIN_X64 $(CFLAGS) -Iinclude -c src/services.c -o bin/services.x64.o


clean:
	rm -rf bin
	@make clean -C libs/libtcg
	@make clean -C modules/sleep_mask/xor
	@make clean -C modules/stack_spoofing/draugr
	@make clean  -C modules/transforms/base64
	@make clean -C modules/transforms/xor
