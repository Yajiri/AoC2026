#!/usr/bin/env bash
set -euo pipefail

IMAGE=$(docker images -q python-env || true)

if [ -z "$IMAGE" ]; then
    echo "Building python-env..."
    docker build -t python-env .
fi

docker run --rm \
    -v "${PWD}:/workspace" \
    -w /workspace \
    python-env \
    bash -c '
    set -e

    echo "::group::Check Python formatting"
    ruff format --check python/
    echo "::endgroup::"
    '