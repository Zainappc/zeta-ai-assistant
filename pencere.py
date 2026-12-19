"""Optional Windows app window, using the default Chrome or Edge installation."""
import os, subprocess, webbrowser, threading
from pathlib import Path
from zeta import ThreadingHTTPServer, Handler

def window(url):
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,r"Software\Microsoft\Windows\Shell\Associations\UrlAssociations\https\UserChoice") as key:
            name=winreg.QueryValueEx(key,"ProgId")[0].lower()
        if name.startswith("chrome"):
            path="Google/Chrome/Application/chrome.exe"
        elif name.startswith("msedge"):
            path="Microsoft/Edge/Application/msedge.exe"
        else:
            return webbrowser.open(url)
        for key in ("ProgramFiles","ProgramFiles(x86)","LOCALAPPDATA"):
            if os.environ.get(key):
                exe=Path(os.environ[key])/path
                if exe.is_file():
                    subprocess.Popen([str(exe),"--app="+url])
                    return
    except (OSError,ImportError):
        pass
    webbrowser.open(url)

if __name__=="__main__":
    with ThreadingHTTPServer(("127.0.0.1",18746),Handler) as server:
        server.address="127.0.0.1:18746"
        print("ZETA 3 | http://127.0.0.1:18746 | Ctrl+C")
        threading.Timer(.5,window,["http://"+server.address]).start()
        server.serve_forever()
