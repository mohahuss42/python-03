#!/usr/bin/env python3

table = 0
while table <= 10:
    print(f"Table of {table}:", end="")
    mult = 0
    while mult <= 10:
        print(f" {table * mult}", end="")
        mult += 1
    print()
    table += 1