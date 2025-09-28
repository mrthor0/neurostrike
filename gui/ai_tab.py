from PyQt6.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QPushButton,
    QFileDialog, QTextEdit, QTableWidget, QTableWidgetItem
)
from PyQt6.QtGui import QFont
from core.attack_ai import analyze_nmap_output
from PyQt6.QtPrintSupport import QPrinter
from PyQt6.QtGui import QTextDocument



class AITab(QWidget):
    def __init__(self):
        super().__init__()

        # Layout
        layout = QVBoxLayout()

        # Title Label
        self.label = QLabel("🤖 AI Threat Analysis")
        self.label.setFont(QFont("Courier", 16))
        self.label.setStyleSheet("color: #00FF00;")
        layout.addWidget(self.label)

        # Load Button
        self.load_button = QPushButton("📂 Load Nmap Output")
        self.load_button.clicked.connect(self.load_file)
        layout.addWidget(self.load_button)

        # Export Button
        self.export_button = QPushButton("📤 Export Report as PDF")
        self.export_button.clicked.connect(self.export_pdf)
        layout.addWidget(self.export_button)


        # AI Output Box
        self.ai_output = QTextEdit()
        self.ai_output.setReadOnly(True)
        self.ai_output.setStyleSheet("background-color: black; color: lime; font-family: Courier;")
        layout.addWidget(self.ai_output)

        # Table for threats
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Port", "Service", "Risk", "Exploit"])
        self.table.setStyleSheet("color: lime; background-color: black; font-family: Courier;")
        layout.addWidget(self.table)

        self.setLayout(layout)

    def load_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open Nmap Result", "", "Text Files (*.txt)"
        )
        if file_path:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                self.ai_output.setText("🔍 Running AI Analysis...\n")
                self.populate_table(content)

    def populate_table(self, content):
        lines = content.splitlines()
        self.table.setRowCount(0)  # Clear old data

        exploit_db = {
            "ssh": "Metasploit → ssh_login",
            "http": "Nikto, Gobuster, Dirb",
            "ftp": "Metasploit → ftp_login, Hydra",
            "telnet": "Metasploit → telnet_login",
            "mysql": "Metasploit → mysql_login",
            "rdp": "Metasploit → rdp_check, Ncrack"
        }

        row = 0
        for line in lines:
            if "/tcp" in line and "open" in line:
                parts = line.split()
                port = parts[0].split("/")[0]
                service = parts[-1].lower()

                # Risk Rating
                if service in ["ftp", "telnet"]:
                    risk = "🟥 High"
                elif service in ["http", "mysql", "rdp"]:
                    risk = "🟨 Medium"
                else:
                    risk = "🟩 Low"

                exploit = exploit_db.get(service, "—")

                self.table.insertRow(row)
                self.table.setItem(row, 0, QTableWidgetItem(port))
                self.table.setItem(row, 1, QTableWidgetItem(service))
                self.table.setItem(row, 2, QTableWidgetItem(risk))
                self.table.setItem(row, 3, QTableWidgetItem(exploit))
                row += 1

        self.ai_output.append("[✓] AI Threat Table populated.")
    def export_pdf(self):
        filename, _ = QFileDialog.getSaveFileName(self, "Save Report", "", "PDF Files (*.pdf)")
        if filename:
            doc = QTextDocument()

        # Start composing HTML string
        html = "<h2 style='color:green;'>AI Threat Analysis Report</h2>"
        html += "<pre style='color:lime; background:black; padding:10px;'>"
        html += self.ai_output.toPlainText()
        html += "</pre><br>"

        html += "<h3>Threat Table</h3>"
        html += "<table border='1' cellspacing='0' cellpadding='4'>"
        html += "<tr><th>Port</th><th>Service</th><th>Risk</th><th>Exploit</th></tr>"

        for row in range(self.table.rowCount()):
            html += "<tr>"
            for col in range(self.table.columnCount()):
                item = self.table.item(row, col)
                html += f"<td>{item.text() if item else ''}</td>"
            html += "</tr>"

        html += "</table>"

        doc.setHtml(html)

        printer = QPrinter()
        printer.setOutputFileName(filename)
        printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
        doc.print(printer)

        self.ai_output.append(f"[✓] Exported report to: {filename}")

