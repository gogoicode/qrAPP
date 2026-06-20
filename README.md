<<<<<<< HEAD
# Premium QR Code Generator

A lightweight, modern, and beautiful desktop application written in Python using Tkinter to convert web links (URLs) into high-quality QR codes. 

## Features
- ✨ **Modern Dark UI**: A clean, dark-themed styling utilizing Slate backgrounds and Indigo accents.
- ⚡ **Interactive Buttons**: Dynamic hover animations for buttons.
- 🔍 **Real-Time Validation**: Validates the entered URL to verify format (`http://` or `https://`).
- 💾 **Save to Device**: Save generated QR codes as `.png` images.
- 🧼 **One-Click Clear**: Easily reset the input field and generated image.

---

## Running Locally

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your system.

### 2. Install Dependencies
Install the required libraries:
```bash
pip install qrcode pillow
```

### 3. Run the App
```bash
python QR_app.py
```

---

## How to Compile / Build Locally
To create a standalone executable (`.exe` on Windows, `.app` on macOS, or a binary on Linux) so users don't need Python installed, use PyInstaller:

1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```
2. Build the app using the provided `.spec` configuration:
   ```bash
   pyinstaller QR_app.spec --clean
   ```
3. Locate the finished executable inside the `dist/` directory.

---

## How to Host on GitHub and Distribute

Follow these steps to host your application on GitHub so anyone can download and run the pre-built application:

### Step 1: Upload Your Code to GitHub
1. Create a new repository on GitHub (e.g., named `qrAPP`). Do not initialize it with a README or `.gitignore` since they already exist in your local folder.
2. Open your terminal in the project folder and run the following commands:
   ```bash
   git init
   git add .
   git commit -m "feat: modern UI and GitHub Actions workflow"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```
   *(Be sure to replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your actual GitHub details).*

### Step 2: Creating a Tag / Release (Auto-Build)
We have configured a **GitHub Actions Workflow** (`.github/workflows/build.yml`) that automates the build process whenever you tag a new version.
1. When you are ready to publish, tag your commit and push it to GitHub:
   ```bash
   git tag v1.0.0
   git push origin v1.0.0
   ```
2. The GitHub Action will automatically:
   - Spin up a clean Windows environment.
   - Install Python, Pillow, and PyInstaller.
   - Package the app using `QR_app.spec`.
   - Create a GitHub Release and attach the compiled `QR_app.exe` directly to it.

### Step 3: Downloading and Using the App
People can download and use your app directly:
1. Go to your GitHub repository URL in a browser.
2. On the right-side panel, click on **Releases** (or click the tag name).
3. Under **Assets**, click on `QR_app.exe` to download the executable.
4. Double-click the downloaded `.exe` to run it! (No Python installation required).

> [!NOTE]
> Since the executable is compiled on Windows, it is a Windows executable (`.exe`) designed to run on Windows PCs. To target other platforms like macOS or Linux, they can run the Python script natively or run the PyInstaller command on those respective operating systems to compile a platform-native executable.
=======
# qrAPP
Made a desktop application using Python to convert links into QR Code, used tkinter for the GUI.

Quick Start
To run the application without setting up a Python environment:

Navigate to the dist/ folder in this repository.

Download the qrAPP.exe file.

Launch the executable.

Note: If Windows Defender displays a "SmartScreen" warning, click More info and then Run anyway.
>>>>>>> 6e122240b60e5a33c2c51d2d375d982d9531c634
