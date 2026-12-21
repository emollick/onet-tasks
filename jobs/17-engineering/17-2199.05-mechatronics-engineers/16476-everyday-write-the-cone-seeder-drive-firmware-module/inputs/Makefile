# Host build of the CS-400 cone drive unit tests (SWP-012 section 5)
# Keep all files in one folder.
#   make test   builds, runs, and writes test_results.txt

CC      ?= gcc
CFLAGS  := -std=c99 -Wall -Wextra -Wconversion -pedantic -Werror -O1

.PHONY: test clean

test: test_cone_drive
	@./test_cone_drive > test_results.txt; r=$$?; cat test_results.txt; exit $$r

test_cone_drive: cone_drive.c test_cone_drive.c cone_drive.h bsp_cone.h nv_test.h
	$(CC) $(CFLAGS) -o $@ cone_drive.c test_cone_drive.c

clean:
	rm -f test_cone_drive test_results.txt
