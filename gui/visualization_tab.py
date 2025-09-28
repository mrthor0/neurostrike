from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton, QFileDialog, QTextEdit
from PyQt6.QtGui import QFont
import re
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class VisualizationTab(QWidget):
    def __init__(self):
        super().__init__()

        # Title Label
        self.label = QLabel("Data Visualization")
        self.label.setFont(QFont("Courier", 16))
        self.label.setStyleSheet("color: #00FF00;")

        # Load File Button
        self.load_button = QPushButton(" Load Recon Output File")
        self.load_button.clicked.connect(self.load_file)

        # Text Display Area
        self.raw_display = QTextEdit()
        self.raw_display.setReadOnly(True)
        self.raw_display.setStyleSheet("background-color: #000; color: #0f0; font-family: Courier;")

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.load_button)
        layout.addWidget(self.raw_display)
        self.setLayout(layout)

    def load_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Open Recon Result", "", "Text Files (*.txt)")
        if file_path:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                self.raw_display.setText(content)

            # Extract open ports from Nmap output (e.g., "22/tcp open ssh")
                ports = re.findall(r"(\d+)/tcp\s+open", content)
                ports = list(map(int, ports)) if ports else []

                if ports:
                    self.plot_ports(ports)
                else:
                    self.raw_display.append("\n[!] No open ports found for plotting.")
        services = re.findall(r"\d+/tcp\s+open\s+(\S+)", content)
        if services:
            self.plot_services(services)


    def plot_ports(self, ports):
    # Remove existing plot if already present
        if hasattr(self, 'canvas'):
            self.layout().removeWidget(self.canvas)
            self.canvas.deleteLater()

        fig = Figure(figsize=(5, 3))
        ax = fig.add_subplot(111)
        ax.bar([str(p) for p in ports], [1]*len(ports), color='limegreen')
        ax.set_title("Open Ports")
        ax.set_xlabel("Port Number")
        ax.set_ylabel("Detected")
        ax.set_facecolor("black")
        fig.patch.set_facecolor('black')
        ax.tick_params(colors='white')
        ax.title.set_color('white')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')
        self.canvas = FigureCanvas(fig)
        self.layout().addWidget(self.canvas)
    def plot_services(self, services):
        from collections import Counter

        counts = Counter(services)
        names = list(counts.keys())
        values = list(counts.values())

    # Remove previous service chart
        if hasattr(self, 'service_canvas'):
            self.layout.removeWidget(self.service_canvas)
            self.service_canvas.setParent(None)
            del self.service_canvas

        fig = Figure(figsize=(5, 3))
        ax = fig.add_subplot(111)
        ax.barh(names, values, color='orange')
        ax.set_title("Detected Services", color='white')
        ax.set_xlabel("Count", color='white')
        ax.set_facecolor("black")
        fig.patch.set_facecolor("black")
        ax.tick_params(colors='white')
        ax.title.set_color('white')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')

        self.service_canvas = FigureCanvas(fig)
        self.layout.addWidget(self.service_canvas)
