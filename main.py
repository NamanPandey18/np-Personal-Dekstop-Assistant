import webbrowser
import os
from urllib.parse import quote_plus
import datetime
import shutil
import platform

class Assistant:
    def __init__ (self,name):
        self.name = name
        self.website = websiteManager()
        self.application = applicationManager()
        self.googlesearch = googlesearchManager()
        self.youtubesearch = youtubesearchManager()
        self.datetime = datetimeManager()
        self.filemanagement = fileManager()
        self.systeminfo = systeminformationManager()

    def display_menu(self):
        print("===========================================")
        print("===========================================")
        print("       PERSONAL DEKSTOP ASSISTANT")
        print("===========================================")
        print("===========================================")
        print("Enter 1 - Open Website")
        print("Enter 2 - Open Application")
        print("Enter 3 - Google Search")
        print("Enter 4 - youtube Search")
        print("Enter 5 - Date & Time")
        print("Enter 6 - File Management")
        print("Enter 7 - System Information")  
        print("Enter 8 - Exit")
        print("===========================================")
        print("===========================================")

    def run (self):
        while True:
            self.display_menu()
            try:
                choice = int(input("Enter Number according to your work :"))
                if choice==1:
                    print ("Open Website")
                    self.website.open_website()
                elif choice==2:
                    print("Open Application")
                    self.application.open_application()
                elif choice==3:
                    print("Google Search")
                    self.googlesearch.google_search()
                elif choice==4:
                    print("Youtube Search")
                    self.youtubesearch.youtube_search()  
                elif choice==5:
                    print("Date & Time")
                    self.datetime.date_time()
                elif choice==6:
                    print("File Management")
                    self.filemanagement.file_management()
                elif choice==7:
                    print("System Information")
                    self.systeminfo.system_information()
                elif choice==8:
                    print("Exit")
                    print("THANKS FOR USING PERSONAL DEKSTOP ASSISTANT")
                    break
                else:
                    print("Invalid Number!!")
                    print("Try Again")

            except ValueError :
                print("Invalid Input!!")
                print("Please enter valid number")      

class websiteManager:
    def open_website(self):
        website = input("Enter website name :").lower().strip()
        websites = {
            "google": "https://www.google.com",
            "youtube": "https://www.youtube.com",
            "github": "https://github.com",
            "wikipedia": "https://www.wikipedia.org",
            "chatgpt": "https://chatgpt.com",
            "instagram": "https://www.instagram.com",
            "facebook": "https://www.facebook.com",
            "linkedin": "https://www.linkedin.com",
            "amazon": "https://www.amazon.in",
            "stackoverflow": "https://stackoverflow.com"
        }
        if not website :
            print("You did not enter website name")
            print("Try again")
            self.open_website()

        else:
            try:
                if website in websites:
                    webbrowser.open(websites[website])
                else:
                    url = "https://www."+ website +".com"
                    webbrowser.open(url)
            except WindowsError :
                print("Something wrong here...")      

class applicationManager:
    def open_application(self):
        app = input("Enter name of application : ").lower().strip()
        applications = {
    # Browsers
    "chrome": "chrome.exe",
    "edge": "msedge.exe",
    "firefox": "firefox.exe",
    "brave": "brave.exe",
    "opera": "opera.exe",

    # Code Editors & IDEs
    "vscode": "code.exe",
    "pycharm": "pycharm64.exe",
    "sublime": "sublime_text.exe",
    "notepad++": "notepad++.exe",
    "visual studio": "devenv.exe",

    # Office Applications
    "word": "winword.exe",
    "excel": "excel.exe",
    "powerpoint": "powerpnt.exe",
    "access": "msaccess.exe",
    "outlook": "outlook.exe",

    # Basic Applications
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
    "explorer": "explorer.exe",
    "cmd": "cmd.exe",
    "powershell": "powershell.exe",
    "taskmanager": "taskmgr.exe",
    "control panel": "control.exe",
    "magnifier": "magnify.exe",
    "osk": "osk.exe",
    "wordpad": "write.exe",

    # System Tools
    "system information": "msinfo32.exe",
    "disk cleanup": "cleanmgr.exe",
    "character map": "charmap.exe",
    "registry editor": "regedit.exe",
    "device manager": "devmgmt.msc",
    "services": "services.msc",
    "event viewer": "eventvwr.msc",
    "computer management": "compmgmt.msc",
    "disk management": "diskmgmt.msc",
    "performance monitor": "perfmon.exe",
    "resource monitor": "resmon.exe",
    "system configuration": "msconfig.exe",
    "windows memory diagnostic": "mdsched.exe",
    "steps recorder": "psr.exe",

    # Windows Utilities
    "snipping tool": "SnippingTool.exe",
    "remote desktop": "mstsc.exe",
    "windows firewall": "wf.msc",
    "sound settings": "mmsys.cpl",
    "date and time": "timedate.cpl",
    "mouse settings": "main.cpl",
    "keyboard settings": "control keyboard",
    "windows version": "winver.exe",
    "programs and features": "appwiz.cpl",
    "network connections": "ncpa.cpl",
    "power options": "powercfg.cpl",
    "internet properties": "inetcpl.cpl",
    "user accounts": "netplwiz.exe",

    # Windows Folders & Settings
    "startup folder": "shell:startup",
    "fonts": "shell:fonts",
    "temp folder": "%temp%",
    "settings": "ms-settings:",
    "windows security": "windowsdefender:",
    "bluetooth settings": "ms-settings:bluetooth",
    "display settings": "ms-settings:display",

    # Communication
    "discord": "Discord.exe",
    "telegram": "Telegram.exe",
    "whatsapp": "WhatsApp.exe",
    "zoom": "Zoom.exe",
    "teams": "Teams.exe",

    # Media Players
    "vlc": "vlc.exe",
    "spotify": "Spotify.exe",
    "windows media player": "wmplayer.exe",
    "obs": "obs64.exe",
    "audacity": "audacity.exe",
    "sound recorder": "soundrecorder.exe",

    # Design & Editing
    "photoshop": "Photoshop.exe",
    "illustrator": "Illustrator.exe",
    "premiere pro": "Adobe Premiere Pro.exe",
    "after effects": "AfterFX.exe",
    "figma": "Figma.exe",

    # Development Tools
    "git bash": "git-bash.exe",
    "postman": "Postman.exe",
    "docker": "Docker Desktop.exe",
    "xampp": "xampp-control.exe",
    "mysql": "MySQLWorkbench.exe",

    # Other Applications
    "steam": "steam.exe",
    "epic games": "EpicGamesLauncher.exe",
    "7zip": "7zFM.exe",
    "winrar": "WinRAR.exe",
    "anydesk": "AnyDesk.exe"
}

        if not app :
            print("You did not enter website name")
            print("Try again")
            self.open_application()

        else:
            try:
                if app in applications :
                    os.startfile(applications[app])
                    print("Application is opening ...")
                else:
                    print("Application not found !!! ")
            except WindowsError:
                print("Something wrong here...")
               
class googlesearchManager:
    def google_search(self):
        query = input("Enter your google query :")
        query = quote_plus(query)
        if not query :
            print("not found ")
            print("because query is empty")
            print("Try again!")
            self.google_search()
        else:
            url = "https://www.google.com/search?q=" + query
            try:
                webbrowser.open(url)
                print("Searching...")
            except WindowsError :
                print("Somthing wrong here...")

class youtubesearchManager:
    def youtube_search(self):
        query = input("Enter your Youtube query :")
        query = quote_plus(query)
        if not query :
            print("not found ")
            print("because query is empty")
            print("Try again!")
            self.youtube_search()
        else:
            url = "https://www.youtube.com/search?q=" + query
            try:
                webbrowser.open(url)
                print("Searching...")
            except WindowsError :
                print("Somthing wrong here...")

class datetimeManager:
    def date_time(self):
        current_date = datetime.date.today()
        current_time = datetime.datetime.now().strftime("%H-%M-%S")
        day = datetime.datetime.now().strftime("%A")
        formatted_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("===========================================")
        print("Current Date  :", current_date)
        print("Current Time  :", current_time)
        print("Day           :",day)
        print("Formatted Day :", formatted_date)
        print("===========================================\n")

class fileManager:
    def file_management(self):
        while True:
            print("===========================================")
            print("             File Manager")
            print("===========================================")
            print("Enter 1 - View Files & Folders")
            print("Enter 2 - Create File ")
            print("Enter 3 - Create Folder")
            print("Enter 4 - Delete File/Folder")
            print("Enter 5 - Rename File/Folder")
            print("Enter 6 - Copy File/Folder")
            print("Enter 7 - Move File/Folder")  
            print("Enter 8 - Exit")
            print("===========================================")

            try:
                choice = int(input("Enter Number according to your work :"))
                if choice==1:
                    print ("View Files & Folders")
                    self.view_files_folders()
                elif choice==2:
                    print("Create File")
                    self.create_file()
                elif choice==3:
                    print("Create Folder")
                    self.create_folder()
                elif choice==4:
                    print("Delete File/Folder")
                    self.delete_file_folder()
                elif choice==5:
                    print("Rename File/Folder")
                    self.rename_file_folder()
                elif choice==6:
                    print("Copy File/Folder")
                    self.copy_file_folder()
                elif choice==7:
                    print("Move File/Folder")
                    self.move_file_folder()
                elif choice==8:
                    print("Exit")
                    print("THANKS FOR USING PERSONAL DEKSTOP ASSISTANT'S FILE MANAGER")
                    break
                else:
                    print("Invalid Number!!")
                    print("Try Again")

            except ValueError :
                print("Invalid Input!!")
                print("Please enter valid number")  

    def view_files_folders(self):

        path = input("Enter folder path: ").strip()
    
        if not path:
            print("Path cannot be empty!")
            print("Try Again")
            self.view_files_folders()
        try:
            if os.path.exists(path) and os.path.isdir(path):
        
                print("============ FILES & FOLDERS =============")
        
                for root, folders, files in os.walk(path):
        
                    for folder in folders:
                        print("[FOLDER]", os.path.join(root, folder))
        
                    for file in files:
                        print("[FILE]", os.path.join(root, file))
        
                print("===========================================")
        
            else:
                print("Invalid folder path!")
    
        except FileExistsError:
            print("Invalid Path")
    
                 
    def create_file(self):
        folder_path = input("Enter Folder path : ")
        if not folder_path:
            print("Folder path cann't be empty")
            print("Try Again")
            self.create_file()

        else:
            try:
                if os.path.exists(folder_path) and os.path.isdir(folder_path):
                    print("Folder exists")
                    file_name = input("Enter File name : ")

                    if not file_name:
                        print("File name cann't be empty")
                        print("Try Again")
                        self.create_file()

                    else:
                        try:
                            path = os.path.join(folder_path, file_name)
                            if os.path.exists(path):
                                print("Folder already has this file")
                            else:
                                with open(path,"w") as f :
                                    pass

                                print("File successfully created")

                        except PermissionError:
                            print("Permission denied! You cannot create a file in this folder.")

                else:
                    print("Folder not exits")
                    return
                
            except FileNotFoundError :
                print("Something Went Wrong !!!")


    def create_folder(self):
        root_path = input("Enter Root path : ")

        if not root_path:

            print("Root path cann't be empty")
            print("Try Again")
            self.create_folder()

        else:
            try:
                if os.path.exists(root_path) and os.path.isdir(root_path):

                    print("Root exists")
                    folder_name = input("Enter folder name : ")

                    if not folder_name:

                        print("Folder name cann't be empty")
                        print("Try Again")
                        self.create_folder()

                    else:
                        try:
                            path = os.path.join(root_path, folder_name)

                            if os.path.exists(path):
                                print("A file or folder with this name already esists")

                            else:
                                os.makedir(path)
                                print("Folder successfully created")

                        except PermissionError:
                            print("Permission denied! You cannot create folder.")

                else:
                    print("Root not exits")
                    return
                
            except FileNotFoundError :
                print("Something Went Wrong !!!")


    def delete_file_folder(self):
        path = input("Enter Path : ").strip()

        if not path:
            print("Path cann't be empty")
            print("Try Again")
            self.delete_file_folder()

        else:
            try:
                if os.path.exists(path) :
                    print("Path found")
                    confirm = input("Are you sure you want to delete?(y/n) : ")

                    if confirm == "y" :
                        if os.path.isfile(path):
                            os.remove(path)
                            print("A file with this name successfully deleted")

                        elif os.path.isdir(path):                             
                            shutil.rmtree(path)
                            print("A folder with this name successfully deleted")
                        
                        else:
                            print("unsupported file type")
                            return

                    else:
                        print("Deletion cancelled")
                        
                else:
                    print("A file or folder with this name not exits")
                    return 
             
            except FileNotFoundError :
                print("file or folder not found!!!")
            except PermissionError :
                print("Permission denied! You cann't delete this file or folder!!!")
            except OSError as e :
                print(f"Unable to delete : {e}")


    def rename_file_folder(self):
        old_path = input("Enter existing file/folder path: ").strip()
    
        if not old_path:
            print("Path can't be empty")
            return
    
        try:
            if not os.path.exists(old_path):
                print("File or folder does not exist")
                return
    
            new_name = input("Enter new name: ").strip()
    
            if not new_name:
                print("New name can't be empty")
                return
    
            if new_name in (".", "..") or any(char in new_name for char in '<>:"/\\|?*'):
                print("Invalid file or folder name")
                return
    
            folder_path = os.path.dirname(old_path)
            new_path = os.path.join(folder_path, new_name)
    
            if os.path.exists(new_path):
                print("A file or folder with this name already exists")
                return
    
            confirm = input("Are you sure you want to rename? (y/n): ").lower()
    
            if confirm == "y":
                os.rename(old_path, new_path)
                print("File or folder successfully renamed")
    
            else:
                print("Rename cancelled")
    
        except PermissionError:
            print("Permission denied! You cannot rename this file or folder.")
    
        except FileNotFoundError:
            print("File or folder not found")
    
        except OSError as e:
            print(f"Unable to rename: {e}")
    
        except Exception as e:
            print(f"Something went wrong: {e}")

    
    def copy_file_folder(self):
        old_path = input("Enter existing file/folder path: ").strip()
    
        if not old_path:
            print("Path can't be empty")
            return
    
        try:
            if not os.path.exists(old_path):
                print("File or folder does not exist")
                return
    
            destination = input("Enter destination folder path: ").strip()
    
            if not destination:
                print("Destination path can't be empty")
                return
    
            if not os.path.isdir(destination):
                print("Destination folder does not exist")
                return
    
            new_name = input("Enter new name: ").strip()
    
            if not new_name:
                print("New name can't be empty")
                return
    
            if new_name in (".", "..") or any(char in new_name for char in '<>:"/\\|?*'):
                print("Invalid file or folder name")
                return
    
            new_path = os.path.join(destination, new_name)
    
            if os.path.exists(new_path):
                print("File or folder already exists")
                return
    
            confirm = input("Are you sure you want to copy? (y/n): ").lower()
    
            if confirm == "y":
    
                if os.path.isfile(old_path):
                    shutil.copy2(old_path, new_path)
                    print("File successfully copied")
    
                elif os.path.isdir(old_path):
                    shutil.copytree(old_path, new_path)
                    print("Folder successfully copied")
    
                else:
                    print("Unsupported file type")
    
            else:
                print("Copy cancelled")
    
        except PermissionError:
            print("Permission denied! You cannot copy this file or folder.")
    
        except FileNotFoundError:
            print("File or folder not found")
    
        except FileExistsError:
            print("File or folder already exists")
    
        except OSError as e:
            print(f"Unable to copy: {e}")
    
        except Exception as e:
            print(f"Something went wrong: {e}")
        
    def move_file_folder(self):
        old_path = input("Enter existing file/folder path: ").strip()
    
        if not old_path:
            print("Path can't be empty")
            return
    
        try:
            if not os.path.exists(old_path):
                print("File or folder does not exist")
                return
    
            destination = input("Enter destination folder path: ").strip()
    
            if not destination:
                print("Destination path can't be empty")
                return
    
            if not os.path.isdir(destination):
                print("Destination folder does not exist")
                return
    
            new_name = input("Enter new name: ").strip()
    
            if not new_name:
                print("New name can't be empty")
                return
    
            if new_name in (".", "..") or any(char in new_name for char in '<>:"/\\|?*'):
                print("Invalid file or folder name")
                return
    
            new_path = os.path.join(destination, new_name)
            
            if os.path.isdir(old_path):
                source = os.path.abspath(old_path)
                destination_path = os.path.abspath(new_path)
            
                if os.path.commonpath([source, destination_path]) == source:
                    print("Cannot move a folder inside itself")
                    return
                
            if os.path.exists(new_path):
                print("File or folder already exists")
                return
    
            confirm = input("Are you sure you want to move? (y/n): ").lower()
    
            if confirm == "y":
                shutil.move(old_path, new_path)
                print("File or folder successfully moved")
            else:
                print("Move cancelled")
    
        except PermissionError:
            print("Permission denied! You cannot move this file or folder.")
    
        except FileNotFoundError:
            print("File or folder not found")
    
        except FileExistsError:
            print("File or folder already exists")
    
        except OSError as e:
            print(f"Unable to move: {e}")
    
        except Exception as e:
            print(f"Something went wrong: {e}")


class systeminformationManager:
    def system_information(self):
        print("===========================================")
        print("            System Information")
        print("===========================================")
        print("Operating System : ",platform.system())  
        print("System Name      : ",platform.node()) 
        print("OS Version       : ",platform.version()) 
        print("Processor        : ",platform.processor()) 
        print("Architecture     : ",platform.machine()) 
        print("Python Version   : ",platform.python_version()) 
        print("Python Compiler  : ",platform.python_compiler()) 
        print("Current User     : ",os.getlogin()) 
        print("===========================================\n")     


assistant = Assistant("My Assistant")
print(assistant.name)
assistant.run()