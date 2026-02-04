#!/usr/bin/env bash
set -u

port=8000

python server.py "$port" &
server_pid=$!

cleanup() {
  kill "$server_pid" >/dev/null 2>&1 || true
  wait "$server_pid" >/dev/null 2>&1 || true
}
trap cleanup EXIT

ready=false
for _ in {1..20}; do
  status=$(curl -s -o /dev/null -w "%{http_code}" "http://localhost:${port}/hello" || true)
  if [[ "$status" == "200" ]]; then
    ready=true
    break
  fi
  sleep 0.2

done

if [[ "$ready" != true ]]; then
  echo "Server did not become ready" >&2
  exit 1
fi

status=$(curl -s -o /dev/null -w "%{http_code}" "http://localhost:${port}/hello")
if [[ "$status" != "200" ]]; then
  echo "Expected 200 for /hello, got ${status}" >&2
  exit 1
fi

status=$(curl -s -o /dev/null -w "%{http_code}" "http://localhost:${port}/missing")
if [[ "$status" != "404" ]]; then
  echo "Expected 404 for /missing, got ${status}" >&2
  exit 1
fi

status=$(curl -s -o /dev/null -w "%{http_code}" -X POST "http://localhost:${port}/hello")
if [[ "$status" != "405" ]]; then
  echo "Expected 405 for POST /hello, got ${status}" >&2
  exit 1
fi

printf "All checks passed.\n"
