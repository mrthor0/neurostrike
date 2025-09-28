# reconbot.py
import subprocess

def run_nmap(target, mode):
    if mode == "Quick Scan":
        cmd = ["nmap", "-F", "-T4", target]
    elif mode == "Full Scan":
        cmd = ["nmap", "-p-", "-T4", target]
    elif mode == "Aggressive Scan":
        cmd = ["nmap", "-sV", "-O", "-T4", target]
    elif mode =="-Pn":
        cmd = ["nmap","-Pn",target]
    else:
        return "[!] Unknown scan mode."

    try:
        result = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True)
        return result
    except subprocess.CalledProcessError as e:
        return f"[!] Error occurred during scan:\n{e.output}"

