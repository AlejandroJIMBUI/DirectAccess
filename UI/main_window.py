import os
import sys
import json
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QListWidget, QLineEdit, QLabel, QFileDialog,
    QMessageBox, QListWidgetItem, QFileIconProvider, QPushButton, QMenu
)
from PyQt6.QtCore import Qt, QSize, QFileInfo
from PyQt6.QtGui import QIcon

from UI.menu_bar import FileMenu
from utils.relative_path import resource_path
from utils.config import *

class ShortcutManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{app_name} {app_version}")
        self.setGeometry(100, 100, 300, 500)
        self.setWindowIcon(QIcon(resource_path("resources/images/icon.ico")))

        # Config
        self.icon_size = QSize(64, 64)
        self.data_file = resource_path("shortcuts.json")

        # Data Loader
        self.shortcuts = []
        self.load_shortcuts()

        # UI
        self.init_ui()
        self.update_list()

    def init_ui(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.layout = QVBoxLayout()
        self.central_widget.setLayout(self.layout)

        # Menu
        menu_bar = FileMenu(self)
        self.setMenuBar(menu_bar)

        # Shortcut list
        self.list_widget = QListWidget()
        self.list_widget.setIconSize(self.icon_size)
        self.list_widget.setSpacing(5)
        self.list_widget.itemDoubleClicked.connect(self.run_shortcut)

        # Context menu
        self.list_widget.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.list_widget.customContextMenuRequested.connect(self.show_context_menu)

        self.layout.addWidget(self.list_widget)

        # Form
        self.form_widget = QWidget()
        self.form_layout = QVBoxLayout(self.form_widget)

        self.name_label = QLabel("Name:")
        self.name_input = QLineEdit()
        self.form_layout.addWidget(self.name_label)
        self.form_layout.addWidget(self.name_input)

        self.path_label = QLabel("Path:")
        self.path_input = QLineEdit()
        self.browse_button = QPushButton("Browse...")
        self.browse_button.clicked.connect(self.browse_file)

        path_layout = QHBoxLayout()
        path_layout.addWidget(self.path_input)
        path_layout.addWidget(self.browse_button)

        self.form_layout.addWidget(self.path_label)
        self.form_layout.addLayout(path_layout)

        # Action buttons
        self.form_buttons = QWidget()
        self.buttons_layout = QHBoxLayout(self.form_buttons)

        self.save_button = QPushButton("Save")
        self.save_button.clicked.connect(self.save_form_action)
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.cancel_form)

        self.buttons_layout.addWidget(self.save_button)
        self.buttons_layout.addWidget(self.cancel_button)

        self.form_layout.addWidget(self.form_buttons)

        # Hide form at start
        self.form_widget.setVisible(False)
        self.layout.addWidget(self.form_widget)

        self.current_form_action = None
        self.current_edit_index = None

    def show_context_menu(self, position):
        if not self.list_widget.selectedItems():
            return

        menu = QMenu()
        edit_action = menu.addAction("Edit")
        edit_action.triggered.connect(self.show_edit_form)

        delete_action = menu.addAction("Delete")
        delete_action.triggered.connect(self.delete_shortcut)

        menu.exec(self.list_widget.viewport().mapToGlobal(position))

    def show_add_form(self):
        self.clear_form()
        self.current_form_action = "add"
        self.form_widget.setVisible(True)

    def show_edit_form(self):
        selected_items = self.list_widget.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Error", "Select a shortcut to edit")
            return

        index = self.list_widget.row(selected_items[0])
        self.current_form_action = "edit"
        self.current_edit_index = index

        shortcut = self.shortcuts[index]
        self.name_input.setText(shortcut["name"])
        self.path_input.setText(shortcut["path"])

        self.form_widget.setVisible(True)

    def save_form_action(self):
        if self.current_form_action == "add":
            self.add_shortcut()
        elif self.current_form_action == "edit":
            self.edit_shortcut()

    def cancel_form(self):
        self.form_widget.setVisible(False)
        self.clear_form()

    def clear_form(self):
        self.name_input.clear()
        self.path_input.clear()
        self.current_form_action = None
        self.current_edit_index = None

    # File Manager
    def get_file_icon(self, path):
        if not path or not os.path.exists(path):
            return QIcon()

        try:
            provider = QFileIconProvider()
            file_info = QFileInfo(path)
            return provider.icon(file_info)
        except Exception as e:
            print(f"Error getting icon for {path}: {e}")
            return QIcon()

    def browse_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select executable file",
            "",
            "Ejecutables (*.exe *.bat *.lnk *.url);;All files (*)",
        )
        if file_path:
            self.path_input.setText(file_path)
            if not self.name_input.text():
                name = os.path.splitext(os.path.basename(file_path))[0]
                self.name_input.setText(name)

    # Crud shortcuts
    def add_shortcut(self):
        name = self.name_input.text().strip()
        path = self.path_input.text().strip()

        if not name or not path:
            QMessageBox.warning(self, "Error", "Name and path are required")
            return

        if not os.path.exists(path):
            QMessageBox.warning(self, "Error", "The specified path does not exist")
            return

        self.shortcuts.append({"name": name, "path": path})
        self.save_shortcuts()
        self.update_list()
        self.cancel_form()

    def edit_shortcut(self):
        if self.current_edit_index is None:
            return

        name = self.name_input.text().strip()
        path = self.path_input.text().strip()

        if not name or not path:
            QMessageBox.warning(self, "Error", "Name and path are required")
            return

        if not os.path.exists(path):
            QMessageBox.warning(self, "Error", "The specified path does not exist")
            return

        self.shortcuts[self.current_edit_index] = {"name": name, "path": path}
        self.save_shortcuts()
        self.update_list()
        self.cancel_form()

    def delete_shortcut(self):
        selected_items = self.list_widget.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Error", "Select a shortcut to delete")
            return

        index = self.list_widget.row(selected_items[0])
        reply = QMessageBox.question(
            self,
            "Confirm",
            f"¿Delete '{self.shortcuts[index]['name']}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )

        if reply == QMessageBox.StandardButton.Yes:
            del self.shortcuts[index]
            self.save_shortcuts()
            self.update_list()
            self.clear_form()

    
    def run_selected_shortcut(self):
        selected_items = self.list_widget.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Error", "Select a shortcut to run")
            return

        self.run_shortcut(selected_items[0])

    def run_shortcut(self, item):
        index = self.list_widget.row(item)
        path = self.shortcuts[index]["path"]

        try:
            if sys.platform == "win32":
                os.startfile(path)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not be executed: {str(e)}")

    # Update and persistence
    def update_list(self):
        self.list_widget.clear()
        for shortcut in self.shortcuts:
            item = QListWidgetItem(shortcut["name"])
            icon = self.get_file_icon(shortcut["path"])
            item.setIcon(icon)
            item.setData(Qt.ItemDataRole.UserRole, shortcut["path"])
            item.setToolTip(shortcut["path"])
            self.list_widget.addItem(item)

    def load_shortcuts(self):
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, "r") as f:
                    self.shortcuts = json.load(f)
        except Exception as e:
            QMessageBox.warning(
                self, "Error", f"The shortcuts could not be loaded: {str(e)}"
            )
            self.shortcuts = []

    def save_shortcuts(self):
        try:
            with open(self.data_file, "w") as f:
                json.dump(self.shortcuts, f, indent=2)
        except Exception as e:
            QMessageBox.critical(
                self, "Error", f"The shortcuts could not be saved: {str(e)}"
            )
