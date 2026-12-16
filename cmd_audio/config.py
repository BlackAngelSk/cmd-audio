"""Configuration constants, themes, presets, scene packs, and terminal profiles."""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

# ---------------------------------------------------------------------------
# ANSI escape codes
# ---------------------------------------------------------------------------
RESET = "\033[0m"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
CLEAR = "\033[2J\033[H"

GREEN_BRIGHT = "\033[92m"
GREEN_DIM = "\033[32m"
GREEN_DARK = "\033[2;32m"
STATUS_OK = "\033[92m"
STATUS_WARN = "\033[93m"
STATUS_CRIT = "\033[91m"

# ---------------------------------------------------------------------------
# Word lists
# ---------------------------------------------------------------------------
ALERT_WORDS = ["ACCESS", "OVERRIDE", "BYPASS", "DECRYPT", "INJECT", "TRACE"]
LOG_ACTIONS = ["Handshake", "Route", "Cipher", "Token", "Tunnel", "Node", "Trace"]
TARGETS = ["corp-gw", "bank-node", "sat-relay", "cdn-edge", "sec-ops", "mail-spool", "black-ice"]
PORTS = ["22", "25", "53", "80", "110", "143", "443", "3389", "8080"]

HACKNET_OPERATIONS = [
    "sys_exec",
    "file_copy",
    "net_scan",
    "crack_pass",
    "port_knock",
    "exploit",
    "exfil",
    "cover_track",
    "install_trojan",
    "backdoor",
    "keylog",
    "proxy_chain",
]

FIREWALL_STATES = ["OFFLINE", "FIREWALL_ACTIVE", "ICE_DETECTED", "WALL_BREACH", "FIREWALL_DOWN"]

ADMIN_NOTICES = [
    "admin_alert: unauthorized access detected",
    "admin_notice: system intrusion on port {port}",
    "admin_alert: suspicious process spawned",
    "security: anomalous network traffic",
    "alert: privilege escalation attempt blocked",
    "warning: encryption keyspace compromised",
]

FILE_OPS = [
    "bank_vault.dat",
    "encryption.key",
    "admin_pass.txt",
    "client_data.zip",
    "security_config.xml",
    "user_db.sql",
    "source_code.tar.gz",
    "exploit_payload.bin",
]

NODE_TYPES = ["MAINFRAME", "ROUTER", "PROXY", "FIREWALL", "DATABASE", "WORKSTATION", "SERVER"]

# ---------------------------------------------------------------------------
# New hacking style word lists
# ---------------------------------------------------------------------------

PROCESS_NAMES = [
    "sshd", "nginx", "mysqld", "postgres", "redis-server", "cron", "systemd",
    "docker-proxy", "containerd", "kubelet", "etcd", "node", "python3", "java",
    "php-fpm", "mongod", "elasticsearch", "logstash", "kibana", "grafana",
    "prometheus", "alertmanager", "consul", "vault", "terraform", "ansible",
    "salt-minion", "puppet", "chef-client", "supervisord", "gunicorn",
    "celery", "rabbitmq", "memcached", "haproxy", "nginx-ingress",
    "istio-proxy", "envoy", "caddy", "traefik", "squid",
]

PROCESS_STATES = ["R", "S", "D", "Z", "T", "W", "I"]

SYSLOG_MESSAGES = [
    "Failed password for root from {ip} port {port} ssh2",
    "Accepted publickey for admin from {ip} port {port} ssh2",
    "sudo: {user} : TTY=pts/0 ; PWD=/root ; USER=root ; COMMAND=/bin/bash",
    "session opened for user {user} by (uid=0)",
    "session closed for user {user}",
    "pam_unix(sshd:auth): authentication failure; logname= uid=0 euid=0 tty=ssh ruser= rhost={ip}",
    "BREAK-IN ATTEMPT from {ip}",
    "UFW BLOCK IN=eth0 OUT= SRC={ip} DST={ip} PROTO=TCP SPT={port} DPT=443",
    "kernel: [UFW BLOCK] IN=eth0 OUT= SRC={ip} DST={ip} LEN=40 PROTO=TCP",
    "sshd[{pid}]: Received disconnect from {ip} port {port}:11: Bye Bye",
    "CRON[{pid}]: (root) CMD (/usr/bin/certbot renew --quiet)",
    "systemd[1]: Started Session {count} of user {user}",
    "docker[{pid}]: time=\"2026-01-01T00:00:00Z\" level=info msg=\"container started\"",
    "nginx: {ip} - - \"GET /admin HTTP/1.1\" 401 0",
    "mysqld: Access denied for user '{user}'@'{ip}' (using password: YES)",
    "sshd[{pid}]: Invalid user {user} from {ip} port {port}",
    "polkitd[1000]: Registered Authentication Agent",
    "NetworkManager[456]: <info> device (eth0): state change: activated",
    "systemd-resolved[{pid}]: Server returned error NXDOMAIN",
    "audit[{pid}]: AVC avc: denied read for pid={pid} comm=\"ssh\"",
]

SYSLOG_SEVERITIES = ["EMERG", "ALERT", "CRIT", "ERR", "WARN", "NOTICE", "INFO", "DEBUG"]

FILESYSTEM_ENTRIES = [
    ("/etc", "drwxr-xr-x", "root", "root", "4096"),
    ("/etc/passwd", "-rw-r--r--", "root", "root", "2847"),
    ("/etc/shadow", "-rw-r-----", "root", "shadow", "1523"),
    ("/etc/ssh", "drwxr-xr-x", "root", "root", "4096"),
    ("/etc/ssh/sshd_config", "-rw-r--r--", "root", "root", "3214"),
    ("/var/log", "drwxr-xr-x", "syslog", "adm", "4096"),
    ("/var/log/auth.log", "-rw-r-----", "syslog", "adm", "847293"),
    ("/var/log/syslog", "-rw-r-----", "syslog", "adm", "1248576"),
    ("/root", "drwx------", "root", "root", "4096"),
    ("/root/.ssh", "drwx------", "root", "root", "4096"),
    ("/root/.ssh/id_rsa", "-rw-------", "root", "root", "3243"),
    ("/root/.ssh/authorized_keys", "-rw-------", "root", "root", "741"),
    ("/home", "drwxr-xr-x", "root", "root", "4096"),
    ("/home/user", "drwxr-xr-x", "user", "user", "4096"),
    ("/tmp", "drwxrwxrwt", "root", "root", "4096"),
    ("/tmp/.backdoor", "-rwxr-xr-x", "www-data", "www-data", "18432"),
    ("/opt", "drwxr-xr-x", "root", "root", "4096"),
    ("/opt/c2", "drwx------", "operator", "operator", "4096"),
    ("/usr/bin", "drwxr-xr-x", "root", "root", "12288"),
    ("/usr/sbin", "drwxr-xr-x", "root", "root", "8192"),
    ("/proc", "dr-xr-xr-x", "root", "root", "0"),
    ("/dev/shm", "drwxrwxrwt", "root", "root", "4096"),
    ("/srv", "drwxr-xr-x", "root", "root", "4096"),
    ("/var/www", "drwxr-xr-x", "www-data", "www-data", "4096"),
    ("/var/www/html", "drwxr-xr-x", "www-data", "www-data", "4096"),
    ("/var/www/html/config.php", "-rw-r-----", "www-data", "www-data", "2048"),
    ("/database.db", "-rw-r--r--", "www-data", "www-data", "52428800"),
    ("/backup.tar.gz", "-rw-------", "root", "root", "8388608"),
]

DNS_SUBDOMAINS = [
    "admin", "mail", "webmail", "ftp", "ssh", "vpn", "api", "dev", "staging",
    "test", "beta", "internal", "intranet", "portal", "gateway", "proxy",
    "cdn", "static", "assets", "img", "media", "db", "database", "redis",
    "elastic", "kibana", "grafana", "jenkins", "gitlab", "ci", "cd",
    "docker", "k8s", "kube", "ns1", "ns2", "mx", "mx1", "mx2",
    "autodiscover", "autoconfig", "remote", "desktop", "backup", "monitor",
    "nagios", "zabbix", "splunk", "elk", "siem", "waf", "ids", "ips",
    "vpn1", "vpn2", "jump", "bastion", "relay", "wireguard", "openvpn",
]

DNS_RECORD_TYPES = ["A", "AAAA", "MX", "TXT", "CNAME", "NS", "SOA", "SRV", "PTR", "CAA"]

DNS_DOMAINS = [
    "corp.net", "megacorp.io", "darknet.onion", "blackice.org",
    "cyberdyne.com", "skynet.ai", "aperture.lab", "tyrell.co",
    "weyland.net", "osiris.io", "nexus.dev", "shadow.net",
]

DB_TABLES = [
    "users", "accounts", "sessions", "tokens", "permissions", "roles",
    "credentials", "payments", "transactions", "orders", "products",
    "audit_log", "api_keys", "secrets", "config", "backups",
    "notifications", "messages", "files", "uploads", "logs",
    "admin_users", "superadmin", "master_keys", "certificates",
]

DB_COLUMNS = [
    "id", "username", "password_hash", "email", "salt", "token",
    "created_at", "updated_at", "last_login", "ip_address", "user_agent",
    "is_admin", "is_active", "api_key", "secret", "private_key",
    "credit_card", "ssn", "phone", "address", "balance", "amount",
]

REGISTER_NAMES = [
    "RAX", "RBX", "RCX", "RDX", "RSI", "RDI", "RBP", "RSP",
    "R8", "R9", "R10", "R11", "R12", "R13", "R14", "R15",
    "RIP", "EFLAGS", "CS", "DS", "SS", "ES", "FS", "GS",
]

# ---------------------------------------------------------------------------
# New visual module word lists (buffer-overflow, geo-trace, etc.)
# ---------------------------------------------------------------------------

# Buffer overflow
EXPLOIT_TYPES = ["remote-bof", "local-bof", "heap-overflow", "stack-overflow", "SEH-overwrite", "use-after-free"]
NOP_SLED_CHARS = ["\x90", "NOP", "INT", "XOR", "MOV"]
SHELLCODE_PAYLOADS = [
    "bind_shell_tcp:4444",
    "reverse_shell:192.168.1.1:31337",
    "meterpreter_reverse_tcp",
    "exec_cmd:/bin/sh -i",
    "add_user:backdoor:pass123",
    "download_exec:http://evil/payload.exe",
]

# Geo trace
CITIES = [
    ("Moscow", 55.7558, 37.6173), ("London", 51.5074, -0.1278),
    ("New York", 40.7128, -74.0060), ("Tokyo", 35.6762, 139.6503),
    ("Beijing", 39.9042, 116.4074), ("Sydney", -33.8688, 151.2093),
    ("Berlin", 52.5200, 13.4050), ("Paris", 48.8566, 2.3522),
    ("Dubai", 25.2048, 55.2708), ("Singapore", 1.3521, 103.8198),
    ("Mumbai", 19.0760, 72.8777), ("Toronto", 43.6532, -79.3832),
    ("Sao Paulo", -23.5505, -46.6333), ("Cairo", 30.0444, 31.2357),
    ("Seoul", 37.5665, 126.9780), ("Amsterdam", 52.3676, 4.9041),
    ("Stockholm", 59.3293, 18.0686), ("Helsinki", 60.1699, 24.9384),
    ("Zurich", 47.3769, 8.5417), ("Warsaw", 52.2297, 21.0122),
    ("Prague", 50.0755, 14.4378), ("Bratislava", 48.1486, 17.1077),
]
ISP_NAMES = ["Rostelecom", "Deutsche Telekom", "Orange", "BT Group", "China Telecom",
             "NTT Communications", "Comcast", "Verizon", "Level3", "Cogent",
             "GTT", "Telia Carrier", "Tata Communications", "CenturyLink",
             "Singtel", "Telstra", "KDDI", "LGU+", "SK Broadband", "O2"]
AS_NUMBERS = ["AS15169", "AS8075", "AS32934", "AS16509", "AS13335",
              "AS24940", "AS36351", "AS20940", "AS45102", "AS54113",
              "AS16276", "AS14061", "AS9370", "AS2510", "AS47232",
              "AS4134", "AS4808", "AS4837", "AS9929", "AS10010",
              "AS20473", "AS16265", "AS3223", "AS1239", "AS174",
              "AS6453", "AS6762", "AS1299", "AS2914", "AS3257",
              "AS3356", "AS5511", "AS6830", "AS6939", "AS7018",
              "AS7132", "AS7922", "AS20001", "AS20115", "AS30036",
              "AS40065", "AS50001", "AS60068", "AS701", "AS702",
              "AS703", "AS704", "AS705", "AS706", "AS707"]

# VHS glitch
VHS_TIMESTAMPS = ["00:00:00:01", "00:12:47:15", "01:23:45:22", "02:34:56:07",
                  "03:45:12:30", "04:56:23:18", "05:14:37:02", "06:01:59:59"]
VHS_TRACKING_MODES = ["SP", "LP", "SLP", "EP"]
VHS_TAPE_LABELS = ["MAXELL HGX Gold", "TDK SA-X", "Fuji Pro", "Sony V", "JVC Super",
                   "BASF Chrome", "Panasonic Premium", "Memorex HS"]

# Radar sweep
RADAR_BLIP_TYPES = ["HOSTILE", "UNKNOWN", "FRIENDLY", "CIVILIAN", "SUSPECT", "DECOY"]

# Particle systems
PARTICLE_CHARS = ["*", ".", ":", "+", "#", "@", "%", "~", "o", "O", "0", "✦", "✧", "◈", "★"]

# Payload builder
PAYLOAD_TYPES = ["windows/meterpreter/reverse_tcp", "linux/x64/shell_reverse_tcp",
                 "osx/x64/exec", "android/meterpreter/reverse_tcp",
                 "python/meterpreter/reverse_tcp", "php/reverse_php",
                 "java/jsp_shell_reverse_tcp", "windows/x64/exec"]
PAYLOAD_ENCODERS = ["x86/shikata_ga_nai", "x64/zutto_dekiru", "generic/none",
                    "x86/fnstenv_mov", "x86/countdown", "x86/call4_dword_xor"]
PAYLOAD_STAGES = ["stageless", "staged", "stage1", "stage2", "final"]

# SQL injection
SQLI_TECHNIQUES = ["UNION SELECT", "ERROR-BASED", "TIME-BASED", "BOOLEAN-BASED",
                   "OUT-OF-BAND", "STACKED QUERIES", "BLIND SQLI"]
SQLI_PAYLOADS = [
    "' OR 1=1 --", "'; DROP TABLE users --", "' UNION SELECT @@version --",
    "' WAITFOR DELAY '0:0:5' --", "1' AND 1=CONVERT(int, @@version) --",
    "' OR '1'='1", "admin' --", "' UNION SELECT table_name,column_name FROM information_schema.columns --",
]
DB_VERSIONS = ["MySQL 8.0.32", "PostgreSQL 15.1", "MSSQL 2019", "Oracle 19c",
               "SQLite 3.40", "MariaDB 10.11", "MongoDB 6.0", "Firebird 4.0"]

# VPN tunnel
VPN_PROTOCOLS = ["WireGuard", "OpenVPN", "IPSec/IKEv2", "L2TP", "PPTP", "SSTP", "SoftEther"]
VPN_CIPHERS = ["ChaCha20-Poly1305", "AES-256-GCM", "AES-128-GCM", "Camellia-256",
               "Twofish-256", "Serpent-256"]

# Docker / K8s
CONTAINER_IMAGES = ["nginx:latest", "ubuntu:22.04", "alpine:3.18", "python:3.11",
                    "postgres:15", "redis:7", "node:20", "golang:1.21", "mariadb:10",
                    "traefik:latest", "busybox:1.36", "httpd:latest"]
K8S_POD_PHASES = ["Running", "Pending", "Succeeded", "Failed", "Unknown", "CrashLoopBackOff"]
K8S_NODE_ROLES = ["control-plane", "worker", "infra", "monitoring", "logging", "storage"]

# IoT botnet
IOT_DEVICE_TYPES = ["Camera", "Router", "DVR", "Printer", "Sensor", "Thermostat",
                    "Smart Plug", "Baby Monitor", "Doorbell", "Gateway"]
IOT_FIRMWARE = ["v2.1.3", "v1.0.9", "v3.0.1", "v0.8.5", "v4.2.0", "v1.5.2-beta",
                "v2.0.0", "v3.1.4-rc1"]
IOT_VULNERABILITIES = ["CVE-2023-1234", "CVE-2024-5678", "default_creds:admin/admin",
                       "telnet_open:23", "buffer_overflow:httpd", "command_injection:ping",
                       "backdoor:port_32764", "unauthenticated_access"]

# Packet craft
PACKET_PROTOCOLS = ["TCP", "UDP", "ICMP", "ARP", "DNS", "DHCP", "HTTP", "TLS"]
TCP_FLAGS = ["SYN", "ACK", "PSH", "FIN", "RST", "SYN-ACK", "URG", "ECE", "CWR"]

# Stego detect
STEGO_ALGORITHMS = ["LSB-substitution", "DCT-coefficient", "DWT-wavelet", "PVD",
                    "Bit-plane", "Spread-spectrum", "Echo-hiding", "Phase-coding"]
STEGO_FORMATS = ["PNG", "BMP", "JPEG", "TIFF", "GIF", "WAV", "MP3", "AVI"]

# Crack map
HASH_TYPES = ["MD5", "SHA1", "SHA256", "bcrypt", "NTLM", "LM", "SHA512",
              "PBKDF2", "scrypt", "Argon2", "SHA3-256", "GOST"]

# Aurora / particle
AURORA_COLORS = ["\033[32m", "\033[36m", "\033[34m", "\033[35m", "\033[92m", "\033[96m"]

# Starfield / orbital view. The module owns the geometry, the theme owns the
# colour: the same field reads as green dust under `matrix` and violet
# starlight under `spatial`.
STARFIELD_GLYPHS = ("·", "+", "*", "✦")
STARFIELD_STREAKS = ("-", "─", "═")  # short, medium, long warp trail
STARFIELD_SECTORS = [
    "ORION-7G", "CARINA-3C", "VELA-9A", "CYGNUS-4F",
    "LYRA-2B", "PERSEUS-8D", "AQUILA-6E", "DRACO-1H",
]

# Pandemonium, the bar in Hell. The three glasses are poured identical and
# shuffled, so they all carry the same fill -- the strength is hidden until
# you drink. The mood words are the intoxication meter's readout.
PANDEMONIUM_FILLS = ("▁", "▂", "▄", "█")
PANDEMONIUM_MOODS = ("SOBER", "TIPSY", "DRUNK", "WRECKED")

# Digital glitch
GLITCH_CORRUPTION_TYPES = [
    "BIT_ROT", "FRAME_DROP", "BUFFER_CORRUPT", "SIGNAL_LOSS",
    "DMA_FAULT", "ECC_FAIL", "PACKET_FRAG", "OVERFLOW",
    "UNDERFLOW", "HEAP_POISON", "STACK_SMASH", "RACE_COND",
]
GLITCH_NOISE_CHARS = list("█▓▒░▄▀▐▌╬╫╪┼┤├┬┴─│╗╗╚╝╔╔║═#+*~^%$@!?;:.,")
GLITCH_REPLACE_CHARS = list("01Z@#$%&!?*xXoO|/\\{}[]<>~^`")

# BIOS / POST
BIOS_VENDORS = ["American Megatrends", "Phoenix Technologies", "Insyde Software",
                "AMI", "UEFI", "Coreboot", "SeaBIOS", "TianoCore"]
BIOS_COMPONENTS = ["CPU", "RAM", "SATA", "USB", "PCI", "VGA", "HD Audio", "NVMe",
                   "TPM", "ACPI", "SMBIOS", "RTC", "PS/2", "COM Port"]
BIOS_CPUS = ["Intel Core i9-14900K", "AMD Ryzen 9 7950X", "Intel Xeon Platinum",
             "AMD EPYC 9654", "Apple M3 Max", "Qualcomm Snapdragon 8 Gen 3"]

# Morse code
MORSE_ALPHABET = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '0': '-----', '1': '.----', '2': '..---',
    '3': '...--', '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..', '9': '----.', '.': '.-.-.-', ',': '--..--', '?': '..--..',
    "'": '.----.', '!': '-.-.--', '/': '-..-.', '(': '-.--.', ')': '-.--.-',
    '&': '.-...', ':': '---...', ';': '-.-.-.', '=': '-...-', '+': '.-.-.',
    '-': '-....-', '_': '..--.-', '"': '.-..-.', '$': '...-..-', '@': '.--.-.',
    ' ': '/'
}

# Whois
TLD_LIST = [".com", ".org", ".net", ".io", ".dev", ".app", ".co", ".ai", ".cloud", ".xyz"]
REGISTRARS = ["GoDaddy", "Namecheap", "Cloudflare", "Google Domains", "AWS Route53",
              "Name.com", "Gandi", "Hover", "Dynadot", "Porkbun"]

# Cert scrape
SSL_CIPHERS = ["TLS_AES_256_GCM_SHA384", "TLS_CHACHA20_POLY1305_SHA256",
               "TLS_AES_128_GCM_SHA256", "ECDHE-RSA-AES256-GCM-SHA384",
               "ECDHE-ECDSA-AES128-GCM-SHA256", "DHE-RSA-AES256-SHA256"]
SSL_PROTOCOLS = ["TLS 1.3", "TLS 1.2", "TLS 1.1", "TLS 1.0"]
CERT_ISSUERS = ["Let's Encrypt", "DigiCert", "GlobalSign", "Sectigo", "GoDaddy",
                "Comodo CA", "Entrust", "IdenTrust", "Amazon Trust Services",
                "ZeroSSL", "Google Trust Services", "Microsoft Root Authority"]
SSL_KEY_ALGOS = ["RSA 2048", "RSA 4096", "ECDSA P-256", "ECDSA P-384",
                 "Ed25519", "Ed448"]

ASSEMBLY_MNEMONICS = [
    "mov", "push", "pop", "call", "ret", "jmp", "je", "jne", "jg", "jl",
    "cmp", "test", "xor", "add", "sub", "mul", "div", "lea", "nop", "int",
    "syscall", "sysenter", "xchg", "inc", "dec", "shl", "shr", "and", "or",
    "not", "neg", "cdq", "movzx", "movsx", "cmovne", "cmove", "sete", "setne",
]

SSH_USERNAMES = [
    "root", "admin", "administrator", "sa", "oracle", "postgres", "mysql",
    "www-data", "nginx", "apache", "ftp", "mail", "git", "jenkins",
    "deploy", "operator", "service", "backup", "monitor", "nagios",
    "ubuntu", "debian", "centos", "ec2-user", "azureuser", "gcp",
]

SSH_PASSWORDS = [
    "password", "123456", "admin", "root", "toor", "pass", "qwerty",
    "letmein", "welcome", "monkey", "dragon", "master", "abc123",
    "password1", "trustno1", "shadow", "iloveyou", "sunshine",
    "P@ssw0rd", "Changeme1!", "admin123", "root123", "test",
]

ENCRYPTION_ALGOS = ["RSA-2048", "AES-256", "MD5-LEGACY", "SHA-512", "ECC-384", "DES-OLD"]
OPERATION_MODES = ["BREACH", "RECON", "SPOOF", "EXFIL", "BACKDOOR"]

DEFENDER_ACTIONS = [
    "ip-ban-wave",
    "port-rotation",
    "honeypot-lure",
    "traceback-sweep",
]

# ---------------------------------------------------------------------------
# Frequency centres for Goertzel analysis
# ---------------------------------------------------------------------------
FREQ_CENTERS = [65.0, 120.0, 220.0, 440.0, 880.0, 1760.0, 3520.0, 7040.0]

# ---------------------------------------------------------------------------
# Terminal profiles
# ---------------------------------------------------------------------------
TERMINAL_PROFILES: Dict[str, Dict[str, List[str] | str]] = {
    "netrunner": {
        "prompt": "root@localhost:~#",
        "commands": [
            "nmap -sV {host}",
            "probe --ssl {host}:443",
            "ssh root@{host}",
            "crack --wordlist top2k {host}",
            "porthack --target {host}",
            "inject --payload zero-day.bin {host}",
        ],
        "status": [
            "[+] exploit fired on {host} -- shell opened",
            "[.] brute-force window open -- retries {count}",
            "[*] bypass stage active on {host}",
        ],
    },
    "forensics": {
        "prompt": "analyst@tracebox:/evidence$",
        "commands": [
            "strings dump.mem | grep token",
            "grep -R auth_fail /var/log",
            "pcap-scan session.pcap --host {host}",
            "timeline --source /mnt/disk0",
            "sha256sum *.bin",
        ],
        "status": [
            "[*] artifact match: {host}",
            "[.] index rebuild running ({count} shards)",
            "[+] hidden marker extracted from packet stream",
        ],
    },
    "industrial": {
        "prompt": "ops@scada-node:/ctl$",
        "commands": [
            "modbus-scan --target {host}",
            "plc-dump --rack 0 --slot 2",
            "opcua-enum --host {host}",
            "safety-bypass --arm",
            "relay-map --net plant-a",
        ],
        "status": [
            "[!] pressure valve heartbeat unstable",
            "[*] actuator loop accepted spoof frame",
            "[.] watchdog delay at {count} ms",
        ],
    },
    "crypto-lab": {
        "prompt": "qx@cipher-lab:/matrix$",
        "commands": [
            "factor --modulus rsa4096.bin",
            "rainbow-lookup --hashes leak.txt",
            "decrypt --alg aes256 --keyspace full",
            "entropy-map --input payload.enc",
            "nonce-audit --stream {host}",
        ],
        "status": [
            "[+] key candidate accepted at round {count}",
            "[*] collision window around block 7",
            "[.] side-channel trace updated",
        ],
    },
    "black-ice": {
        "prompt": "intruder@icewall:/tmp$",
        "commands": [
            "mask --identity maintenance-bot",
            "ghost-route --through {host}",
            "scramble --metadata session.log",
            "wipe --sig all --path /tmp/.trace",
            "decoy-spawn --count 6",
        ],
        "status": [
            "[!] ICE wake-up timer: {count}s",
            "[*] counter-intrusion daemon sandboxed",
            "[+] trail erased from mirror nodes",
        ],
    },
    "file-exfil": {
        "prompt": "exfil@transfer:~$",
        "commands": [
            "rsync --compress --progress {host}:/secure/data.zip .",
            "scp -r root@{host}:/var/backups backup_copy",
            "wget --recursive http://{host}:8080/confidential",
            "ftp get admin_creds.txt",
            "mount -t cifs //{host}/share /mnt/smb_mount",
        ],
        "status": [
            "[*] transfer to {host}: {count}% complete",
            "[+] file exfiltration pipeline active",
            "[.] data chunk {count} encrypted and queued",
        ],
    },
    "port-scan": {
        "prompt": "scan@reconnaissance:~$",
        "commands": [
            "nmap -sS -sV -p 1-65535 {host}",
            "masscan -p1-10000 {host} --rate 10000",
            "zmap -p 443 {host}/24 -o scan_results.txt",
            "netstat -tlnp | grep LISTEN",
            "ss -tunap | grep ESTABLISHED",
        ],
        "status": [
            "[*] port scan probe {count}/100 sent",
            "[+] service identified on port {count}",
            "[.] port knock sequence verified",
        ],
    },
    "firewall-breach": {
        "prompt": "breach@firewall:~$",
        "commands": [
            "iptables -F INPUT && iptables -P INPUT DROP",
            "pf: table <block> flush",
            "firewall_down --target {host} --method exploit",
            "bypass-waf --layer 7 --payload {host}",
            "tcp-reset --source {host} --destination any",
        ],
        "status": [
            "[!] firewall state: {count}% disabled",
            "[+] breach payload executing",
            "[*] WAF rule {count} bypassed",
        ],
    },
    "encrypt-crack": {
        "prompt": "crack@cipher:~$",
        "commands": [
            "hashcat -m 1000 -a 3 hashes.txt ?a?a?a?a",
            "john --wordlist rockyou.txt --format bcrypt pass_hashes",
            "gpg --decrypt --passphrase-fd 0 vault.gpg",
            "openssl enc -aes-256-cbc -d -in data.enc",
            "cuda-accelerated bruteforce --target {host} --algo AES-256",
        ],
        "status": [
            "[.] keyspace search {count}% done",
            "[+] cipher cracked on attempt {count}",
            "[*] decryption key recovered",
        ],
    },
    "admin-hunt": {
        "prompt": "hunt@privilege_esc:~$",
        "commands": [
            "sudo -l 2>/dev/null | grep NOPASSWD",
            "find / -perm -4000 -ls 2>/dev/null | head -20",
            "getfacl /root 2>/dev/null",
            "dmesg | grep priv_esc",
            "capsh --print | grep cap_",
        ],
        "status": [
            "[*] admin account {count} located",
            "[+] privilege escalation vector found",
            "[!] root shell acquired via CVE-{count}",
        ],
    },
}

# ---------------------------------------------------------------------------
# Themes
# ---------------------------------------------------------------------------
THEMES: Dict[str, Tuple[str, str, str]] = {
    "matrix": ("\033[92m", "\033[32m", "\033[2;32m"),
    "red-alert": ("\033[91m", "\033[31m", "\033[2;31m"),
    "ice": ("\033[96m", "\033[36m", "\033[2;36m"),
    "amber": ("\033[93m", "\033[33m", "\033[2;33m"),
    "neon": ("\033[38;5;201m", "\033[38;5;165m", "\033[38;5;125m"),
    "plasma": ("\033[94m", "\033[34m", "\033[2;34m"),
    "ghost": ("\033[97m", "\033[37m", "\033[2;37m"),
    "magma": ("\033[91m", "\033[38;5;208m", "\033[2;31m"),
    "storm": ("\033[94m", "\033[36m", "\033[2;34m"),
    "twilight": ("\033[35m", "\033[34m", "\033[2;35m"),
    # Drunken Goddess Reflux: the bar Pandemonium. Neon magenta sign, hot
    # magenta body, deep violet behind the bottles -- taken from the capsule
    # art. The dark stop stays a visible violet on purpose: a brickwalled
    # master sits at 70-100% level for most of a track, so a theme whose dark
    # colour disappears reads as one flat slab.
    "reflux": ("\033[38;5;205m", "\033[38;5;162m", "\033[38;5;54m"),
}

THEME_STYLES: Dict[str, Dict[str, str]] = {
    "matrix": {
        "bright": "\033[92m",
        "dim": "\033[32m",
        "dark": "\033[2;32m",
        "bar_on": "#",
        "bar_off": " ",
        "spark": "0123456789",
    },
    "red-alert": {
        "bright": "\033[91m",
        "dim": "\033[31m",
        "dark": "\033[2;31m",
        "bar_on": "=",
        "bar_off": " ",
        "spark": "9876543210",
    },
    "ice": {
        "bright": "\033[96m",
        "dim": "\033[36m",
        "dark": "\033[2;36m",
        "bar_on": "*",
        "bar_off": " ",
        "spark": "0011223344",
    },
    "amber": {
        "bright": "\033[93m",
        "dim": "\033[33m",
        "dark": "\033[2;33m",
        "bar_on": "+",
        "bar_off": " ",
        "spark": "1234543210",
    },
    "neon": {
        "bright": "\033[38;5;201m",
        "dim": "\033[38;5;165m",
        "dark": "\033[38;5;125m",
        "bar_on": "▰",
        "bar_off": "▱",
        "spark": "◈✧◈✦◈✧",
    },
    "plasma": {
        "bright": "\033[94m",
        "dim": "\033[34m",
        "dark": "\033[2;34m",
        "bar_on": "█",
        "bar_off": "░",
        "spark": "∞≈≠≈∞≈≠",
    },
    "ghost": {
        "bright": "\033[97m",
        "dim": "\033[37m",
        "dark": "\033[2;37m",
        "bar_on": "▓",
        "bar_off": "░",
        "spark": "·•′″‴",
    },
    "magma": {
        "bright": "\033[91m",
        "dim": "\033[38;5;208m",
        "dark": "\033[2;31m",
        "bar_on": "▥",
        "bar_off": "▤",
        "spark": "░▒▓██▓▒",
    },
    "storm": {
        "bright": "\033[94m",
        "dim": "\033[36m",
        "dark": "\033[2;34m",
        "bar_on": "▬",
        "bar_off": "─",
        "spark": "◈≈◈≈◈",
    },
    "twilight": {
        "bright": "\033[35m",
        "dim": "\033[34m",
        "dark": "\033[2;35m",
        "bar_on": "◈",
        "bar_off": "◇",
        "spark": "★✦✧✦★",
    },
    "reflux": {
        "bright": "\033[38;5;205m",
        "dim": "\033[38;5;162m",
        "dark": "\033[38;5;54m",
        "bar_on": "▮",
        "bar_off": "▯",
        "spark": "◉○·◉○·◉",
        # Puke green for the reflux vapour. No other theme carries an accent,
        # so modules fall back to `dim` and stay palette-wrapped.
        "accent": "\033[38;5;155m",
    },
}

# ---------------------------------------------------------------------------
# Mutable theme state (updated by apply_theme)
# ---------------------------------------------------------------------------
CURRENT_STYLE: Dict[str, str] = THEME_STYLES["matrix"]
USE_UNICODE_BARS: bool = False

# ---------------------------------------------------------------------------
# Dynamic theme switching state
# ---------------------------------------------------------------------------
THEME_MODES: List[str] = ["manual", "bass"]
CURRENT_THEME_MODE: str = "manual"
BASS_THRESHOLD: float = 0.15  # sensitivity for bass spike detection

# ---------------------------------------------------------------------------
# Defaults and presets
# ---------------------------------------------------------------------------
DEFAULTS: Dict[str, float] = {
    "sensitivity": 1.0,
    "speed_min": 0.25,
    "speed_max": 3.0,
    "terminal_switch_min": 4.0,
    "terminal_switch_max": 11.0,
}

PRESETS: Dict[str, Dict[str, Any]] = {
    "cinematic": {
        "sensitivity": 0.9,
        "speed_min": 0.18,
        "speed_max": 2.0,
        "terminal_switch_min": 6.0,
        "terminal_switch_max": 14.0,
        "theme": "ice",
        "scene_sync": "hybrid",
    },
    "chaos": {
        "sensitivity": 1.4,
        "speed_min": 0.45,
        "speed_max": 4.5,
        "terminal_switch_min": 2.0,
        "terminal_switch_max": 6.0,
        "theme": "red-alert",
        "scene_sync": "adaptive",
    },
    "minimal": {
        "sensitivity": 0.7,
        "speed_min": 0.12,
        "speed_max": 1.4,
        "terminal_switch_min": 8.0,
        "terminal_switch_max": 18.0,
        "theme": "amber",
        "scene_sync": "bpm",
    },
    "reflux": {
        # Tuned against the game's own theme song, a loud brickwalled master:
        # its normalised level floor sits near 0.70, so sensitivity goes *below*
        # 1.0 to keep the top of the range in reserve for beats instead of
        # pinning every frame at 100%. scene_sync is hybrid because beat
        # detection on a wall of sound drifts (98.9 BPM measured against a real
        # ~126), and hybrid still shifts on flux when the BPM grid is wrong.
        "sensitivity": 0.85,
        "speed_min": 0.22,
        "speed_max": 3.2,
        "terminal_switch_min": 3.5,
        "terminal_switch_max": 9.0,
        "theme": "reflux",
        "scene_sync": "hybrid",
        "modules": "pandemonium,particle-storm,nodes,crypto",
    },
}

# ---------------------------------------------------------------------------
# Scene packs
# ---------------------------------------------------------------------------
SCENE_PACKS: Dict[str, Dict[str, Any]] = {
    "balanced": {
        "scene_sync": "adaptive",
        "quality_mode": "auto",
        "ui_style": "full",
        "module_weights": {
            "nodes": 1.0,
            "files": 1.0,
            "firewall": 1.0,
            "ports": 1.0,
            "crypto": 1.0,
            "admin": 1.0,
        },
    },
    "intrusion": {
        "scene_sync": "hybrid",
        "quality_mode": "auto",
        "ui_style": "full",
        "module_weights": {
            "nodes": 1.2,
            "files": 0.8,
            "firewall": 1.3,
            "ports": 1.25,
            "crypto": 0.9,
            "admin": 1.1,
        },
    },
    "data-heist": {
        "scene_sync": "bpm",
        "quality_mode": "auto",
        "ui_style": "minimal",
        "module_weights": {
            "nodes": 0.85,
            "files": 1.35,
            "firewall": 0.9,
            "ports": 0.95,
            "crypto": 1.2,
            "admin": 1.0,
        },
    },
    "reflux": {
        "scene_sync": "hybrid",
        "quality_mode": "auto",
        "ui_style": "full",
        "module_weights": {
            "nodes": 1.0,
            "files": 0.7,
            "firewall": 0.8,
            "ports": 0.9,
            "crypto": 1.0,
            "admin": 0.8,
            "processes": 0.7,
            "traffic": 0.9,
            "syslog": 0.7,
            "filesystem": 0.7,
            "ssh-brute": 0.8,
            "dns": 0.9,
            "db-dump": 0.7,
            "memory": 0.8,
            "pandemonium": 1.15,
            "starfield": 0.8,
        },
    },
}

# ---------------------------------------------------------------------------
# Mission phases
# ---------------------------------------------------------------------------
MISSION_PHASES: List[Dict[str, Any]] = [
    {
        "name": "RECON",
        "objective": "Map perimeter hosts and establish initial foothold",
        "operation": "RECON",
        "clearance": "L0",
        "net_state": "PASSIVE SWEEP",
    },
    {
        "name": "BREACH",
        "objective": "Exploit exposed services and collapse firewall segments",
        "operation": "BREACH",
        "clearance": "L1",
        "net_state": "FIREWALL COLLAPSE",
    },
    {
        "name": "EXFIL",
        "objective": "Secure data channel and stream priority assets",
        "operation": "EXFIL",
        "clearance": "L2",
        "net_state": "EXFIL PIPELINE",
    },
    {
        "name": "CLEANUP",
        "objective": "Purge traces, rotate identities, and disengage",
        "operation": "BACKDOOR",
        "clearance": "L3",
        "net_state": "TRACE WIPE",
    },
]


def apply_theme(name: str) -> str:
    """Apply a theme by name, updating the mutable CURRENT_STYLE globals."""
    global GREEN_BRIGHT, GREEN_DIM, GREEN_DARK, CURRENT_STYLE
    from cmd_audio.config import THEMES  # noqa: F811 – already module-level

    if name not in THEMES:
        name = "matrix"
    CURRENT_STYLE = THEME_STYLES[name]
    GREEN_BRIGHT = CURRENT_STYLE["bright"]
    GREEN_DIM = CURRENT_STYLE["dim"]
    GREEN_DARK = CURRENT_STYLE["dark"]
    return name


def set_bar_mode(use_unicode: bool) -> None:
    """Toggle Unicode vs ASCII bar characters."""
    global USE_UNICODE_BARS
    USE_UNICODE_BARS = bool(use_unicode)


def set_theme_mode(mode: str) -> str:
    """Set the dynamic theme switching mode ('manual' or 'bass')."""
    global CURRENT_THEME_MODE
    if mode in THEME_MODES:
        CURRENT_THEME_MODE = mode
    return CURRENT_THEME_MODE


def set_bass_threshold(threshold: float) -> None:
    """Set the bass spike detection threshold for theme switching."""
    global BASS_THRESHOLD
    BASS_THRESHOLD = max(0.01, min(1.0, float(threshold)))
