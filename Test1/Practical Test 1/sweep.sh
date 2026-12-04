#!/bin/bash
# sweep.sh - IOC sweep and hash check

IOC="exam-data/intel/iocs.txt"
LOGS="exam-data/case/logs"
EVID="exam-data/case/evidence"

# ---------- Part 1: IOC sweep ----------
total=0

while IFS= read -r ind || [ -n "$ind" ]; do
    ind="${ind%$'\r'}"              # strip Windows line ending, if any
    [ -z "$ind" ] && continue       # skip blank lines

    seen=0
    for log in "$LOGS"/*.log; do
        [ -f "$log" ] || continue
        count=$(grep -cwF -- "$ind" "$log")
        if [ "$count" -gt 0 ]; then
            echo "$ind  $(basename "$log")  $count"
            seen=$((seen + 1))
            total=$((total + count))
        fi
    done

    echo "$ind seen in $seen log(s)"
done < "$IOC"

echo "Total matching lines: $total"
echo

# ---------- Part 2: hash check ----------
for f in "$EVID"/*; do
    [ -f "$f" ] || continue         # regular files only
    hash=$(md5sum "$f" | awk '{print $1}')
    if grep -qxF "$hash" "$IOC"; then
        echo "KNOWN BAD: $f"
    else
        echo "clean : $f"
    fi
done
