#!/usr/bin/env bash
set -eu
total=0
for ((i = 1; i <= 4000; i++)); do
  total=$((total + 2 * i - 1))
done
printf '%s\n' "$total"
