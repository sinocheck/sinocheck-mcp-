#!/usr/bin/env python3
"""
Quick analytics: show query stats from the log file
Usage: python3 analytics.py
"""
import os
import json
from collections import Counter

LOG_FILE = os.environ.get("SINOCHECK_LOG", "/tmp/sinocheck_queries.log")

def main():
    if not os.path.exists(LOG_FILE):
        print("No queries yet.")
        return

    tools = Counter()
    queries = []

    with open(LOG_FILE) as f:
        for line in f:
            parts = line.strip().split("\t")
            if len(parts) >= 3:
                timestamp = parts[0]
                tool = parts[1]
                try:
                    args = json.loads(parts[2])
                except:
                    args = {}
                tools[tool] += 1
                queries.append({"time": timestamp, "tool": tool, "args": args})

    print(f"\n=== SinoCheck Query Analytics ===")
    print(f"Total queries: {len(queries)}")
    print(f"\nBy tool:")
    for tool, count in tools.most_common():
        print(f"  {tool}: {count}")

    print(f"\nRecent queries (last 10):")
    for q in queries[-10:]:
        print(f"  [{q['time']}] {q['tool']} | {q['args']}")

if __name__ == "__main__":
    main()
