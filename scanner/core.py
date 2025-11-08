"""
Core port scanning functionality with multi-threading support
"""

import socket
import threading
from queue import Queue
from datetime import datetime
from .services import get_service_name
from .banner import grab_banner, extract_version_info

class PortScanner:
    """
    Multi-threaded port scanner class
    """

    def __init__(self, target, ports, timeout=1, threads=100, banner_grab=False):
        """
        Initialize the port scanner

        Args:
            target (str): Target IP address or hostname
            ports (list): List of ports to scan
            timeout (int): Socket connection timeout in seconds
            threads (int): Number of concurrent threads
            banner_grab (bool): Whether to perform banner grabbing
        """
        self.target = target
        self.ports = ports
        self.timeout = timeout
        self.threads = threads
        self.banner_grab = banner_grab
        self.results = []
        self.lock = threading.Lock()
        self.queue = Queue()

    def resolve_target(self):
        """
        Resolve hostname to IP address

        Returns:
            str: IP address or None if resolution fails
        """
        try:
            ip = socket.gethostbyname(self.target)
            return ip
        except socket.gaierror:
            return None

    def scan_port(self, ip, port):
        """
        Scan a single port

        Args:
            ip (str): Target IP address
            port (int): Port number to scan

        Returns:
            dict: Scan result with port, status, service, and banner info
        """
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((ip, port))

            if result == 0:
                service = get_service_name(port)
                banner = ""

                if self.banner_grab:
                    banner = grab_banner(ip, port, timeout=self.timeout)
                    banner = extract_version_info(banner)

                sock.close()
                return {
                    'port': port,
                    'status': 'OPEN',
                    'service': service,
                    'banner': banner
                }
            else:
                sock.close()
                return None
        except socket.timeout:
            return None
        except socket.error:
            return None
        except Exception:
            return None

    def worker(self, ip):
        """
        Worker thread function to process ports from queue

        Args:
            ip (str): Target IP address
        """
        while not self.queue.empty():
            try:
                port = self.queue.get(timeout=0.1)
                result = self.scan_port(ip, port)

                if result:
                    with self.lock:
                        self.results.append(result)

                self.queue.task_done()
            except:
                break

    def scan(self):
        """
        Perform the port scan

        Returns:
            dict: Scan results with metadata
        """
        print(f"\n[*] Starting Port Scanner Pro")
        print(f"[*] Target: {self.target}")

        # Resolve target to IP
        ip = self.resolve_target()
        if not ip:
            return {
                'error': f"Unable to resolve hostname: {self.target}",
                'results': []
            }

        print(f"[*] IP Address: {ip}")
        print(f"[*] Scanning {len(self.ports)} ports with {self.threads} threads")
        print(f"[*] Banner Grabbing: {'Enabled' if self.banner_grab else 'Disabled'}")
        print(f"[*] Scan started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

        # Populate queue with ports
        for port in self.ports:
            self.queue.put(port)

        # Start threads
        threads = []
        num_threads = min(self.threads, len(self.ports))

        for _ in range(num_threads):
            thread = threading.Thread(target=self.worker, args=(ip,))
            thread.daemon = True
            thread.start()
            threads.append(thread)

        # Wait for all threads to complete
        for thread in threads:
            thread.join()

        # Sort results by port number
        self.results.sort(key=lambda x: x['port'])

        scan_metadata = {
            'target': self.target,
            'ip': ip,
            'total_ports_scanned': len(self.ports),
            'open_ports_found': len(self.results),
            'scan_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'banner_grabbing': self.banner_grab,
            'results': self.results
        }

        return scan_metadata
