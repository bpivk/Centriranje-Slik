#!/usr/bin/env python3
"""
Program za ujemanje pozicije slik - Samostojna GUI aplikacija

Ta skripta zagotavlja grafični vmesnik za spremembo velikosti in pozicioniranje slike,
da se ujema s pozicijo objekta na referenčni sliki.

Avtor: Blaž Pivk
Verzija: 1.1
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
from pathlib import Path
from PIL import Image
import numpy as np

# Poskusi uvoziti podporo za AVIF
try:
    import pillow_avif
    AVIF_SUPPORT = True
except ImportError:
    AVIF_SUPPORT = False


class ImagePositionMatcherGUI:
    """Glavna GUI aplikacija za ujemanje pozicij slik."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Program za ujemanje pozicije slik")
        self.root.geometry("850x650")
        self.root.resizable(True, True)
        
        # Nastavi minimalno velikost okna
        self.root.minsize(700, 500)
        
        # Spremenljivke
        self.reference_path = tk.StringVar()
        self.input_files = []  # Seznam izbranih datotek
        self.input_path = tk.StringVar()  # Za prikaz
        self.output_path = tk.StringVar()
        self.processing = False
        
        # Nastavi stil
        self.setup_style()
        
        # Nastavi uporabniški vmesnik
        self.setup_ui()
        
        # Centriraj okno na zaslonu
        self.center_window()
        
    def setup_style(self):
        """Konfiguriraj ttk stile za boljši videz."""
        style = ttk.Style()
        
        # Poskusi uporabiti sodobno temo, če je na voljo
        available_themes = style.theme_names()
        if 'clam' in available_themes:
            style.theme_use('clam')
        elif 'alt' in available_themes:
            style.theme_use('alt')
        
        # Konfiguriraj prilagojene stile
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        style.configure('Bold.TLabel', font=('Arial', 10, 'bold'))
        style.configure('Process.TButton', font=('Arial', 11, 'bold'))
        
    def center_window(self):
        """Centriraj okno na zaslonu."""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def setup_ui(self):
        """Nastavi uporabniški vmesnik."""
        # Glavni kontejner s podlogo
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Konfiguriraj uteži mreže za odziven videz
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Naslovni del
        title_frame = ttk.Frame(main_frame)
        title_frame.grid(row=0, column=0, columnspan=3, pady=(0, 20), sticky=(tk.W, tk.E))
        
        title = ttk.Label(title_frame, text="Program za ujemanje pozicije slik", 
                         style='Title.TLabel')
        title.pack()
        
        #subtitle = ttk.Label(title_frame, 
        #                   text="Prilagodi velikost in pozicijo slik za ujemanje referenčne slike",
        #                   font=('Arial', 9))
        #subtitle.pack()
        
        # Del za izbiro datotek
        current_row = 1
        
        # Referenčna slika
        ttk.Label(main_frame, text="Referenčna slika:", 
                 style='Bold.TLabel').grid(row=current_row, column=0, sticky=tk.W, pady=(5, 2))
        
        ttk.Label(main_frame, text="(Slika s pravilno velikostjo in pozicijo objekta)", 
                 font=('Arial', 8, 'italic'), foreground='black').grid(row=current_row, column=1, sticky=tk.W, pady=(5, 2))
        
        ref_frame = ttk.Frame(main_frame)
        ref_frame.grid(row=current_row+1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        ref_frame.columnconfigure(0, weight=1)
        
        ttk.Entry(ref_frame, textvariable=self.reference_path, 
                 state='readonly').grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        ttk.Button(ref_frame, text="Prebrskaj...", 
                  command=self.browse_reference).grid(row=0, column=1)
        
        current_row += 2
        
        # Vhodna slika
        ttk.Label(main_frame, text="Vhodna slika:", 
                 style='Bold.TLabel').grid(row=current_row, column=0, sticky=tk.W, pady=(5, 2))
        
        ttk.Label(main_frame, text="(Slika(e), ki jo želite prilagoditi - več datotek)", 
                 font=('Arial', 8, 'italic'), foreground='black').grid(row=current_row, column=1, sticky=tk.W, pady=(5, 2))
        
        input_frame = ttk.Frame(main_frame)
        input_frame.grid(row=current_row+1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        input_frame.columnconfigure(0, weight=1)
        
        ttk.Entry(input_frame, textvariable=self.input_path, 
                 state='readonly').grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        ttk.Button(input_frame, text="Prebrskaj...", 
                  command=self.browse_input).grid(row=0, column=1)
        
        current_row += 2
        
        # Izhodna slika
        ttk.Label(main_frame, text="Izhodna mapa:", 
                 style='Bold.TLabel').grid(row=current_row, column=0, sticky=tk.W, pady=(5, 2))
        
        ttk.Label(main_frame, text="(Mapa, kjer bodo shranjeni rezultati)", 
                 font=('Arial', 8, 'italic'), foreground='black').grid(row=current_row, column=1, sticky=tk.W, pady=(5, 2))
        
        output_frame = ttk.Frame(main_frame)
        output_frame.grid(row=current_row+1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        output_frame.columnconfigure(0, weight=1)
        
        ttk.Entry(output_frame, textvariable=self.output_path, 
                 state='readonly').grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        ttk.Button(output_frame, text="Izberi mapo...", 
                  command=self.browse_output).grid(row=0, column=1)
        
        current_row += 2
        
        # Gumb za obdelavo
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=current_row, column=0, columnspan=3, pady=20)
        
        self.process_btn = ttk.Button(button_frame, text="Obdelaj slike", 
                                     command=self.process_images,
                                     style='Process.TButton',
                                     width=20)
        self.process_btn.pack()
        
        current_row += 1
        
        # Vrstica napredka
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate', length=400)
        self.progress.grid(row=current_row, column=0, columnspan=3, 
                         sticky=(tk.W, tk.E), pady=(0, 10))
        
        current_row += 1
        
        # Dnevnik
        log_label = ttk.Label(main_frame, text="Dnevnik:", style='Bold.TLabel')
        log_label.grid(row=current_row, column=0, sticky=tk.W, pady=(5, 5))
        
        current_row += 1
        
        # Okvir dnevnika z besedilom in drsnim trakom
        log_frame = ttk.Frame(main_frame)
        log_frame.grid(row=current_row, column=0, columnspan=3, 
                      sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 5))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        main_frame.rowconfigure(current_row, weight=1)
        
        # Besedilni gradnik z drsnim trakom za dnevnik
        self.log_text = tk.Text(log_frame, height=12, wrap=tk.WORD, 
                               state='disabled', bg='#f5f5f5', 
                               font=('Courier', 9))
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, 
                                 command=self.log_text.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        current_row += 1
        
        # Noga avtorskih pravic
        copyright_frame = ttk.Frame(main_frame)
        copyright_frame.grid(row=current_row, column=0, columnspan=3, pady=(10, 0))
        
        copyright_label = ttk.Label(copyright_frame, 
                                   text="© 2026 Blaž Pivk. Vse pravice pridržane.",
                                   font=('Arial', 8))
        copyright_label.pack()
        
        # Začetno sporočilo dnevnika
        self.log("╔════════════════════════════════════════════════════════╗")
        self.log("║   Program za ujemanje pozicije slik v1.1               ║")
        self.log("╚════════════════════════════════════════════════════════╝")
        self.log("")
        self.log("Pripravljeno! Prosim, izberite referenčno in vhodno sliko za začetek.")
        self.log("")
        
        if not AVIF_SUPPORT:
            self.log("⚠ OPOZORILO: Podpora za format AVIF ni zaznana")
            self.log("  Če morate obdelati AVIF slike:")
            self.log("  → Namestite: pip install pillow-avif-plugin")
            self.log("  → Ali pretvorite AVIF v PNG/WebP/JPEG")
            self.log("")
        
    def log(self, message):
        """Dodaj sporočilo v besedilno območje dnevnika."""
        self.log_text.configure(state='normal')
        self.log_text.insert(tk.END, message + '\n')
        self.log_text.see(tk.END)
        self.log_text.configure(state='disabled')
        self.root.update_idletasks()
        
    def browse_reference(self):
        """Prebrskaj za datoteko referenčne slike."""
        filename = filedialog.askopenfilename(
            title="Izberite referenčno sliko",
            filetypes=[
                ("Slikovne datoteke", "*.webp *.png *.jpg *.jpeg *.avif *.bmp *.tiff"),
                ("WebP datoteke", "*.webp"),
                ("PNG datoteke", "*.png"),
                ("JPEG datoteke", "*.jpg *.jpeg"),
                ("AVIF datoteke", "*.avif"),
                ("Vse datoteke", "*.*")
            ]
        )
        if filename:
            self.reference_path.set(filename)
            self.log(f"✓ Referenca: {Path(filename).name}")
            # Samodejno predlagaj izhodno pot, če je vnos že izbran
            if self.input_files and not self.output_path.get():
                self.suggest_output_path()
    
    def browse_input(self):
        """Prebrskaj za datoteke vhodnih slik (več izbir)."""
        filenames = filedialog.askopenfilenames(
            title="Izberite vhodne slike za preoblikovanje (lahko več)",
            filetypes=[
                ("Slikovne datoteke", "*.webp *.png *.jpg *.jpeg *.avif *.bmp *.tiff"),
                ("WebP datoteke", "*.webp"),
                ("PNG datoteke", "*.png"),
                ("JPEG datoteke", "*.jpg *.jpeg"),
                ("AVIF datoteke", "*.avif"),
                ("Vse datoteke", "*.*")
            ]
        )
        if filenames:
            self.input_files = list(filenames)
            if len(filenames) == 1:
                self.input_path.set(Path(filenames[0]).name)
                self.log(f"✓ Vnos: {Path(filenames[0]).name}")
            else:
                self.input_path.set(f"{len(filenames)} izbranih datotek")
                self.log(f"✓ Vnos: {len(filenames)} datotek izbranih")
                for f in filenames:
                    self.log(f"  - {Path(f).name}")
            
            # Samodejno predlagaj izhodno mapo
            if not self.output_path.get():
                self.suggest_output_path()
    
    def browse_output(self):
        """Prebrskaj za izhodno mapo."""
        foldername = filedialog.askdirectory(
            title="Izberite izhodno mapo za shranjene slike"
        )
        if foldername:
            self.output_path.set(foldername)
            self.log(f"✓ Izhodna mapa: {Path(foldername).name}")
    
    def suggest_output_path(self):
        """Samodejno predlagaj izhodno mapo na podlagi prvih vhodnih slik."""
        if self.input_files:
            # Uporabi mapo prve datoteke
            input_file = Path(self.input_files[0])
            self.output_path.set(str(input_file.parent))
    
    def validate_inputs(self):
        """Preveri, ali so vsi potrebni vnosi zagotovljeni."""
        if not self.reference_path.get():
            messagebox.showerror("Manjka referenca", 
                               "Prosim, izberite referenčno sliko.")
            return False
        
        if not self.input_files:
            messagebox.showerror("Manjka vnos", 
                               "Prosim, izberite vsaj eno vhodno sliko.")
            return False
        
        if not self.output_path.get():
            messagebox.showerror("Manjka izhod", 
                               "Prosim, določite izhodno mapo.")
            return False
        
        # Preveri, ali datoteke obstajajo
        if not Path(self.reference_path.get()).exists():
            messagebox.showerror("Datoteka ni najdena", 
                               "Datoteka referenčne slike ne obstaja.")
            return False
        
        for input_file in self.input_files:
            if not Path(input_file).exists():
                messagebox.showerror("Datoteka ni najdena", 
                                   f"Vhodna datoteka ne obstaja:\n{Path(input_file).name}")
                return False
        
        # Preveri, ali izhodna mapa obstaja
        if not Path(self.output_path.get()).is_dir():
            messagebox.showerror("Mapa ni najdena", 
                               "Izhodna mapa ne obstaja.")
            return False
        
        return True
    
    def process_images(self):
        """Obdelaj slike v ločeni niti."""
        if not self.validate_inputs():
            return
        
        if self.processing:
            messagebox.showwarning("Že obdeluje", 
                                 "Prosim, počakajte, da se trenutna operacija zaključi.")
            return
        
        # Začni obdelavo v ločeni niti
        thread = threading.Thread(target=self.process_thread, daemon=True)
        thread.start()
    
    def process_thread(self):
        """Dejanska logika obdelave, ki se izvaja v ločeni niti."""
        try:
            self.processing = True
            self.process_btn.configure(state='disabled')
            self.progress.start(10)
            
            self.log("")
            self.log("═" * 60)
            self.log(f"Začenjam obdelavo {len(self.input_files)} slik...")
            self.log("═" * 60)
            
            reference_path = self.reference_path.get()
            output_folder = Path(self.output_path.get())
            
            # Dobi končnico iz reference
            ref_ext = Path(reference_path).suffix
            
            successful = 0
            failed = 0
            
            # Obdelaj vsako datoteko
            for idx, input_file in enumerate(self.input_files, 1):
                self.log("")
                self.log(f"[{idx}/{len(self.input_files)}] Obdelujem: {Path(input_file).name}")
                
                try:
                    # Ustvari izhodno ime datoteke
                    input_filename = Path(input_file)
                    output_filename = output_folder / f"{input_filename.stem}_ujeto{ref_ext}"
                    
                    # Obdelaj sliko
                    self.match_image_position(
                        reference_path,
                        input_file,
                        str(output_filename)
                    )
                    
                    successful += 1
                    self.log(f"✓ Uspešno shranjeno: {output_filename.name}")
                    
                except Exception as e:
                    failed += 1
                    self.log(f"✗ Napaka pri {Path(input_file).name}: {str(e)}")
            
            self.log("")
            self.log("═" * 60)
            self.log(f"✓ Obdelava zaključena!")
            self.log(f"  Uspešno: {successful}")
            if failed > 0:
                self.log(f"  Neuspešno: {failed}")
            self.log("═" * 60)
            self.log("")
            
            self.progress.stop()
            self.process_btn.configure(state='normal')
            self.processing = False
            
            # Prikaži sporočilo o uspehu
            if failed == 0:
                msg = f"Vse slike uspešno obdelane!\n\n{successful} datotek shranjenih v:\n{output_folder}"
            else:
                msg = f"Obdelava zaključena z napakami.\n\nUspešno: {successful}\nNeuspešno: {failed}\n\nShranjeno v:\n{output_folder}"
            
            self.root.after(0, lambda: messagebox.showinfo("Zaključeno", msg))
            
        except Exception as e:
            error_msg = str(e)
            self.log("")
            self.log("✗ KRITIČNA NAPAKA: " + error_msg)
            self.log("")
            
            self.progress.stop()
            self.process_btn.configure(state='normal')
            self.processing = False
            
            # Prikaži sporočilo o napaki
            self.root.after(0, lambda: messagebox.showerror(
                "Napaka pri obdelavi", 
                f"Prišlo je do kritične napake:\n\n{error_msg}"
            ))
    
    def find_object_bounds(self, image_path, threshold=250):
        """Najdi meje ne-belega objekta na sliki."""
        self.log(f"→ Analiziram: {Path(image_path).name}")
        
        # Preveri za AVIF datoteke brez podpore
        if image_path.lower().endswith('.avif') and not AVIF_SUPPORT:
            raise ValueError(
                "Format AVIF ni podprt.\n\n"
                "Prosim, namestite: pip install pillow-avif-plugin\n"
                "Ali pretvorite AVIF sliko v PNG/WebP/JPEG."
            )
        
        try:
            img = Image.open(image_path)
        except Exception as e:
            raise ValueError(f"Ne morem odpreti slikovne datoteke:\n{str(e)}")
        
        # Pretvori v RGB, če je potrebno
        if img.mode == 'RGBA':
            background = Image.new('RGB', img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[3])
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        
        arr = np.array(img)
        
        # Najdi piksle, ki niso beli
        mask = ~((arr[:,:,0] > threshold) & 
                 (arr[:,:,1] > threshold) & 
                 (arr[:,:,2] > threshold))
        
        # Najdi meje
        rows = np.any(mask, axis=1)
        cols = np.any(mask, axis=0)
        
        if not rows.any() or not cols.any():
            raise ValueError(
                f"Objekta ni bilo mogoče zaznati v {Path(image_path).name}\n\n"
                f"Slika se zdi popolnoma bela."
            )
        
        rmin, rmax = np.where(rows)[0][[0, -1]]
        cmin, cmax = np.where(cols)[0][[0, -1]]
        
        width = cmax - cmin + 1
        height = rmax - rmin + 1
        
        self.log(f"  • Meje objekta: ({cmin}, {rmin}) do ({cmax}, {rmax})")
        self.log(f"  • Velikost objekta: {width} x {height} pikslov")
        
        return cmin, rmin, cmax, rmax, width, height
    
    def match_image_position(self, reference_path, input_path, output_path):
        """Spremeni velikost in ponovno pozicioniraj vhodno sliko, da se objekt ujema z referenčno pozicijo in velikostjo objekta."""
        
        # Korak 1: Analiziraj referenčno sliko
        self.log("")
        self.log("Korak 1: Analiziram referenčno sliko...")
        ref_img = Image.open(reference_path)
        canvas_width, canvas_height = ref_img.size
        self.log(f"  • Referenčno platno: {canvas_width} x {canvas_height} pikslov")
        
        ref_x_min, ref_y_min, ref_x_max, ref_y_max, ref_width, ref_height = \
            self.find_object_bounds(reference_path, 250)
        ref_center_x = (ref_x_min + ref_x_max) / 2
        ref_center_y = (ref_y_min + ref_y_max) / 2
        self.log(f"  • Velikost objekta: {ref_width} x {ref_height} pikslov")
        self.log(f"  • Center objekta: ({ref_center_x:.1f}, {ref_center_y:.1f})")
        
        # Korak 2: Naloži in analiziraj vhodno sliko
        self.log("")
        self.log("Korak 2: Nalagam vhodno sliko...")
        
        if input_path.lower().endswith('.avif') and not AVIF_SUPPORT:
            raise ValueError(
                "Format AVIF ni podprt.\n\n"
                "Prosim, namestite: pip install pillow-avif-plugin"
            )
        
        try:
            input_img = Image.open(input_path)
        except Exception as e:
            raise ValueError(f"Ne morem odpreti vhodne slike:\n{str(e)}")
        
        input_width, input_height = input_img.size
        self.log(f"  • Vhodno platno: {input_width} x {input_height} pikslov")
        
        # Pretvori RGBA v RGB z belim ozadjem
        if input_img.mode == 'RGBA':
            self.log("  • Pretvarjam RGBA v RGB z belim ozadjem")
            background = Image.new('RGB', input_img.size, (255, 255, 255))
            background.paste(input_img, (0, 0), mask=input_img.split()[3])
            input_img = background
        elif input_img.mode != 'RGB':
            input_img = input_img.convert('RGB')
        
        inp_x_min, inp_y_min, inp_x_max, inp_y_max, inp_width, inp_height = \
            self.find_object_bounds(input_path, 250)
        inp_center_x = (inp_x_min + inp_x_max) / 2
        inp_center_y = (inp_y_min + inp_y_max) / 2
        self.log(f"  • Velikost objekta: {inp_width} x {inp_height} pikslov")
        self.log(f"  • Center objekta: ({inp_center_x:.1f}, {inp_center_y:.1f})")
        
        # Korak 3: Izračunaj faktor povečave
        self.log("")
        self.log("Korak 3: Izračunavam transformacijo...")
        
        # Povečaj na podlagi višine za ujemanje velikosti objekta
        scale_factor = ref_height / inp_height
        self.log(f"  • Faktor povečave: {scale_factor:.4f}")
        
        # Izračunaj novo velikost platna po povečavi
        new_canvas_width = int(input_width * scale_factor)
        new_canvas_height = int(input_height * scale_factor)
        self.log(f"  • Povečano platno bo: {new_canvas_width} x {new_canvas_height}")
        
        # Korak 4: Spremeni velikost celotne vhodne slike
        self.log("")
        self.log("Korak 4: Spreminjam velikost vhodne slike...")
        scaled_img = input_img.resize((new_canvas_width, new_canvas_height), Image.Resampling.LANCZOS)
        self.log(f"  • Spremenjeno na: {new_canvas_width} x {new_canvas_height}")
        
        # Korak 5: Izračunaj, kje je objekt sedaj na povečani sliki
        scaled_watch_center_x = inp_center_x * scale_factor
        scaled_watch_center_y = inp_center_y * scale_factor
        self.log(f"  • Center povečanega objekta: ({scaled_watch_center_x:.1f}, {scaled_watch_center_y:.1f})")
        
        # Korak 6: Ustvari izhodno platno in pozicioniraj povečano sliko
        self.log("")
        self.log("Korak 5: Ustvarjam izhod in pozicioniram...")
        output_canvas = Image.new('RGB', (canvas_width, canvas_height), (255, 255, 255))
        
        # Izračunaj odmik za postavitev povečane slike, da se centri objektov poravnajo
        offset_x = int(ref_center_x - scaled_watch_center_x)
        offset_y = int(ref_center_y - scaled_watch_center_y)
        self.log(f"  • Odmik pozicioniranja: ({offset_x}, {offset_y})")
        
        # Prilepi povečano sliko na izhodno platno
        output_canvas.paste(scaled_img, (offset_x, offset_y))
        self.log("  • Slika pozicionirana")
        
        # Korak 7: Shrani izhod
        self.log("")
        self.log("Korak 6: Shranjujem izhod...")
        self.log(f"  • Izhodna datoteka: {Path(output_path).name}")
        self.log(f"  • Kakovost: 100")
        
        output_format = output_path.split('.')[-1].upper()
        
        if output_format == 'WEBP':
            output_canvas.save(output_path, 'WEBP', quality=100)
        elif output_format in ['JPG', 'JPEG']:
            output_canvas.save(output_path, 'JPEG', quality=100)
        else:
            output_canvas.save(output_path)
        
        output_size = Path(output_path).stat().st_size / 1024  # KB
        self.log(f"  • Velikost datoteke: {output_size:.1f} KB")
        self.log("  • Shranjevanje zaključeno")


def main():
    """Glavna vstopna točka za aplikacijo."""
    root = tk.Tk()
    app = ImagePositionMatcherGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
