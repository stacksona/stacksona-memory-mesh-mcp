#!/usr/bin/env bash
# Install a checksum-pinned official MCP Registry publisher for CI.
set -euo pipefail
output="${1:?output path required}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
archive=mcp-publisher_linux_amd64.tar.gz
curl --fail --silent --show-error --location --output "$tmp/$archive" "https://github.com/modelcontextprotocol/registry/releases/download/v1.8.41/$archive"
(cd "$tmp" && printf '%s  %s\n' 19c312e8ca959461cdcd66dd64439a0cbfba0ba0ad546faf9ab2b69d66955821 "$archive" | sha256sum --check)
tar -xzf "$tmp/$archive" -C "$tmp" mcp-publisher
install -m 0755 "$tmp/mcp-publisher" "$output"
