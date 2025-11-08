"""
Banner grabbing functionality for service version detection
"""

import socket

def grab_banner(ip, port, timeout=2):
    """
    Attempt to grab banner from a service

    Args:
        ip (str): Target IP address
        port (int): Target port number
        timeout (int): Connection timeout in seconds

    Returns:
        str: Banner information or empty string if unavailable
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((ip, port))

        # Try to receive banner
        try:
            banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
            sock.close()
            return banner
        except socket.timeout:
            # Some services require a request first
            try:
                # Send HTTP request for HTTP services
                if port in [80, 8080, 8443, 8888]:
                    sock.send(b'GET / HTTP/1.1\r\nHost: target\r\n\r\n')
                # Send SMTP EHLO for mail services
                elif port in [25, 587]:
                    sock.send(b'EHLO test\r\n')
                # Send generic request for others
                else:
                    sock.send(b'\r\n')

                banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
                sock.close()
                return banner
            except:
                sock.close()
                return ""
    except (socket.timeout, socket.error, ConnectionRefusedError):
        return ""
    except Exception:
        return ""

def extract_version_info(banner):
    """
    Extract version information from banner

    Args:
        banner (str): Banner text

    Returns:
        str: Extracted version info or original banner
    """
    if not banner:
        return "N/A"

    # Limit banner length for display
    banner = banner.replace('\n', ' ').replace('\r', '')
    if len(banner) > 100:
        return banner[:97] + "..."

    return banner
