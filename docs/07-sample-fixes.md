# Stage 6: Real Gemini sample fixes

Status: awaiting human review. These are real Gemini results, not approved fixes.

One example per case from docs/04-build-notes.md was normalized before calling app/gemini.py. SQLite was not used. Failed calls are recorded without retries.

For every case, check simple English, one to five numbered steps, commands for the right operating system or labeled alternatives, safe instructions, and a final check with an action and an observable success result.

## `python_not_recognized`

**What happened**

Your computer cannot find the Python program when you type it into the terminal. This usually happens because Python was not added to your system&#x27;s PATH during installation.

**Steps to fix it**

1. Open your Start menu and search for &quot;Add or remove programs&quot;.
2. Find Python in the list of installed apps, click it, and select &quot;Modify&quot;.
3. Click &quot;Modify&quot; on the setup window and check the box next to &quot;Add Python to environment variables&quot; or &quot;Add python.exe to PATH&quot;.
4. Complete the setup steps, close your current terminal window, and open a new terminal.

**Check that it worked**

Type python --version in your new terminal and press Enter. Success looks like seeing your installed Python version number printed on the screen.

## `python_module_missing`

**What happened**

This error means that Python cannot find the &quot;requests&quot; library because it is not installed in your current environment.

**Steps to fix it**

1. Open your terminal or command prompt.
2. Run the command: pip install requests

**Check that it worked**

Run your Python script again. Success looks like the script running without the ModuleNotFoundError.

## `pip_not_recognized`

**What happened**

Your computer cannot find the pip command because Python was not added to your system PATH during installation. This means the terminal does not know where to look for Python tools.

**Steps to fix it**

1. Open your Start menu and search for Add or remove programs, then open it.
2. Search for Python in the installed apps list, click the three dots, and select Modify.
3. Click Modify in the window that appears, and check the box for Add Python to environment variables if it is unchecked.
4. Click Next or Install to update your Python installation, then close your terminal and open a new one.

**Check that it worked**

Type python -m pip --version in your terminal and press Enter. Success looks like seeing the installed version number of pip instead of an error message.

## `pip_no_distribution`

**What happened**

This error means that the package version you asked for does not exist on the Python Package Index. Python cannot find a distribution to download.

**Steps to fix it**

1. Open your terminal or command prompt.
2. Run `pip index versions requests` to see the list of all available versions for this package.
3. Choose a valid version number from the list shown in the terminal.
4. Run `pip install requests==VERSION` in your terminal, replacing VERSION with the valid version number you chose.

**Check that it worked**

Run `pip list` in your terminal and check that the package appears in the list with the correct version number.

## `git_not_recognized`

**What happened**

Your computer cannot find the Git command because Git is either not installed or its path is missing from your system environment variables.

**Steps to fix it**

1. Open your command prompt or terminal.
2. Type &#x27;git --version&#x27; and press Enter to see if Git is already installed.
3. If you see an error, download the official Git installer from git-scm.com and run it.
4. During installation on Windows, make sure to check the option that adds Git to your system PATH.

**Check that it worked**

Open a brand new terminal window, type &#x27;git --version&#x27;, and press Enter. Success looks like seeing the installed version number of Git instead of an error message.

## `git_not_repository`

**What happened**

You ran a Git command in a folder that is not tracked by Git. Git needs to be initialized in this folder before you can use it.

**Steps to fix it**

1. Open your terminal and make sure you are in your project folder.
2. Run the command: git init

**Check that it worked**

Run the command &#x27;git status&#x27; in your terminal. Success looks like a message that says &#x27;No commits yet&#x27; and lists your untracked files instead of the fatal error.

## `node_command_missing`

**What happened**

Your computer cannot find the Node.js command because Node.js is either not installed or not added to your system path.

**Steps to fix it**

1. Open your web browser and go to the official Node.js website to download the installer for your operating system.
2. Run the downloaded installer and complete the setup wizard, making sure to check the option that adds Node to your PATH.
3. Close your current terminal window completely and open a new terminal window to load the updated system settings.

**Check that it worked**

Type node -v in your new terminal and press Enter. Success looks like seeing a version number printed on the screen, such as v18.16.0.

## `npm_package_json_missing`

**What happened**

This error happens when npm tries to run a command, but there is no package.json file in your current folder. Node.js needs this file to know what project it is working on.

**Steps to fix it**

1. Open your terminal or command prompt.
2. Type the command &#x27;dir&#x27; on Windows or &#x27;ls&#x27; on Mac and Linux to check your current files.
3. If you are not in your project folder, type &#x27;cd&#x27; followed by the folder name to go inside it.
4. Type the command &#x27;npm init -y&#x27; in your terminal and press Enter to create a basic package.json file automatically.

**Check that it worked**

Type &#x27;ls&#x27; or &#x27;dir&#x27; again in your terminal. Success means you see a file named &#x27;package.json&#x27; listed in the folder.

## `vscode_command_missing`

**What happened**

This error means your terminal cannot find the Visual Studio Code command-line tool. It happens when the shell does not know where the code command is located.

**Steps to fix it**

1. Open Visual Studio Code on your computer.
2. Open the Command Palette by pressing Command+Shift+P on macOS or Ctrl+Shift+P on Windows and Linux.
3. Type &#x27;Shell Command&#x27; and select &#x27;Shell Command: Install &#x27;code&#x27; command in PATH&#x27;.
4. Restart your terminal window to apply the changes.

**Check that it worked**

Type &#x27;code .&#x27; in your terminal and press Enter. Success is when Visual Studio Code opens your current folder in a new window.

## `vscode_select_python`

**What happened**

Visual Studio Code is showing an error because it does not know which Python interpreter to use for your project. You need to select the correct Python environment so your code can run.

**Steps to fix it**

1. Open the Command Palette in VS Code by pressing Ctrl+Shift+P on Windows and Linux, or Cmd+Shift+P on Mac.
2. Type &#x27;Python: Select Interpreter&#x27; in the search box and press Enter.
3. Choose your project&#x27;s virtual environment or the global Python installation from the list that appears.

**Check that it worked**

Look at the bottom right corner of the VS Code window. Success looks like seeing the correct Python version number displayed in the status bar.

