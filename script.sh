#!/bin/bash

# -----------------------------
# NeuroStrike Anonymity Toolkit
# -----------------------------

echo -e "\n Starting Anonymity Setup..."

# Step 1: Check if user is root
if [ "$EUID" -ne 0 ]; then
  echo " Please run this script as root (use sudo)"
  exit 1
fi

# 🧹 Step 2: Spoof MAC Address
IFACE=$(iw dev | awk '$1=="Interface"{print $2}' | head -n1)
echo -e "\n Spoofing MAC address for interface: $IFACE"
ip link set $IFACE down
macchanger -r $IFACE
ip link set $IFACE up

#  Step 3: Connect to VPN (optional user step)
echo -e "\n (OPTIONAL) Connect to your VPN NOW before continuing."
read -p "Press [Enter] once connected..."

#  Step 4: Start Tor Service
echo -e "\n Starting Tor service..."
systemctl start tor
sleep 3

# 📦 Step 5: Edit /etc/resolv.conf for DNS Leak Protection
echo -e "\n Applying DNS leak protection..."
echo "nameserver 1.1.1.1" > /etc/resolv.conf

# 🔧 Step 6: Confirm proxychains config
echo -e "\n Ensuring proxychains routes via Tor..."
grep -q "socks5 127.0.0.1 9050" /etc/proxychains.conf || echo "socks5 127.0.0.1 9050" >> /etc/proxychains.conf

#  Done
echo -e "\n Anonymity setup complete."
echo -e "Now launch NeuroStrike using:\n"
echo -e "    proxychains sudo python3 main.py\n"
