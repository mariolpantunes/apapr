SHELL := /bin/bash
.PHONY: all clean

all clean:
	@$(MAKE) -C slides $@; \
	exit $$?
