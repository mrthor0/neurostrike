# core/attack_ai.py

def analyze_nmap_output(nmap_text):
    lines = nmap_text.splitlines()
    results = []

    if "Apache" in nmap_text:
        results.append("[!] Apache detected → Possible Directory Traversal (e.g. CVE-2021-41773)")
    if "MySQL" in nmap_text:
        results.append("[!] MySQL detected → Protect against SQL Injection / Weak Passwords")
    if "OpenSSH" in nmap_text:
        results.append("[!] OpenSSH → Ensure it's not vulnerable to brute force (disable root login)")

    if not results:
        results.append("[✓] No critical service risks detected.")
    
    return "\\n".join(results)

def analyze_nmap_output(nmap_output):
    lines = nmap_output.splitlines()
    result = []
    
    # Dictionary of known services and common exploits/tools
    exploit_db = {
        "ssh": "Metasploit → ssh_login",
        "http": "Nikto, Gobuster, Dirb",
        "ftp": "Metasploit → ftp_login, Hydra",
        "telnet": "Metasploit → telnet_login",
        "mysql": "Metasploit → mysql_login",
        "rdp": "Metasploit → rdp_check, Ncrack"
    }

    for line in lines:
        if "/tcp" in line and "open" in line:
            parts = line.split()
            port = parts[0]
            service = parts[-1].lower()

            # Basic risk rating logic
            if service in ["ftp", "telnet"]:
                risk = "🟥 High Risk"
            elif service in ["http", "mysql", "rdp"]:
                risk = "🟨 Medium Risk"
            else:
                risk = "🟩 Low Risk"

            result.append(f"Port {port} ({service}): {risk}")

            # Suggest exploits if known
            if service in exploit_db:
                result.append(f"Suggested Tool/Exploit: {exploit_db[service]}")
            
            result.append("-" * 40)

    if not result:
        return "[✓] No open services found for analysis."

    return "\n".join(result)
