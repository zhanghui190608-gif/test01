#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${BASH_VERSION:-}" ]]; then
  echo "错误：请使用 bash 运行此脚本。" >&2
  echo "修复：执行 'bash hello.sh' 或确保系统已安装 bash。" >&2
  exit 1
fi

echo "新年好"
