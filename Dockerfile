FROM ubuntu:latest
RUN apt-get update && apt-get install -y mingw-w64 make zip nasm
WORKDIR /build
