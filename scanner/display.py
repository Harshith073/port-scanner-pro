"""
Display functionality for structured table output
"""

def display_results_table(scan_data):
    """
    Display scan results in a structured table format

    Args:
        scan_data (dict): Scan results with metadata
    """
    results = scan_data.get('results', [])

    if not results:
        print("\n[!] No open ports found.")
        return

    # Calculate column widths
    port_width = 8
    status_width = 10
    service_width = max(20, max(len(r.get('service', '')) for r in results) + 2)
    banner_width = 50

    # Print header
    print("\n" + "="*100)
    print(f"{'PORT':<{port_width}}{'STATUS':<{status_width}}{'SERVICE':<{service_width}}{'BANNER/VERSION':<{banner_width}}")
    print("="*100)

    # Print results
    for result in results:
        port = str(result.get('port', ''))
        status = result.get('status', '')
        service = result.get('service', '')
        banner = result.get('banner', '')

        # Truncate banner if too long
        if len(banner) > banner_width - 3:
            banner = banner[:banner_width - 3] + "..."

        print(f"{port:<{port_width}}{status:<{status_width}}{service:<{service_width}}{banner:<{banner_width}}")

    print("="*100)
    print(f"\n[+] Scan Summary:")
    print(f"    Total Ports Scanned: {scan_data.get('total_ports_scanned', 0)}")
    print(f"    Open Ports Found: {scan_data.get('open_ports_found', 0)}")
    print(f"    Scan Completed: {scan_data.get('scan_time', 'N/A')}\n")
