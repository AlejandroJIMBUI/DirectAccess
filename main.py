import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QFont, QFontDatabase
from PyQt6.QtCore import QTimer

# Import Modules
from UI.main_window import ShortcutManager
from utils.config import *
from utils.relative_path import resource_path
from utils.updater import check_for_updates, show_update_notification

# Program version
APP_VERSION = app_version

if __name__ == "__main__":
    app = QApplication(sys.argv)

    #Font Config
    abeezee_path = resource_path("resources/fonts/ABeeZee-Regular.ttf")
    font_id = QFontDatabase.addApplicationFont(abeezee_path)
    family = QFontDatabase.applicationFontFamilies(font_id)[0]      
    font = QFont(family, 10)
    app.setFont(font)

    window = ShortcutManager()
    window.show()
    
    # Verify for Updates
    def verify_update():
        update_data = check_for_updates(APP_VERSION)
        if update_data:
            show_update_notification(window, update_data)

    QTimer.singleShot(1000, verify_update)
    
    sys.exit(app.exec())
