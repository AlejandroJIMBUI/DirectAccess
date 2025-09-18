<div align="center">
  <img alt="logo" width="150" src="https://github.com/AlejandroJIMBUI/proyAssets/blob/main/DirectAccess_Assets/icon.png?raw=true?raw=true"/>
  <h1>DirectAccess</h1>
</div>

<div align="center">
   <a href="https://www.python.org/downloads/" target="_blank">
   <img src="https://img.shields.io/static/v1?style=flat-square&label=Python&message=3.9.0%2B&logo=python&labelColor=282828&logoColor=3776AB&color=414b32" alt="Python: 3.9.0"+ />
   </a>
</div>

**DirectAccess** is a shortcut manager for Windows built entirely with Python and the PyQt6 library, it is fast and easy to use.

---

# System Requirements

- **Operating System**: Windows 10/11 (64-bit)
- **Python**: Version 3.9 or higher
- **Dependencies**:
  - PyQt6
  - Requests

---

# Installation

### Option 1: Executable (Recommended)
1. Download the installer from [DirectAccess 1.0.0](https://github.com/AlejandroJIMBUI/DirectAccess/releases/tag/1.0.0).
2. Run the installer and follow the on-screen instructions.
3. Once installed, launch the application from the Start menu.

### Option 2: Portable Application
1. Download the .zip file with the portable application from [DirectAccess 1.0.0](https://github.com/AlejandroJIMBUI/DirectAccess/releases/tag/1.0.0).
2. Unzip the .zip file ([7-Zip](https://www.7-zip.org/) recommended).
3. Once the .zip file is unzipped, Run the DirectAccess.exe file.

### Option 3: Source Code Installation
1. Clone this repository using the following command:
   ```bash
   git clone https://github.com/AlejandroJIMBUI/DirectAccess.git
   cd sample-browser
   ```
2. Create a Virtual Environment and Install Dependencies:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Run the Application:
   ```bash
   python main.py
   ```

---

# interface screenshoots

<details close>
  <summary>Images</summary>

### Main view
![Main view](https://github.com/AlejandroJIMBUI/proyAssets/blob/main/DirectAccess_Assets/DirecAcess_screenshot_1.png?raw=true?raw=true)

### Add shortcut
![Add shortcut](https://github.com/AlejandroJIMBUI/proyAssets/blob/main/DirectAccess_Assets/DirecAcess_screenshot_2.png?raw=true)

### Edit shortcut
![Edit shortcut](https://github.com/AlejandroJIMBUI/proyAssets/blob/main/DirectAccess_Assets/DirecAcess_screenshot_3.png?raw=true)

</details>


---

# Usage

1. When you start the application, go to the file menu and select the "Add shortcut" option.
2. In the menu you can choose a name and search for the path to your shortcut.
3. Once you have finished configuring your shortcut, click on the "save" button.
4. You can edit and delete your shortcuts by left-clicking on them or from the "File" menu.

---

# Development

### Setting Up the Development Environment
- Install Development Dependencies
   ```bash
   pip install -r requirements.txt
   ```

### Building the Application
- Generating Executables with PyInstaller
   ```bash
   pyinstaller --onefile --windowed main.py
   ```

### Key Build Options:
- `--onefile`: Single executable output
- `--windowed`: Prevent console window display (GUI apps)
- `--name`: Set output application name
- `--icon`: Specify application icon
- `--add-data`: Include additional resource files

### Post-Build Verification:
- Check generated files in /dist directory
- Test executable functionality
- Validate resource inclusion

---

# Downloads

**Latest Release**: [DirectAccess 1.0.0](https://github.com/AlejandroJIMBUI/DirectAccess/releases/tag/1.0.0)
