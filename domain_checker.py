"""
Domain Availability Checker — Check if domains are available.
Uses WHOIS via socket. No API key needed.
"""

import socket
import sys


WHOIS_SERVERS = {
    "com": "whois.verisign-grs.com",
    "net": "whois.verisign-grs.com",
    "org": "whois.pir.org",
    "io": "whois.nic.io",
    "dev": "whois.nic.google",
    "app": "whois.nic.google",
    "co": "whois.nic.co",
    "me": "whois.nic.me",
    "ai": "whois.nic.ai",
    "xyz": "whois.nic.xyz",
}


def whois_query(domain, server, timeout=5):
    """Send a WHOIS query and return the response."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((server, 43))
        sock.send(f"{domain}\r\n".encode())
        
        response = b""
        while True:
            data = sock.recv(4096)
            if not data:
                break
            response += data
        sock.close()
        return response.decode("utf-8", errors="ignore")
    except Exception as e:
        return f"ERROR: {e}"


def check_domain(domain):
    """Check if a domain is available."""
    domain = domain.lower().strip()
    tld = domain.split(".")[-1]
    
    server = WHOIS_SERVERS.get(tld)
    if not server:
        return {"domain": domain, "available": None, "error": f"Unknown TLD: .{tld}"}
    
    response = whois_query(domain, server)
    
    if "ERROR:" in response:
        return {"domain": domain, "available": None, "error": response}
    
    # Common patterns indicating domain is NOT registered
    not_found_patterns = [
        "No match for",
        "NOT FOUND",
        "No Data Found",
        "Domain not found",
        "No entries found",
        "is available for registration",
        "DOMAIN NOT FOUND",
    ]
    
    available = any(p.lower() in response.lower() for p in not_found_patterns)
    
    return {
        "domain": domain,
        "available": available,
        "registrar": None if available else _extract_registrar(response),
    }


def _extract_registrar(whois_text):
    """Extract registrar from WHOIS response."""
    for line in whois_text.split("\n"):
        if "Registrar:" in line or "registrar:" in line:
            return line.split(":", 1)[1].strip()
    return "Unknown"


def check_variations(name, tlds=None):
    """Check a name across multiple TLDs."""
    if tlds is None:
        tlds = ["com", "io", "dev", "app", "co", "net", "org"]
    
    results = []
    for tld in tlds:
        domain = f"{name}.{tld}"
        result = check_domain(domain)
        results.append(result)
    return results


if __name__ == "__main__":
    if len(sys.argv) > 1:
        domains = sys.argv[1:]
    else:
        # Demo: check variations of a name
        name = "myawesomeapp"
        print(f"🔍 Checking domain availability for: {name}\n")
        results = check_variations(name)
        for r in results:
            if r["available"] is None:
                status = "⚠️  Error"
            elif r["available"]:
                status = "✅ Available"
            else:
                status = f"❌ Taken ({r.get('registrar', '?')})"
            print(f"  {r['domain']:<25} {status}")
        sys.exit(0)
    
    print("🔍 Domain Check Results\n")
    for domain in domains:
        r = check_domain(domain)
        if r["available"] is None:
            print(f"  ⚠️  {domain}: {r.get('error', 'unknown error')}")
        elif r["available"]:
            print(f"  ✅ {domain}: Available!")
        else:
            print(f"  ❌ {domain}: Taken ({r.get('registrar', '?')})")
