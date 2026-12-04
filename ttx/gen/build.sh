#!/bin/bash
set -e
cd ~/ttx && python3 gen/pack.py && cd src && ~/tools/sjasmplus/sjasmplus --nologo --lst=../build/main.lst main.asm 2>&1 | grep -iE "error|code end"
