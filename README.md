# Rebooted

A repair tool for Windows. Rebooted fixes common Windows problems with the repair tools already built into Windows, and points you to the right free tool for everything else. Free.

**[Download the latest version](https://github.com/isstillbooting/Rebooted/releases/latest)**

![Rebooted's Repair page](screenshots/repair.png)

## What it fixes
- Damaged or missing Windows system files
- Windows Update that is stuck or keeps failing
- Internet and network problems
- A frozen taskbar, Start menu or File Explorer
- Broken or blank icons
- Microsoft Store problems
- Printers that are stuck
- Errors in the file system on a drive

Every repair checks first and asks before it changes anything. Bigger repairs offer to make a restore point first, so you can always go back.

## What it helps with
Some problems need other tools. Rebooted finds them, installs them with winget from the official source, and opens them for you:
- Viruses and malware: Emsisoft Emergency Kit
- A drive that might be dying: CrystalDiskInfo
- Bad RAM: MemTest86
- Crashes and blue screens: BlueScreenView and WhoCrashed
- Graphics driver trouble: DDU
- Deleted files: Recuva
- Windows that won't start: Ventoy

These programs are made by others, and the program itself does the work. Programs Rebooted installed can be removed from inside Rebooted.

## What it can't fix
- Broken hardware, like a dead drive, RAM or screen. Tools can find it, but the part has to be replaced
- Problems inside other apps or games
- Files that new files have already been saved over

## This PC
<img align="right" src="screenshots/this-pc-card.png" width="200" alt="The This PC card in Rebooted's side menu">

- Your Windows version, processor, graphics, memory and every drive, right in the side menu
- Click a part to see the tools that fit it. A processor gets CPU-Z and HWiNFO, a drive gets CrystalDiskInfo and Recuva
- Folds away when you don't need it

<br clear="right">

## Screenshots

**More tools: free programs, installed for you**
![External tools](screenshots/external-tools.png)

**More tools: the useful tools hidden in Windows**
![Windows tools](screenshots/windows-tools.png)

**This PC: your hardware, with the right tools for each part**
![This PC](screenshots/this-pc.png)

**Settings & about**
![Settings and about](screenshots/settings.png)

## Consent first
- Nothing is changed without asking you
- Start with Windows is off unless you turn it on, and Rebooted checks in now and then to make sure you still want it
- Updates are only installed when you say yes
- Uninstalling is one button, with no guilt trip

## Permissions
- Runs as administrator, because Windows' repair tools need it
- Goes online only to check for updates, test your internet connection, and download tools you choose to install. No data about you or your PC is sent anywhere

## Requirements
- Made for Windows 11 (64-bit)
- Not tested on Windows 10 yet, but it should work there too

## Install
1. Download the `.msi` from the [latest release](https://github.com/isstillbooting/Rebooted/releases/latest) and run it
2. If Windows says "Windows protected your PC", click "More info" and then "Run anyway". Rebooted isn't signed yet
3. Follow the installer. Rebooted opens when it's done

Rebooted updates itself after that: it tells you when a new version is out, and you decide.

## Support
Rebooted is free. If it helped you, you can [buy me a coffee](https://buymeacoffee.com/isstillbood).

Found a problem or have an idea? Email isstillbooting@gmail.com.

## Disclaimer
Rebooted uses Windows' own repair tools, but repairs always carry some risk. Make a backup of anything important first. Rebooted isn't affiliated with Microsoft or with the makers of the tools it links to. Windows is a trademark of Microsoft.

Made by isstillbooting, with Claude as professional bug eater.
