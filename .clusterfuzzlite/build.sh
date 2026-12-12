#!/bin/bash -eu
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
cd "$SRC/pain001-mockbank"
pip3 install --require-hashes -r requirements/poetry.txt
poetry config virtualenvs.create false
poetry install --only main --no-root
export PYTHONPATH="$SRC/pain001-mockbank:${PYTHONPATH:-}"
for fuzzer in fuzz/fuzz_*.py; do
  name="$(basename "$fuzzer" .py)"
  compile_python_fuzzer "$fuzzer" \
    --paths "$SRC/pain001-mockbank" \
    --add-data "fuzz/corpus/rules-example.yaml:corpus"
  if [ -d fuzz/corpus ]; then
    zip -jq "$OUT/${name}_seed_corpus.zip" fuzz/corpus/*
  fi
done
