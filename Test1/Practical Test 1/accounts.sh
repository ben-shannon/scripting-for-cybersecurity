#!/bin/bash
# accounts.sh - summarise accounts from users.csv

CSV="exam-data/intel/users.csv"
AUTH="exam-data/case/logs/auth.log"

active=0
disabled=0

# IFS=, splits each line on commas; the || part handles a last line with no newline
while IFS=, read -r user role status dept || [ -n "$user" ]; do
    dept="${dept%$'\r'}"            # remove hidden carriage return (Windows line ending)
    status="${status%$'\r'}"

    # 1. Skip the header line
    [ "$user" = "username" ] && continue
    [ -z "$user" ] && continue

    # 2. Count Accepted password lines for exactly this user
    logins=$(grep -c "Accepted password for $user " "$AUTH")

    echo "$user | $role | $status | $dept | logins: $logins"

    # 3. Alert for a disabled account with successful logins
    if [ "$status" = "disabled" ] && [ "$logins" -gt 0 ]; then
        echo "ALERT: disabled account '$user' has $logins successful login(s)"
    fi

    # Count by status
    if [ "$status" = "active" ]; then
        active=$((active + 1))
    elif [ "$status" = "disabled" ]; then
        disabled=$((disabled + 1))
    fi
done < "$CSV"

# 4. Totals
echo "Active accounts   : $active"
echo "Disabled accounts : $disabled"
