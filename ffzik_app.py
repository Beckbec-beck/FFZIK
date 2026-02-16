import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QLineEdit,
                             QComboBox, QTextEdit, QGroupBox, QCheckBox,
                             QRadioButton, QButtonGroup, QSpinBox, QSlider,
                             QTabWidget, QFileDialog, QMessageBox)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QIcon, QPalette, QColor
import os

class FFZikApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """สร้าง UI แบบ Windows Form"""
        self.setWindowTitle('FFZik Application')
        self.setGeometry(100, 100, 800, 600)
        
        # ใช้ Windows-like style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f0f0f0;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #c0c0c0;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            QPushButton {
                background-color: #e1e1e1;
                border: 1px solid #adadad;
                padding: 6px 15px;
                border-radius: 3px;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #e5f1fb;
                border: 1px solid #0078d7;
            }
            QPushButton:pressed {
                background-color: #cce4f7;
            }
            QLineEdit, QTextEdit, QComboBox, QSpinBox {
                border: 1px solid #ababab;
                padding: 4px;
                background-color: white;
                border-radius: 2px;
            }
            QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
                border: 1px solid #0078d7;
            }
            QComboBox::drop-down {
                border: none;
                width: 20px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 4px solid transparent;
                border-right: 4px solid transparent;
                border-top: 4px solid #505050;
                margin-right: 5px;
            }
            QLabel {
                color: #000000;
            }
            QCheckBox, QRadioButton {
                spacing: 5px;
            }
            QTabWidget::pane {
                border: 1px solid #c0c0c0;
                background-color: white;
            }
            QTabBar::tab {
                background-color: #f0f0f0;
                border: 1px solid #c0c0c0;
                padding: 6px 12px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background-color: white;
                border-bottom: 1px solid white;
            }
            QTabBar::tab:hover {
                background-color: #e5f1fb;
            }
        """)
        
        # Main widget และ layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout()
        main_widget.setLayout(main_layout)
        
        # Menu Bar
        menubar = self.menuBar()
        file_menu = menubar.addMenu('&File')
        edit_menu = menubar.addMenu('&Edit')
        tools_menu = menubar.addMenu('&Tools')
        help_menu = menubar.addMenu('&Help')
        
        # Status Bar
        self.statusBar().showMessage('Ready')
        
        # Tab Widget
        tab_widget = QTabWidget()
        main_layout.addWidget(tab_widget)
        
        # Tab 1: Main Controls
        tab1 = self.create_main_tab()
        tab_widget.addTab(tab1, "Main")
        
        # Tab 2: Settings
        tab2 = self.create_settings_tab()
        tab_widget.addTab(tab2, "Settings")
        
        # Tab 3: Advanced
        tab3 = self.create_advanced_tab()
        tab_widget.addTab(tab3, "Advanced")
        
        # Bottom buttons
        bottom_layout = QHBoxLayout()
        bottom_layout.addStretch()
        
        start_btn = QPushButton('Start')
        start_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d7;
                color: white;
                font-weight: bold;
                min-width: 100px;
                padding: 8px;
            }
            QPushButton:hover {
                background-color: #1a86e0;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
        """)
        start_btn.clicked.connect(self.on_start)
        
        stop_btn = QPushButton('Stop')
        stop_btn.clicked.connect(self.on_stop)
        
        close_btn = QPushButton('Close')
        close_btn.clicked.connect(self.close)
        
        bottom_layout.addWidget(start_btn)
        bottom_layout.addWidget(stop_btn)
        bottom_layout.addWidget(close_btn)
        
        main_layout.addLayout(bottom_layout)
        
    def create_main_tab(self):
        """สร้าง Tab หลักด้วย form controls"""
        tab = QWidget()
        layout = QVBoxLayout()
        tab.setLayout(layout)
        
        # Group 1: Input Section
        input_group = QGroupBox("Input Configuration")
        input_layout = QVBoxLayout()
        
        # Combo Box Example
        combo_row1 = QHBoxLayout()
        combo_row1.addWidget(QLabel("Select Mode:"))
        self.mode_combo = QComboBox()
        self.mode_combo.addItems(["Mode 1", "Mode 2", "Mode 3", "Custom Mode"])
        self.mode_combo.currentTextChanged.connect(self.on_mode_changed)
        combo_row1.addWidget(self.mode_combo)
        combo_row1.addStretch()
        input_layout.addLayout(combo_row1)
        
        # Text Input
        text_row = QHBoxLayout()
        text_row.addWidget(QLabel("Input Text:"))
        self.text_input = QLineEdit()
        self.text_input.setPlaceholderText("Enter text here...")
        text_row.addWidget(self.text_input)
        input_layout.addLayout(text_row)
        
        # File Selection
        file_row = QHBoxLayout()
        file_row.addWidget(QLabel("File Path:"))
        self.file_path = QLineEdit()
        self.file_path.setPlaceholderText("Select file...")
        file_row.addWidget(self.file_path)
        browse_btn = QPushButton("Browse...")
        browse_btn.clicked.connect(self.browse_file)
        file_row.addWidget(browse_btn)
        input_layout.addLayout(file_row)
        
        input_group.setLayout(input_layout)
        layout.addWidget(input_group)
        
        # Group 2: Options
        options_group = QGroupBox("Options")
        options_layout = QVBoxLayout()
        
        self.option1_check = QCheckBox("Enable Option 1")
        self.option1_check.setChecked(True)
        self.option2_check = QCheckBox("Enable Option 2")
        self.option3_check = QCheckBox("Auto-save results")
        
        options_layout.addWidget(self.option1_check)
        options_layout.addWidget(self.option2_check)
        options_layout.addWidget(self.option3_check)
        
        options_group.setLayout(options_layout)
        layout.addWidget(options_group)
        
        # Group 3: Output
        output_group = QGroupBox("Output Log")
        output_layout = QVBoxLayout()
        
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setPlaceholderText("Output will appear here...")
        self.output_text.setMaximumHeight(150)
        output_layout.addWidget(self.output_text)
        
        clear_btn = QPushButton("Clear Log")
        clear_btn.clicked.connect(lambda: self.output_text.clear())
        output_layout.addWidget(clear_btn)
        
        output_group.setLayout(output_layout)
        layout.addWidget(output_group)
        
        layout.addStretch()
        return tab
        
    def create_settings_tab(self):
        """สร้าง Settings Tab"""
        tab = QWidget()
        layout = QVBoxLayout()
        tab.setLayout(layout)
        
        # General Settings Group
        general_group = QGroupBox("General Settings")
        general_layout = QVBoxLayout()
        
        # Priority ComboBox
        priority_row = QHBoxLayout()
        priority_row.addWidget(QLabel("Priority:"))
        priority_combo = QComboBox()
        priority_combo.addItems(["Low", "Normal", "High", "Real-time"])
        priority_combo.setCurrentText("Normal")
        priority_row.addWidget(priority_combo)
        priority_row.addStretch()
        general_layout.addLayout(priority_row)
        
        # Thread Count
        thread_row = QHBoxLayout()
        thread_row.addWidget(QLabel("Thread Count:"))
        thread_spin = QSpinBox()
        thread_spin.setRange(1, 16)
        thread_spin.setValue(4)
        thread_row.addWidget(thread_spin)
        thread_row.addStretch()
        general_layout.addLayout(thread_row)
        
        # Timeout
        timeout_row = QHBoxLayout()
        timeout_row.addWidget(QLabel("Timeout (seconds):"))
        timeout_spin = QSpinBox()
        timeout_spin.setRange(1, 3600)
        timeout_spin.setValue(30)
        timeout_row.addWidget(timeout_spin)
        timeout_row.addStretch()
        general_layout.addLayout(timeout_row)
        
        general_group.setLayout(general_layout)
        layout.addWidget(general_group)
        
        # Display Settings
        display_group = QGroupBox("Display Settings")
        display_layout = QVBoxLayout()
        
        self.show_notifications = QCheckBox("Show notifications")
        self.show_notifications.setChecked(True)
        self.minimize_to_tray = QCheckBox("Minimize to system tray")
        self.start_minimized = QCheckBox("Start minimized")
        
        display_layout.addWidget(self.show_notifications)
        display_layout.addWidget(self.minimize_to_tray)
        display_layout.addWidget(self.start_minimized)
        
        display_group.setLayout(display_layout)
        layout.addWidget(display_group)
        
        layout.addStretch()
        return tab
        
    def create_advanced_tab(self):
        """สร้าง Advanced Tab"""
        tab = QWidget()
        layout = QVBoxLayout()
        tab.setLayout(layout)
        
        # Advanced Options
        advanced_group = QGroupBox("Advanced Configuration")
        advanced_layout = QVBoxLayout()
        
        # Radio Buttons
        mode_label = QLabel("Processing Mode:")
        advanced_layout.addWidget(mode_label)
        
        self.mode_group = QButtonGroup()
        radio1 = QRadioButton("Fast Mode (Less accurate)")
        radio2 = QRadioButton("Balanced Mode (Recommended)")
        radio3 = QRadioButton("Precise Mode (Slower)")
        
        radio2.setChecked(True)
        
        self.mode_group.addButton(radio1, 1)
        self.mode_group.addButton(radio2, 2)
        self.mode_group.addButton(radio3, 3)
        
        advanced_layout.addWidget(radio1)
        advanced_layout.addWidget(radio2)
        advanced_layout.addWidget(radio3)
        
        # Slider
        slider_label = QLabel("Performance Level: 50%")
        advanced_layout.addWidget(slider_label)
        
        slider = QSlider(Qt.Horizontal)
        slider.setRange(0, 100)
        slider.setValue(50)
        slider.setTickPosition(QSlider.TicksBelow)
        slider.setTickInterval(10)
        slider.valueChanged.connect(lambda v: slider_label.setText(f"Performance Level: {v}%"))
        advanced_layout.addWidget(slider)
        
        advanced_group.setLayout(advanced_layout)
        layout.addWidget(advanced_group)
        
        # Custom Commands
        commands_group = QGroupBox("Custom Commands")
        commands_layout = QVBoxLayout()
        
        commands_text = QTextEdit()
        commands_text.setPlaceholderText("Enter custom commands here...\nOne command per line")
        commands_text.setMaximumHeight(150)
        commands_layout.addWidget(commands_text)
        
        commands_group.setLayout(commands_layout)
        layout.addWidget(commands_group)
        
        layout.addStretch()
        return tab
        
    def browse_file(self):
        """เปิด File Dialog"""
        file_name, _ = QFileDialog.getOpenFileName(
            self, 
            "Select File", 
            "", 
            "All Files (*);;Text Files (*.txt);;Data Files (*.dat)"
        )
        if file_name:
            self.file_path.setText(file_name)
            self.log_output(f"Selected file: {file_name}")
            
    def on_mode_changed(self, text):
        """เมื่อเปลี่ยน mode"""
        self.log_output(f"Mode changed to: {text}")
        self.statusBar().showMessage(f"Current mode: {text}")
        
    def on_start(self):
        """เมื่อกดปุ่ม Start"""
        mode = self.mode_combo.currentText()
        text = self.text_input.text()
        file = self.file_path.text()
        
        self.log_output("=" * 50)
        self.log_output("Starting operation...")
        self.log_output(f"Mode: {mode}")
        
        if text:
            self.log_output(f"Input text: {text}")
        if file:
            self.log_output(f"File path: {file}")
            
        self.log_output(f"Option 1: {'Enabled' if self.option1_check.isChecked() else 'Disabled'}")
        self.log_output(f"Option 2: {'Enabled' if self.option2_check.isChecked() else 'Disabled'}")
        self.log_output("Operation started successfully!")
        self.log_output("=" * 50)
        
        self.statusBar().showMessage("Running...")
        
        # แสดง notification
        if hasattr(self, 'show_notifications') and self.show_notifications.isChecked():
            QMessageBox.information(self, "Started", "Operation has been started!")
        
    def on_stop(self):
        """เมื่อกดปุ่ม Stop"""
        self.log_output("Stopping operation...")
        self.statusBar().showMessage("Stopped")
        
    def log_output(self, message):
        """เพิ่มข้อความใน output log"""
        self.output_text.append(message)
        # Scroll to bottom
        scrollbar = self.output_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())


def main():
    app = QApplication(sys.argv)
    
    # ใช้ Windows style
    app.setStyle('Fusion')
    
    # สร้าง color palette แบบ Windows
    palette = QPalette()
    palette.setColor(QPalette.Window, QColor(240, 240, 240))
    palette.setColor(QPalette.WindowText, Qt.black)
    palette.setColor(QPalette.Base, QColor(255, 255, 255))
    palette.setColor(QPalette.AlternateBase, QColor(245, 245, 245))
    palette.setColor(QPalette.ToolTipBase, Qt.white)
    palette.setColor(QPalette.ToolTipText, Qt.black)
    palette.setColor(QPalette.Text, Qt.black)
    palette.setColor(QPalette.Button, QColor(225, 225, 225))
    palette.setColor(QPalette.ButtonText, Qt.black)
    palette.setColor(QPalette.Link, QColor(0, 120, 215))
    palette.setColor(QPalette.Highlight, QColor(0, 120, 215))
    palette.setColor(QPalette.HighlightedText, Qt.white)
    
    app.setPalette(palette)
    
    window = FFZikApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
