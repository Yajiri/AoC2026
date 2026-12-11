name: Python Formatting

on:
  pull_request:
    branches:
      - main

jobs:
  formatting:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v4

      - name: Make script executable
        run: chmod +x run_format.sh

      - name: Check formatting
        run: ./run_format.sh