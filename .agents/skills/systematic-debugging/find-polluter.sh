#!/usr/bin/env bash
# Bisection script to find which test creates unwanted files/state
# Usage: ./find-polluter.sh <file_or_dir_to_check> <test_pattern>
# Example: ./find-polluter.sh '.git' 'src/**/*.test.ts'

set -e

if [ $# -ne 2 ]; then
  echo "Usage: $0 <file_to_check> <test_pattern>"
  echo "Example: $0 '.git' 'src/**/*.test.ts'"
  exit 1
fi

POLLUTION_CHECK="$1"
TEST_PATTERN="$2"

echo "🔍 Searching for test that creates: $POLLUTION_CHECK"
echo "Test pattern: $TEST_PATTERN"
echo ""

# Get list of test files (find . emits ./-prefixed paths, so accept the
# pattern written with or without a leading ./)
TEST_PATTERN="${TEST_PATTERN#./}"
# Convert the glob to a regular expression: '**/' matches zero or more
# directory levels, and '*' and '?' do not match '/'.
TEST_REGEX=$(printf '%s\n' "$TEST_PATTERN" | sed \
  -e 's/[.+^$(){}|\\]/\\&/g' \
  -e $'s/\\*\\*\\//\001/g' \
  -e $'s/\\*\\*/\002/g' \
  -e 's/\*/[^\/]*/g' \
  -e 's/?/[^\/]/g' \
  -e $'s/\001/(.*\\/)?/g' \
  -e $'s/\002/.*/g')
TEST_FILES=$(find . -type f | grep -E "^\./$TEST_REGEX\$" | sort || true)
if [ -z "$TEST_FILES" ]; then
  TOTAL=0
else
  TOTAL=$(printf '%s\n' "$TEST_FILES" | wc -l | tr -d ' ')
fi

echo "Found $TOTAL test files"
echo ""

if [ -e "$POLLUTION_CHECK" ]; then
  echo "Error: $POLLUTION_CHECK already exists. Move or remove it, then run this script again." >&2
  exit 2
fi

if [ "$TOTAL" -eq 0 ]; then
  echo "Error: no test files match $TEST_PATTERN." >&2
  exit 2
fi

LOG=$(mktemp)
trap 'rm -f "$LOG"' EXIT
FAILED=0
COUNT=0
while IFS= read -r TEST_FILE; do
  COUNT=$((COUNT + 1))

  echo "[$COUNT/$TOTAL] Testing: $TEST_FILE"

  # Run the test
  if ! npm test "$TEST_FILE" < /dev/null > "$LOG" 2>&1; then
    FAILED=$((FAILED + 1))
    echo "   The test command failed. Last lines of its output:"
    tail -n 20 "$LOG"
  fi

  # Check if pollution appeared
  if [ -e "$POLLUTION_CHECK" ]; then
    echo ""
    echo "🎯 FOUND POLLUTER!"
    echo "   Test: $TEST_FILE"
    echo "   Created: $POLLUTION_CHECK"
    echo ""
    echo "Pollution details:"
    ls -la "$POLLUTION_CHECK"
    echo ""
    echo "To investigate:"
    echo "  npm test $TEST_FILE    # Run just this test"
    echo "  cat $TEST_FILE         # Review test code"
    exit 1
  fi
done <<< "$TEST_FILES"

echo ""
if [ "$FAILED" -gt 0 ]; then
  echo "No polluter found, but $FAILED of $TOTAL test commands failed and may not have run the tests. Check the output above." >&2
  exit 2
fi
echo "✅ No polluter found - all tests clean!"
exit 0
