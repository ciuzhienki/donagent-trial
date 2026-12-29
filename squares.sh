#!/usr/bin/env bash
set -eu
total=0
for ((i = 1; i <= 12345; i++)); do
  total=$((total + i * i))
done
printf '%s\n' "$total"
