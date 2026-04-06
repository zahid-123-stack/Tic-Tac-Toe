import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os
import webbrowser
import time

class TicTacToeLauncher:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe - Launcher")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        self.root.config(bg="#f0f0f0")
        
        self.server_process = None
        self.app_process = None
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the launcher interface"""
        # Title
        title_frame = tk.Frame(self.root, bg="#667eea")
        title_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            title_frame,
            text="Tic Tac Toe Launcher",
            font=("Arial", 28, "bold"),
            bg="#667eea",
            fg="white",
            pady=20
        )
        title_label.pack()
        
        # Subtitle
        subtitle_label = tk.Label(
            self.root,
            text="Choose how you want to play:",
            font=("Arial", 12),
            bg="#f0f0f0",
            fg="#333"
        )
        subtitle_label.pack(pady=20)
        
        # Web App Button
        web_btn = tk.Button(
            self.root,
            text="🌐 Web Version\n(Browser-based)",
            font=("Arial", 14, "bold"),
            bg="#667eea",
            fg="white",
            width=25,
            height=3,
            command=self.launch_web,
            activebackground="#764ba2",
            relief=tk.RAISED,
            bd=2
        )
        web_btn.pack(pady=15, padx=20)
        
        # Desktop App Button
        desktop_btn = tk.Button(
            self.root,
            text="🖥️ Desktop App\n(Native GUI)",
            font=("Arial", 14, "bold"),
            bg="#764ba2",
            fg="white",
            width=25,
            height=3,
            command=self.launch_desktop,
            activebackground="#667eea",
            relief=tk.RAISED,
            bd=2
        )
        desktop_btn.pack(pady=15, padx=20)
        
        # Status label
        self.status_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 10),
            bg="#f0f0f0",
            fg="#666",
            wraplength=450
        )
        self.status_label.pack(pady=10)
        
        # Exit button
        exit_btn = tk.Button(
            self.root,
            text="Exit",
            font=("Arial", 10),
            bg="#e74c3c",
            fg="white",
            width=15,
            command=self.exit_app,
            activebackground="#c0392b"
        )
        exit_btn.pack(pady=10)
        
        self.root.protocol("WM_DELETE_WINDOW", self.exit_app)
    
    def launch_web(self):
        """Launch the web version"""
        self.status_label.config(text="Starting web server...", fg="#667eea")
        self.root.update()
        
        try:
            # Change to app directory
            app_dir = os.path.dirname(os.path.abspath(__file__))
            
            # Start the HTTP server
            self.server_process = subprocess.Popen(
                [sys.executable, "-m", "http.server", "8000"],
                cwd=app_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            # Wait a moment for server to start
            time.sleep(1)
            
            # Open browser
            webbrowser.open("http://localhost:8000")
            
            self.status_label.config(
                text="✓ Web server started! Browser should open automatically.\nServer running at http://localhost:8000",
                fg="#27ae60"
            )
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start web server:\n{str(e)}")
            self.status_label.config(text="Failed to start web server", fg="#e74c3c")
    
    def launch_desktop(self):
        """Launch the desktop app"""
        self.status_label.config(text="Launching desktop app...", fg="#764ba2")
        self.root.update()
        
        try:
            app_dir = os.path.dirname(os.path.abspath(__file__))
            app_path = os.path.join(app_dir, "app.py")
            
            self.app_process = subprocess.Popen(
                [sys.executable, app_path],
                cwd=app_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            self.status_label.config(
                text="✓ Desktop app launched!",
                fg="#27ae60"
            )
        except Exception as e:
            messagebox.showerror("Error", f"Failed to launch desktop app:\n{str(e)}")
            self.status_label.config(text="Failed to launch desktop app", fg="#e74c3c")
    
    def exit_app(self):
        """Exit the launcher and cleanup"""
        # Stop server if running
        if self.server_process:
            try:
                self.server_process.terminate()
                self.server_process.wait(timeout=2)
            except:
                self.server_process.kill()
        
        # Close desktop app if running
        if self.app_process:
            try:
                self.app_process.terminate()
                self.app_process.wait(timeout=2)
            except:
                self.app_process.kill()
        
        self.root.destroy()

def main():
    root = tk.Tk()
    launcher = TicTacToeLauncher(root)
    root.mainloop()

if __name__ == "__main__":
    main()
