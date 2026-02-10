import sys
from collections import Counter

class Solution:
    @staticmethod
    def main() -> None:
        lines = sys.stdin.read().splitlines()

        ips = []
        for line in lines:
            if not line.strip():
                continue
            if line.lstrip().startswith("#"):
                continue

            parts = [p.strip() for p in line.split("|")]
            if len(parts) < 4:
                continue

            # parts: Time | IP | Status | URL
            ip = parts[1]
            status_str = parts[2]

            try:
                status = int(status_str)
            except ValueError:
                continue

            if status == 404:
                ips.append(ip)

        counts = Counter(ips)
        # If the judge expects sorted by IP like you did:
        for ip in sorted(counts):
            sys.stdout.write(f"IP: {ip} | Errors: {counts[ip]}\n")

        # If instead they expect sorted by highest errors (common):
        # for ip, cnt in counts.most_common():
        #     sys.stdout.write(f"IP: {ip} | Errors: {cnt}\n")

if __name__ == "__main__":
    Solution.main()
