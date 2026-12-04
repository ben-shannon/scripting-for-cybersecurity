#!/bin/bash
# find_logs.sh - find every .log file under exam-data

count=0
total=0

# Process substitution (< <(...)) keeps the loop in the main shell,
# so count and total are still correct after the loop.
# -print0 / read -d '' makes it safe for file names with spaces.
while IFS= read -r -d '' f; do
    lines=$(wc -l < "$f")
    echo "$f : $lines lines"
    count=$((count + 1))
    total=$((total + lines))
done < <(find exam-data -type f -name "*.log" -print0)

echo "Logs found  : $count"
echo "Total lines : $total"
