#!/usr/bin/env python3
import requests
import time
import argparse
import sys


def test_endpoint(url, runs=10, method='GET', data=None, headers=None):
    """Test endpoint speed with multiple runs."""
    times = []
    errors = 0

    for i in range(runs):
        try:
            start = time.time()
            if method.upper() == 'GET':
                response = requests.get(url, headers=headers)
            elif method.upper() == 'POST':
                response = requests.post(url, json=data, headers=headers)
            else:
                response = requests.request(method, url, json=data, headers=headers)

            response.raise_for_status()
            times.append(time.time() - start)
        except requests.exceptions.RequestException as e:
            errors += 1
            print(f"  Error on run {i + 1}: {e}", file=sys.stderr)

    if not times:
        print(f"\n{url}: All requests failed!")
        return

    avg_time = sum(times) / len(times)
    print(f"\n{url}:")
    print(f"  Average: {avg_time:.4f}s over {len(times)} successful runs")
    print(f"  Min: {min(times):.4f}s")
    print(f"  Max: {max(times):.4f}s")
    if errors:
        print(f"  Errors: {errors}/{runs}")


def main():
    parser = argparse.ArgumentParser(description='Test FastAPI endpoint speed')
    parser.add_argument('urls', nargs='+', help='URLs to test')
    parser.add_argument('-n', '--runs', type=int, default=10,
                        help='Number of runs per endpoint (default: 10)')
    parser.add_argument('-m', '--method', default='GET',
                        help='HTTP method (default: GET)')
    parser.add_argument('-H', '--header', action='append',
                        help='Add header (format: "Key: Value")')

    args = parser.parse_args()

    # Parse headers
    headers = {}
    if args.header:
        for h in args.header:
            key, value = h.split(':', 1)
            headers[key.strip()] = value.strip()

    print(f"Testing {len(args.urls)} endpoint(s) with {args.runs} runs each...\n")

    for url in args.urls:
        test_endpoint(url, runs=args.runs, method=args.method,
                      headers=headers if headers else None)


if __name__ == '__main__':
    main()
