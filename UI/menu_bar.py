from PyQt6.QtWidgets import QMenuBar, QMenu, QMessageBox, QLabel
from PyQt6.QtGui import QAction, QPixmap

# Import Modules
from utils.config import *
from utils.relative_path import resource_path

class FileMenu(QMenuBar):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self._create_file_menu()

    def _create_file_menu(self):
        file_menu = QMenu("&File", self)

        # Add shortcut
        add_action = QAction("&Add shortcut", self)
        add_action.triggered.connect(self.parent.show_add_form)
        file_menu.addAction(add_action)

        # Edit shortcut
        edit_action = QAction("&Edit shortcut", self)
        edit_action.triggered.connect(self.parent.show_edit_form)
        file_menu.addAction(edit_action)

        # Delete shortcut
        delete_action = QAction("&Delete shortcut", self)
        delete_action.triggered.connect(self.parent.delete_shortcut)
        file_menu.addAction(delete_action)

        file_menu.addSeparator()

        # Info
        info_action = QAction("&Info", self)
        info_action.triggered.connect(self.show_info)
        file_menu.addAction(info_action)

        file_menu.addSeparator()

        # Exit
        exit_action = QAction("&Exit", self)
        exit_action.triggered.connect(self.parent.close)
        file_menu.addAction(exit_action)

        self.addMenu(file_menu)
        

    # Info MessageBox
    def show_info(self):
        msg_box = QMessageBox(self.parent)
        msg_box.setWindowTitle("Info")
        msg_box.setText(f"{app_name}\nVersion {app_version}\n\nBy AlejandroJ07")
        
        label_imagen = QLabel()
        pixmap = QPixmap(resource_path("resources/images/icon.png"))
        
        pixmap = pixmap.scaled(180, 180)
        label_imagen.setPixmap(pixmap)
        
        msg_box.setIconPixmap(pixmap)
        
        msg_box.exec()
    

