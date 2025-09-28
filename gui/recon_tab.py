from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QTextEdit, QVBoxLayout
from PyQt6.QtGui import QFont
from PyQt6.QtCore import QThread, pyqtSignal
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from PyQt6.QtCore import QThread, pyqtSignal
from PyQt6.QtWidgets import QComboBox
from PyQt6.QtWidgets import QFileDialog

# Background Nmap Thread
class NmapThread(QThread):
    finished = pyqtSignal(str, str)

    def __init__(self, target, mode):
        super().__init__()
        self.target = target
        self.mode = mode

    def run(self):
        from core.reconbot import run_nmap
        from core.attack_ai import analyze_nmap_output

        output = run_nmap(self.target, self.mode)
        analysis = analyze_nmap_output(output)
        self.finished.emit(output, analysis)


# ----------------- ReconTab (Main GUI Tab) -----------------
class ReconTab(QWidget):
    def __init__(self):
        super().__init__()

        self.label = QLabel("Target IP / Domain:")
        self.label.setFont(QFont("Courier", 12))

        self.target_input = QLineEdit()
        self.target_input.setPlaceholderText("e.g. 192.168.1.1 or example.com")

        # Scan Type Dropdown
        self.scan_type = QComboBox()
        self.scan_type.addItems(["Quick Scan", "Full Scan", "Aggressive Scan","-Pn"])
        self.scan_type.setStyleSheet("background-color: #111; color: #0f0; font-weight: bold;")

        # Scan Button
        self.scan_button = QPushButton("Start Recon")
        self.scan_button.clicked.connect(self.start_recon)

        # Save Result Button
        self.save_button = QPushButton("Save Result")
        self.save_button.clicked.connect(self.save_output)

        # Output Area
        self.output_area = QTextEdit()
        self.output_area.setReadOnly(True)
        self.output_area.setStyleSheet("background-color: #000000; color: #00FF00; font-family: Courier;")

        # Layout Setup
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.target_input)
        layout.addWidget(self.scan_type)
        layout.addWidget(self.scan_button)
        layout.addWidget(self.save_button)
        layout.addWidget(self.output_area)

        self.setLayout(layout)

    # Trigger Scan
    def start_recon(self):
        target = self.target_input.text()
        scan_mode = self.scan_type.currentText()

        if not target:
            self.output_area.append("[!] Please enter a valid target.\n")
            return

        self.output_area.append(f" Starting {scan_mode} on {target}...\n")

        self.thread = NmapThread(target, scan_mode)
        self.thread.finished.connect(self.display_results)
        self.thread.start()

    # Display Scan + AI Results
    def display_results(self, output, analysis):
        self.output_area.append(output)
        self.output_area.append("\n AI Threat Analysis:\n")
        self.output_area.append(analysis)

    # Save Output to .txt File
    def save_output(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Scan Result", "", "Text Files (*.txt);;All Files (*)"
        )
        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(self.output_area.toPlainText())
                self.output_area.append(f"\n[✓] Saved to {file_path}")
            except Exception as e:
                self.output_area.append(f"[!] Failed to save: {str(e)}")

