#!/bin/bash
# logsummary.sh - print a short summary of one log file

# 1. Exactly one argument
if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <logfile>"
    exit 1
fi

file="$1"

# 2. File must exist
if [ ! -e "$file" ]; then
    echo "Error: file '$file' does not exist"
    exit 2
fi

# 3. File must not be empty
if [ ! -s "$file" ]; then
    echo "Error: file '$file' is empty"
    exit 3
fi

# 4. Summary using command substitution
failed=$(grep -c "Failed password" "$file")
last=$(tail -n 1 "$file" | awk '{print $1, $2, $3}')

echo "File     : $file"
echo "Failed   : $failed"
echo "Last     : $last"

# 5. Success
exit 0
