# Testing Guide

## Local build
```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## Test policy
- Use synthetic fixtures by default.
- Do not test on devices or accounts without authorization.
- Record model, firmware, tool version, date, and reproducible steps for hardware research.
- A passing unit test validates only the tested function; it does not establish jailbreak capability or firmware support.
