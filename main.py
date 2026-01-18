import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pygame
import os

class AudioPlayer:
    def __init__(self, root):
        self.root = root
        self.root.title("Аудиоплеер")
        self.root.geometry("500x200")
        self.root.configure(bg='#f8f9fa')
        self.root.minsize(450, 180)
        
        self.center_window()
        
        pygame.mixer.init()
        self.current_file = None
        self.is_playing = False
        self.is_paused = False
        
        self.create_menu()
        self.create_widgets()
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def center_window(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_menu(self):
        menubar = tk.Menu(self.root, bg='#e9ecef', fg='#212529')
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0, bg='white', fg='#212529')
        menubar.add_cascade(label="Файл", menu=file_menu)
        file_menu.add_command(label="Открыть", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.on_closing, accelerator="Ctrl+Q")
        
        help_menu = tk.Menu(menubar, tearoff=0, bg='white', fg='#212529')
        menubar.add_cascade(label="Справка", menu=help_menu)
        help_menu.add_command(label="О программе", command=self.show_about)
        
        self.root.bind('<Control-o>', lambda e: self.open_file())
        self.root.bind('<Control-q>', lambda e: self.on_closing())
    
    def create_widgets(self):
        main_frame = tk.Frame(self.root, bg='#f8f9fa', padx=20, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        status_frame = tk.Frame(main_frame, bg='white', relief=tk.SUNKEN, bd=1)
        status_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.status_label = tk.Label(
            status_frame, 
            text="Файл не выбран",
            bg='white',
            fg='#495057',
            font=('Arial', 10),
            padx=10,
            pady=8,
            anchor='w'
        )
        self.status_label.pack(fill=tk.X)
        
        control_frame = tk.Frame(main_frame, bg='#f8f9fa')
        control_frame.pack(pady=10)
        
        btn_style = {
            'font': ('Arial', 10),
            'width': 12,
            'height': 1,
            'bd': 1,
            'relief': tk.RAISED,
            'cursor': 'hand2'
        }
        
        self.open_btn = tk.Button(
            control_frame,
            text="Открыть",
            command=self.open_file,
            bg='#e9ecef',
            fg='#212529',
            activebackground='#dee2e6',
            **btn_style
        )
        self.open_btn.grid(row=0, column=0, padx=5, pady=3)
        
        self.play_pause_btn = tk.Button(
            control_frame,
            text="Воспроизвести",
            command=self.toggle_play_pause,
            bg='#007bff',
            fg='white',
            activebackground='#0056b3',
            state=tk.DISABLED,
            **btn_style
        )
        self.play_pause_btn.grid(row=0, column=1, padx=5, pady=3)
        
        self.stop_btn = tk.Button(
            control_frame,
            text="Стоп",
            command=self.stop,
            bg='#6c757d',
            fg='white',
            activebackground='#545b62',
            state=tk.DISABLED,
            **btn_style
        )
        self.stop_btn.grid(row=0, column=2, padx=5, pady=3)
        
        volume_frame = tk.Frame(main_frame, bg='#f8f9fa')
        volume_frame.pack(fill=tk.X, pady=15)
        
        volume_label = tk.Label(
            volume_frame,
            text="Громкость:",
            bg='#f8f9fa',
            fg='#495057',
            font=('Arial', 10)
        )
        volume_label.pack(side=tk.LEFT)
        
        self.volume_scale = tk.Scale(
            volume_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            length=200,
            bg='#f8f9fa',
            troughcolor='#adb5bd',
            highlightthickness=0,
            sliderlength=15
        )
        self.volume_scale.set(70)
        self.volume_scale.pack(side=tk.LEFT, padx=(10, 0))
        self.volume_scale.bind("<B1-Motion>", self.change_volume)
        self.volume_scale.bind("<ButtonRelease-1>", self.change_volume)
        
        self.progress_bar = ttk.Progressbar(
            main_frame,
            mode='indeterminate',
            length=300
        )
        
        format_label = tk.Label(
            main_frame,
            text="Поддерживаемые форматы: MP3, WAV",
            bg='#f8f9fa',
            fg='#6c757d',
            font=('Arial', 9)
        )
        format_label.pack(pady=(10, 0))
    
    def open_file(self):
        try:
            filetypes = [
                ("MP3 файлы", "*.mp3"),
                ("WAV файлы", "*.wav"),
                ("Все файлы", "*.*")
            ]
            
            filename = filedialog.askopenfilename(
                title="Выберите аудиофайл",
                filetypes=filetypes
            )
            
            if not filename:
                return
                
            if not filename.lower().endswith(('.mp3', '.wav')):
                messagebox.showerror(
                    "Ошибка",
                    "Поддерживаются только MP3 и WAV файлы.\n\n"
                    "Выберите файл с расширением .mp3 или .wav"
                )
                return
            
            pygame.mixer.music.load(filename)
            self.current_file = filename
            self.is_playing = False
            self.is_paused = False
            
            filename_display = os.path.basename(filename)
            if len(filename_display) > 35:
                filename_display = "..." + filename_display[-32:]
            
            self.status_label.config(text=filename_display)
            self.play_pause_btn.config(state=tk.NORMAL, text="Воспроизвести")
            self.stop_btn.config(state=tk.NORMAL)
            
            self.progress_bar.pack(pady=5)
            self.progress_bar.start(20)
            self.root.after(500, lambda: [self.progress_bar.stop(), self.progress_bar.pack_forget()])
            
        except pygame.error as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить аудиофайл:\n{str(e)}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Неизвестная ошибка:\n{str(e)}")
    
    def toggle_play_pause(self):
        if not self.current_file:
            messagebox.showwarning("Внимание", "Сначала выберите аудиофайл")
            return
        
        try:
            if not self.is_playing:
                pygame.mixer.music.play()
                self.is_playing = True
                self.is_paused = False
                self.play_pause_btn.config(text="Пауза")
                self.progress_bar.pack(pady=5)
                self.progress_bar.start(30)
                
            elif not self.is_paused:
                pygame.mixer.music.pause()
                self.is_paused = True
                self.play_pause_btn.config(text="Продолжить")
                self.progress_bar.stop()
                
            else:
                pygame.mixer.music.unpause()
                self.is_paused = False
                self.play_pause_btn.config(text="Пауза")
                self.progress_bar.start(30)
                
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при управлении воспроизведением:\n{str(e)}")
    
    def stop(self):
        try:
            pygame.mixer.music.stop()
            self.is_playing = False
            self.is_paused = False
            self.play_pause_btn.config(text="Воспроизвести")
            self.progress_bar.stop()
            self.progress_bar.pack_forget()
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при остановке:\n{str(e)}")
    
    def change_volume(self, event=None):
        try:
            volume = self.volume_scale.get() / 100
            pygame.mixer.music.set_volume(volume)
        except:
            pass
    
    def show_about(self):
        about_text = """Аудиоплеер
        
Версия 1.0

Поддерживаемые форматы: MP3, WAV

Разработано для лабораторной работы
по процедурному программированию

© 2024"""
        messagebox.showinfo("О программе", about_text)
    
    def on_closing(self):
        try:
            if self.is_playing:
                pygame.mixer.music.stop()
            pygame.mixer.quit()
        except:
            pass
        self.root.destroy()

def main():
    try:
        root = tk.Tk()
        app = AudioPlayer(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("Критическая ошибка", f"Программа завершилась с ошибкой:\n{str(e)}")

if __name__ == "__main__":
    main()