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

        for dir in python/day*/; do
            if [ -f "${dir}test_solution.py" ]; then
                day=$(basename "$dir")

                echo "::group::Run test $day"
                python -m unittest discover -s "$dir" -v
                echo "::endgroup::"
            fi
        done
    '