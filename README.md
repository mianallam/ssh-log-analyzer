# SSH Log Analyzer

A Python tool that reads a Linux SSH authentication log, counts failed
logins per IP address, and warns when an IP reaches a set limit
(possible brute-force attack).

## How to run

    python ssh_log_analyzer.py

## Sample output

    WARNING: 192.168.1.45 has 3 failed logins

## Notes

- `auth.log` is fake sample data with documentation-range IPs.
- Change `LIMIT` at the top of the script to adjust sensitivity.
- Defensive use only: analyze logs from systems you own or have permission to access.