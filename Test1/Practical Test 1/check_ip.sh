#!/bin/bash
# check_ip.sh - investigate one IP address

AUTH="exam-data/case/logs/auth.log"
FW="exam-data/case/logs/firewall.log"
IOC="exam-data/intel/iocs.txt"
LOGDIR="exam-data/case/logs"

# 1. Exactly one argument, and it must look like an IPv4 address
if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <ip-address>"
    exit 1
fi

ip="$1"

if ! [[ "$ip" =~ ^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
    echo "Error: '$ip' is not a valid IPv4 address"
    exit 1
fi

# Build an exact-match pattern: escape the dots, and require that the
# IP is not directly preceded or followed by a digit or a dot.
esc="${ip//./\\.}"
pattern="(^|[^0-9.])${esc}([^0-9.]|\$)"

# 2. Count failed and accepted lines for this exact IP
failed=$(grep "Failed password" "$AUTH" | grep -cE "$pattern")
accepted=$(grep "Accepted password" "$AUTH" | grep -cE "$pattern")

echo "IP       : $ip"
echo "Failed   : $failed"
echo "Accepted : $accepted"

# 3. Risk classification
if [ "$failed" -eq 0 ]; then
    risk="NONE"
elif [ "$failed" -le 4 ]; then
    risk="LOW"
elif [ "$failed" -le 9 ]; then
    risk="MEDIUM"
else
    risk="HIGH"
fi
echo "Risk     : $risk"

# 4. IOC check: exact, whole-line, fixed-string match
if grep -qxF "$ip" "$IOC"; then
    echo "IOC      : yes"
else
    echo "IOC      : no"
fi

# 5. Firewall lines for this address
fwlines=$(grep -E "$pattern" "$FW")
if [ -n "$fwlines" ]; then
    echo "Firewall :"
    echo "$fwlines"
else
    echo "Firewall : no entries"
fi

# 6. Warning if both failed and accepted logins exist
if [ "$failed" -gt 0 ] && [ "$accepted" -gt 0 ]; then
    echo "WARNING: successful login after failed attempts"
fi

#
