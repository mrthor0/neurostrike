import subprocess
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QLabel
)
from PyQt6.QtGui import QFont

class DeviceScannerTab(QWidget):
    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout()

        title = QLabel("🖧 Connected Devices on WiFi")
        title.setFont(QFont("Courier", 16))
        title.setStyleSheet("color: #00FF00;")
        self.layout.addWidget(title)

        self.scan_button = QPushButton("🔍 Scan Devices")
        self.scan_button.clicked.connect(self.scan_devices)
        self.layout.addWidget(self.scan_button)

        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["IP Address", "MAC Address", "Hostname"])
        self.table.setStyleSheet("color: lime; background-color: black; font-family: Courier;")
        self.layout.addWidget(self.table)

        self.setLayout(self.layout)

    def scan_devices(self):
        self.table.setRowCount(0)
        try:
            output = subprocess.check_output("arp -a", shell=True, text=True)
            lines = output.split('\n')
            for line in lines:
                if "-" in line or ":" in line:
                    parts = line.split()
                    if len(parts) >= 3:
                        ip = parts[0].strip("()")
                        mac = parts[1] if '-' in parts[1] or ':' in parts[1] else parts[2]
                        host = parts[-1] if parts[-1] not in [mac, ip] else "Unknown"
                        self.add_row(ip, mac, host)
        except Exception as e:
            self.add_row("Error", str(e), "")

    def add_row(self, ip, mac, host):
        row_pos = self.table.rowCount()
        self.table.insertRow(row_pos)
        self.table.setItem(row_pos, 0, QTableWidgetItem(ip))
        self.table.setItem(row_pos, 1, QTableWidgetItem(mac))
        self.table.setItem(row_pos, 2, QTableWidgetItem(host))
