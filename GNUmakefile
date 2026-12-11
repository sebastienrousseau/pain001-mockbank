# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
# Standard Unix installation contract honoring PREFIX and DESTDIR.

include Makefile

PREFIX ?= /usr/local
DESTDIR ?=
BINDIR := $(DESTDIR)$(PREFIX)/bin
MANDIR := $(DESTDIR)$(PREFIX)/share/man/man1
BASHCOMPDIR := $(DESTDIR)$(PREFIX)/share/bash-completion/completions
ZSHCOMPDIR := $(DESTDIR)$(PREFIX)/share/zsh/site-functions
FISHCOMPDIR := $(DESTDIR)$(PREFIX)/share/fish/vendor_completions.d

.PHONY: install uninstall

install: man completions
	install -d "$(BINDIR)" "$(MANDIR)" "$(BASHCOMPDIR)" "$(ZSHCOMPDIR)" "$(FISHCOMPDIR)"
	printf '%s\n' '#!/usr/bin/env sh' 'exec python3 -m pain001_mockbank.server "$$@"' > "$(BINDIR)/pain001-mockbank"
	chmod 0755 "$(BINDIR)/pain001-mockbank"
	install -m 0644 build/man/pain001-mockbank.1 "$(MANDIR)/pain001-mockbank.1"
	install -m 0644 build/completions/pain001-mockbank.bash "$(BASHCOMPDIR)/pain001-mockbank"
	install -m 0644 build/completions/pain001-mockbank.zsh "$(ZSHCOMPDIR)/_pain001-mockbank"
	install -m 0644 build/completions/pain001-mockbank.fish "$(FISHCOMPDIR)/pain001-mockbank.fish"

uninstall:
	rm -f "$(BINDIR)/pain001-mockbank"
	rm -f "$(MANDIR)/pain001-mockbank.1"
	rm -f "$(BASHCOMPDIR)/pain001-mockbank"
	rm -f "$(ZSHCOMPDIR)/_pain001-mockbank"
	rm -f "$(FISHCOMPDIR)/pain001-mockbank.fish"
