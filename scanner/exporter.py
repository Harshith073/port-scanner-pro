"""
Export functionality for scan results (CSV and JSON)
"""

import json
import csv
from datetime import datetime

def export_to_json(scan_data, filename=None):
    """
    Export scan results to JSON format

    Args:
        scan_data (dict): Scan results with metadata
        filename (str): Output filename (optional)

    Returns:
        str: Filename of exported data
    """
    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"scan_results_{timestamp}.json"

    # Ensure .json extension
    if not filename.endswith('.json'):
        filename += '.json'

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(scan_data, f, indent=4, ensure_ascii=False)

    return filename

def export_to_csv(scan_data, filename=None):
    """
    Export scan results to CSV format

    Args:
        scan_data (dict): Scan results with metadata
        filename (str): Output filename (optional)

    Returns:
        str: Filename of exported data
    """
    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"scan_results_{timestamp}.csv"

    # Ensure .csv extension
    if not filename.endswith('.csv'):
        filename += '.csv'

    with open(filename, 'w', newline='', encoding='utf-8') as f:
        # Write metadata as comments
        f.write(f"# Port Scanner Pro - Scan Results\n")
        f.write(f"# Target: {scan_data.get('target', 'N/A')}\n")
        f.write(f"# IP Address: {scan_data.get('ip', 'N/A')}\n")
        f.write(f"# Scan Time: {scan_data.get('scan_time', 'N/A')}\n")
        f.write(f"# Total Ports Scanned: {scan_data.get('total_ports_scanned', 0)}\n")
        f.write(f"# Open Ports Found: {scan_data.get('open_ports_found', 0)}\n")
        f.write(f"# Banner Grabbing: {scan_data.get('banner_grabbing', False)}\n")
        f.write("#\n")

        # Write results
        if scan_data.get('results'):
            fieldnames = ['port', 'status', 'service', 'banner']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(scan_data['results'])

    return filename
