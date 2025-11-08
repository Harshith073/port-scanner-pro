# Port Scanner Pro

A lightweight cybersecurity utility designed to identify open ports and running services on target machines within a given IP range. Built with Python's socket and threading libraries for efficient multi-threaded scanning.

## Features

- **Multi-threaded Scanning**: Fast, concurrent port scanning using Python threading
- **Multiple Scan Modes**:
  - Quick Scan: Scans 21 most common ports
  - Full Range Scan: Scans all 65,535 ports
  - Custom Range: Scan specific ports or port ranges
- **Service Identification**: Automatically identifies common services running on open ports
- **Banner Grabbing**: Captures service version information and banners (optional)
- **Structured Output**: Results displayed in clean, formatted tables
- **Export Capabilities**: Save results to CSV or JSON formats
- **Offline Tool**: Works completely offline - perfect for learning and lab environments

## Legal Disclaimer

**⚠️ IMPORTANT: AUTHORIZED USE ONLY**

This tool is intended for:
- Educational purposes and learning network fundamentals
- Authorized security testing and penetration testing
- Network administration on systems you own or manage
- CTF competitions and security research with proper authorization

**You must have explicit written permission to scan any system you do not own.**

Unauthorized port scanning may:
- Violate computer fraud and abuse laws
- Breach terms of service agreements
- Constitute network intrusion
- Result in legal consequences

The authors assume no liability for misuse of this tool.

## Installation

### Requirements
- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/port-scanner-pro.git
cd port-scanner-pro
```

2. Make the script executable (Linux/Mac):
```bash
chmod +x port_scanner.py
```

3. Run the scanner:
```bash
python port_scanner.py --help
```

## Usage

### Basic Syntax
```bash
python port_scanner.py <target> [options]
```

### Scan Modes

#### Quick Scan (Most Common Ports)
Scans 21 most commonly used ports (HTTP, HTTPS, SSH, FTP, etc.)
```bash
python port_scanner.py 192.168.1.1 -q
```

#### Full Range Scan (All Ports)
Scans all 65,535 ports - this takes time!
```bash
python port_scanner.py 192.168.1.1 -f
```

#### Custom Port Range
Scan specific port ranges:
```bash
# Scan ports 1-1000
python port_scanner.py 192.168.1.1 -p 1-1000

# Scan specific ports
python port_scanner.py 192.168.1.1 -p 80,443,8080,3306

# Scan single port
python port_scanner.py 192.168.1.1 -p 80
```

### Advanced Options

#### Banner Grabbing
Enable banner grabbing to identify service versions:
```bash
python port_scanner.py 192.168.1.1 -q -b
```

#### Custom Threads and Timeout
```bash
# Use 200 threads with 2-second timeout
python port_scanner.py 192.168.1.1 -q -T 200 -t 2
```

#### Export Results
```bash
# Export to JSON
python port_scanner.py 192.168.1.1 -q --json scan_results.json

# Export to CSV
python port_scanner.py 192.168.1.1 -q --csv scan_results.csv

# Export to both formats
python port_scanner.py 192.168.1.1 -q --json results.json --csv results.csv
```

#### Verbose Mode
```bash
python port_scanner.py 192.168.1.1 -q -v
```

### Complete Examples

#### Example 1: Basic Web Server Scan
```bash
python port_scanner.py example.com -p 80,443,8080,8443
```

#### Example 2: Database Server Scan
```bash
python port_scanner.py 10.0.0.5 -p 3306,5432,1433,27017,6379
```

#### Example 3: Comprehensive Network Scan with Export
```bash
python port_scanner.py 192.168.1.10 -p 1-10000 -b -T 200 --json results.json
```

#### Example 4: Quick Security Assessment
```bash
python port_scanner.py internal-server.local -q -b --csv assessment.csv
```

## Command-Line Options

| Option | Description |
|--------|-------------|
| `target` | Target IP address or hostname (required) |
| `-q, --quick` | Quick scan (21 common ports) |
| `-f, --full` | Full scan (all 65,535 ports) |
| `-p, --ports` | Custom ports (e.g., "1-1000" or "80,443") |
| `-t, --timeout` | Connection timeout in seconds (default: 1) |
| `-T, --threads` | Number of concurrent threads (default: 100) |
| `-b, --banner` | Enable banner grabbing |
| `--json FILE` | Export results to JSON file |
| `--csv FILE` | Export results to CSV file |
| `-v, --verbose` | Verbose output |
| `--no-banner` | Suppress tool banner |

## How It Works

### Architecture

The port scanner uses a multi-threaded architecture:

1. **Target Resolution**: Resolves hostnames to IP addresses
2. **Queue-Based Processing**: Uses a thread-safe queue to distribute port scanning tasks
3. **Worker Threads**: Multiple worker threads process ports concurrently
4. **Socket Connections**: Attempts TCP connections to each port
5. **Service Identification**: Maps open ports to common services
6. **Banner Grabbing** (optional): Attempts to retrieve service banners
7. **Result Aggregation**: Collects and sorts results
8. **Display/Export**: Presents results in table format or exports to files

### Technical Details

- **Protocol**: TCP connection-based scanning
- **Concurrency**: Thread pool with configurable size (default: 100 threads)
- **Timeout**: Configurable socket timeout (default: 1 second)
- **Service Database**: Built-in mapping of 40+ common services
- **Banner Grabbing**: Attempts to receive data from open sockets

## Project Structure

```
port-scanner-pro/
├── scanner/
│   ├── __init__.py          # Package initialization
│   ├── core.py              # Core scanning logic
│   ├── services.py          # Service identification
│   ├── banner.py            # Banner grabbing functionality
│   ├── display.py           # Table display formatting
│   └── exporter.py          # CSV/JSON export
├── port_scanner.py          # Main CLI interface
├── requirements.txt         # Dependencies (none!)
└── README.md               # This file
```

## Output Examples

### Terminal Output
```
╔═══════════════════════════════════════════════════════════════════╗
║                      PORT SCANNER PRO v1.0                        ║
║            Lightweight Cybersecurity Network Utility              ║
╚═══════════════════════════════════════════════════════════════════╝

[*] Starting Port Scanner Pro
[*] Target: 192.168.1.1
[*] IP Address: 192.168.1.1
[*] Scanning 21 ports with 100 threads
[*] Banner Grabbing: Enabled
[*] Scan started at: 2025-11-08 10:30:15

====================================================================================================
PORT    STATUS    SERVICE              BANNER/VERSION
====================================================================================================
22      OPEN      SSH                  SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.5
80      OPEN      HTTP                 HTTP/1.1 200 OK Server: nginx/1.18.0
443     OPEN      HTTPS
====================================================================================================

[+] Scan Summary:
    Total Ports Scanned: 21
    Open Ports Found: 3
    Scan Completed: 2025-11-08 10:30:18
```

### JSON Export Format
```json
{
    "target": "192.168.1.1",
    "ip": "192.168.1.1",
    "total_ports_scanned": 21,
    "open_ports_found": 3,
    "scan_time": "2025-11-08 10:30:18",
    "banner_grabbing": true,
    "results": [
        {
            "port": 22,
            "status": "OPEN",
            "service": "SSH",
            "banner": "SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.5"
        }
    ]
}
```

## Common Services Detected

The tool can identify 40+ common services including:

- **Web Services**: HTTP, HTTPS, HTTP-Proxy
- **Remote Access**: SSH, Telnet, RDP, VNC
- **Email**: SMTP, POP3, IMAP (and SSL variants)
- **Databases**: MySQL, PostgreSQL, MS-SQL, MongoDB, Redis, Oracle
- **File Transfer**: FTP, TFTP, SMB
- **Directory Services**: LDAP, LDAPS
- **Other**: DNS, DHCP, SNMP, Syslog, and more

## Performance Tips

1. **Thread Count**: For faster scans, increase threads (up to 1000):
   ```bash
   python port_scanner.py target -q -T 500
   ```

2. **Timeout**: Reduce timeout for faster scans on local networks:
   ```bash
   python port_scanner.py 192.168.1.1 -q -t 0.5
   ```

3. **Banner Grabbing**: Disable for faster scans when version info isn't needed

4. **Network Considerations**: Respect network bandwidth and target system resources

## Educational Use Cases

This tool is perfect for:

- Learning TCP/IP networking fundamentals
- Understanding port-based service identification
- Practicing Python socket programming
- Exploring multi-threading concepts
- Studying basic ethical hacking techniques
- Network security lab exercises
- Cybersecurity certification preparation (CEH, OSCP, etc.)

## Limitations

- **TCP Only**: Does not perform UDP scanning
- **No Stealth Techniques**: Uses standard TCP connections (easily detectable)
- **No OS Fingerprinting**: Does not identify operating systems
- **Basic Banner Grabbing**: May not work with all services
- **No Evasion**: No firewall/IDS evasion capabilities

## Troubleshooting

### Permission Errors
Some systems may require elevated privileges for certain scans:
```bash
sudo python port_scanner.py target -q
```

### Firewall Blocking
Ensure your local firewall allows outbound connections.

### Target Unreachable
Verify target hostname/IP is correct and reachable:
```bash
ping target
```

### Slow Scans
- Reduce port range
- Increase thread count
- Reduce timeout value
- Disable banner grabbing

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This tool is provided for educational purposes. Use responsibly and legally.

## Version History

- **v1.0.0** (2025-11-08)
  - Initial release
  - Multi-threaded scanning
  - Quick, full, and custom scan modes
  - Banner grabbing
  - CSV/JSON export
  - Service identification

## Acknowledgments

Built with Python's standard library:
- `socket` - Network connections
- `threading` - Concurrent execution
- `argparse` - Command-line interface
- `csv` / `json` - Data export

## Support

For issues, questions, or contributions, please visit the GitHub repository.

---

**Remember: Always obtain proper authorization before scanning any network or system!**
