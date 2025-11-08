#!/usr/bin/env python3
"""
Port Scanner Pro - A lightweight cybersecurity utility

IMPORTANT: This tool should ONLY be used on systems you own or have explicit
written permission to test. Unauthorized port scanning may be illegal in your
jurisdiction.

Author: Port Scanner Pro
Version: 1.0.0
"""

import argparse
import sys
from scanner.core import PortScanner
from scanner.services import get_quick_scan_ports
from scanner.display import display_results_table
from scanner.exporter import export_to_json, export_to_csv

def print_banner():
    """Print tool banner"""
    banner = """
╔═══════════════════════════════════════════════════════════════════╗
║                      PORT SCANNER PRO v1.0                        ║
║            Lightweight Cybersecurity Network Utility              ║
╚═══════════════════════════════════════════════════════════════════╝

⚠️  LEGAL WARNING: Only scan systems you own or have permission to test!
    Unauthorized scanning may violate laws and regulations.
"""
    print(banner)

def validate_port_range(port_str):
    """
    Validate and parse port range string

    Args:
        port_str (str): Port range string (e.g., "1-100" or "80,443,8080")

    Returns:
        list: List of port numbers

    Raises:
        ValueError: If port range is invalid
    """
    ports = []

    # Handle comma-separated ports
    if ',' in port_str:
        try:
            ports = [int(p.strip()) for p in port_str.split(',')]
        except ValueError:
            raise ValueError("Invalid port format. Use comma-separated numbers (e.g., 80,443,8080)")
    # Handle port range
    elif '-' in port_str:
        try:
            start, end = port_str.split('-')
            start, end = int(start.strip()), int(end.strip())
            if start > end:
                raise ValueError("Start port must be less than end port")
            if start < 1 or end > 65535:
                raise ValueError("Ports must be between 1 and 65535")
            ports = list(range(start, end + 1))
        except ValueError as e:
            if "invalid literal" in str(e):
                raise ValueError("Invalid port range format. Use format: START-END (e.g., 1-1000)")
            raise
    # Handle single port
    else:
        try:
            port = int(port_str.strip())
            if port < 1 or port > 65535:
                raise ValueError("Port must be between 1 and 65535")
            ports = [port]
        except ValueError:
            raise ValueError("Invalid port number")

    # Validate all ports are in valid range
    for port in ports:
        if port < 1 or port > 65535:
            raise ValueError(f"Port {port} is out of valid range (1-65535)")

    return ports

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Port Scanner Pro - Lightweight cybersecurity network utility",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Quick scan (common ports):
    python port_scanner.py 192.168.1.1 -q

  Full range scan (all 65535 ports):
    python port_scanner.py example.com -f

  Custom port range:
    python port_scanner.py 192.168.1.1 -p 1-1000

  Specific ports:
    python port_scanner.py 192.168.1.1 -p 80,443,8080,3306

  With banner grabbing:
    python port_scanner.py 192.168.1.1 -q -b

  Export results to JSON:
    python port_scanner.py 192.168.1.1 -q --json results.json

  Export results to CSV:
    python port_scanner.py 192.168.1.1 -q --csv results.csv

⚠️  LEGAL WARNING: Only scan systems you own or have explicit permission to test!
        """
    )

    parser.add_argument('target', help='Target IP address or hostname')

    # Scan mode options
    scan_mode = parser.add_mutually_exclusive_group(required=True)
    scan_mode.add_argument('-q', '--quick', action='store_true',
                          help='Quick scan (most common 21 ports)')
    scan_mode.add_argument('-f', '--full', action='store_true',
                          help='Full scan (all 65535 ports) - This will take time!')
    scan_mode.add_argument('-p', '--ports', type=str,
                          help='Custom ports (e.g., "1-1000" or "80,443,8080")')

    # Additional options
    parser.add_argument('-t', '--timeout', type=float, default=1,
                       help='Connection timeout in seconds (default: 1)')
    parser.add_argument('-T', '--threads', type=int, default=100,
                       help='Number of concurrent threads (default: 100)')
    parser.add_argument('-b', '--banner', action='store_true',
                       help='Enable banner grabbing for service version detection')

    # Export options
    parser.add_argument('--json', type=str, metavar='FILE',
                       help='Export results to JSON file')
    parser.add_argument('--csv', type=str, metavar='FILE',
                       help='Export results to CSV file')

    # Other options
    parser.add_argument('-v', '--verbose', action='store_true',
                       help='Verbose output')
    parser.add_argument('--no-banner', action='store_true',
                       help='Suppress tool banner')

    args = parser.parse_args()

    # Print banner unless suppressed
    if not args.no_banner:
        print_banner()

    # Determine which ports to scan
    try:
        if args.quick:
            ports = get_quick_scan_ports()
            if args.verbose:
                print(f"[*] Using quick scan mode: {len(ports)} common ports")
        elif args.full:
            ports = list(range(1, 65536))
            print(f"[!] Full port scan selected: This will scan all 65535 ports!")
            print(f"[!] This may take a considerable amount of time...")
            response = input("[?] Continue? (y/N): ")
            if response.lower() != 'y':
                print("[*] Scan cancelled.")
                sys.exit(0)
        else:  # Custom ports
            ports = validate_port_range(args.ports)
            if args.verbose:
                print(f"[*] Custom port range: {len(ports)} ports")
    except ValueError as e:
        print(f"[ERROR] {e}")
        sys.exit(1)

    # Validate thread count
    if args.threads < 1 or args.threads > 1000:
        print("[ERROR] Thread count must be between 1 and 1000")
        sys.exit(1)

    # Validate timeout
    if args.timeout <= 0:
        print("[ERROR] Timeout must be greater than 0")
        sys.exit(1)

    # Create scanner instance
    scanner = PortScanner(
        target=args.target,
        ports=ports,
        timeout=args.timeout,
        threads=args.threads,
        banner_grab=args.banner
    )

    # Perform scan
    try:
        scan_data = scanner.scan()

        # Check for errors
        if 'error' in scan_data:
            print(f"\n[ERROR] {scan_data['error']}")
            sys.exit(1)

        # Display results
        display_results_table(scan_data)

        # Export results if requested
        if args.json:
            json_file = export_to_json(scan_data, args.json)
            print(f"[+] Results exported to JSON: {json_file}")

        if args.csv:
            csv_file = export_to_csv(scan_data, args.csv)
            print(f"[+] Results exported to CSV: {csv_file}")

    except KeyboardInterrupt:
        print("\n\n[!] Scan interrupted by user. Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
