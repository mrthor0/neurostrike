from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QTabWidget, QVBoxLayout
from PyQt6.QtGui import QPalette, QColor, QIcon, QCursor,QPixmap
from PyQt6.QtCore import Qt
import sys, os
from recon_tab import ReconTab
from device_tab import DeviceScannerTab
from wifi_cracker_tab import AutoWiFiCrackerTab
from mitm_tab import MITMTab
from metaspolit_tab import MetasploitTab
from visualization_tab import VisualizationTab
from ai_tab import AITab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("NeuroStrike.AI")
        self.setGeometry(100, 100, 800, 600)
        self.initUI()

    def initUI(self):
        self.tabs = QTabWidget()
        self.tabs.addTab(ReconTab(), "Nmap")
        self.tabs.addTab(DeviceScannerTab(), "Device Scanner")
        self.tabs.addTab(AutoWiFiCrackerTab(), "WiFi Cracker - Linux")
        self.tabs.addTab(MITMTab(), "MITM - Linux")
        self.tabs.addTab(MetasploitTab(), "Metasploit - Linux")
        self.tabs.addTab(VisualizationTab(), "Data Visualization")
        self.tabs.addTab(AITab(), "AI Threat Analysis")

        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)
        layout.addWidget(self.tabs)
        self.setCentralWidget(central_widget)

if __name__ == '__main__':
    app = QApplication(sys.argv)

    icon_path = os.path.abspath("assets/logo.png")
    if os.path.exists(icon_path):
        app.setWindowIcon(QIcon(icon_path))

    cursorpath = os.path.abspath("assets/cursor.cur")
    if os.path.exists(cursorpath):
        app.setOverrideCursor(QCursor(QPixmap(cursorpath)))
    else:
        print(" Cursor file not found at:", cursorpath)

    # Optional: Dark theme
    dark_palette = QPalette()
    dark_palette.setColor(QPalette.ColorRole.Window, QColor(0, 0, 0))
    dark_palette.setColor(QPalette.ColorRole.WindowText, QColor(0, 255, 0))
    dark_palette.setColor(QPalette.ColorRole.Base, QColor(0, 0, 0))
    dark_palette.setColor(QPalette.ColorRole.Text, QColor(0, 255, 0))
    dark_palette.setColor(QPalette.ColorRole.Button, QColor(0, 0, 0))
    dark_palette.setColor(QPalette.ColorRole.ButtonText, QColor(0, 255, 0))
    dark_palette.setColor(QPalette.ColorRole.Highlight, QColor(0, 100, 0))
    dark_palette.setColor(QPalette.ColorRole.HighlightedText, QColor(0, 255, 0))
    app.setPalette(dark_palette)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
