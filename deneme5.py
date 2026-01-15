import tkinter as tk
from tkinter import font as tkfont
import pyodbc
import tkinter.messagebox

def create_connection():
    server = 'localhost'
    database = 'FilmDefteri'
    username = 'SA'
    password = 'DeryaBeyda123'
    driver = '{ODBC Driver 17 for SQL Server}'
    
    connection_string = f'DRIVER={driver};SERVER={server};DATABASE={database};UID={username};PWD={password}'
    conn = pyodbc.connect(connection_string)
    return conn

def dizi_ekle(dizi_adi):
    try:
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Diziler (DiziAdi) VALUES (?)", dizi_adi)
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print("Hata:", e)
        return False

def dizi_listele():
    try:
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT DiziAdi FROM Diziler")
        rows = cursor.fetchall()
        conn.close()
        return [row[0] for row in rows]
    except Exception as e:
        print("Hata:", e)
        return []

def film_ekle(film_adi):
    try:
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Filmler (FilmAdi) VALUES (?)", film_adi)
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print("Hata:", e)
        return False

def film_listele():
    try:
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT FilmAdi FROM Filmler")
        rows = cursor.fetchall()
        conn.close()
        return [row[0] for row in rows]
    except Exception as e:
        print("Hata:", e)
        return []

def geri_don(pencere, ana_pencere):
    pencere.destroy()
    ana_pencere.deiconify()

def Dizilerim(ana_pencere):
    ana_pencere.withdraw()
    diziler_penceresi = tk.Toplevel(ana_pencere)
    diziler_penceresi.title("Dizi Defterim")
    diziler_penceresi.geometry("340x580")
    diziler_penceresi.configure(bg='black')

    label_dizi = tk.Label(diziler_penceresi, text="Dizilerim", fg='white', bg='black')
    label_dizi.pack(pady=(80, 50))

    def dizi_listesi_goster():
        liste_penceresi = tk.Toplevel(diziler_penceresi)
        liste_penceresi.title("Dizi Listem")
        liste_penceresi.geometry("300x400")
        liste_penceresi.configure(bg='black')
        
        diziler = dizi_listele()
        if diziler:
            for dizi in diziler:
                tk.Label(liste_penceresi, text=dizi, fg='white', bg='black').pack()
        else:
            tk.Label(liste_penceresi, text="Henüz dizi eklenmedi", fg='white', bg='black').pack()

    def dizi_ekle_penceresi():
        ekle_penceresi = tk.Toplevel(diziler_penceresi)
        ekle_penceresi.title("Dizi Ekle")
        ekle_penceresi.geometry("300x200")
        ekle_penceresi.configure(bg='black')
        
        tk.Label(ekle_penceresi, text="Dizi Adı:", fg='white', bg='black').pack(pady=10)
        dizi_adi_entry = tk.Entry(ekle_penceresi)
        dizi_adi_entry.pack(pady=10)
        
        def kaydet():
            if dizi_ekle(dizi_adi_entry.get()):
                tk.messagebox.showinfo("Başarılı", "Dizi başarıyla eklendi!")
            else:
                tk.messagebox.showerror("Hata", "Dizi eklenirken bir hata oluştu")
            ekle_penceresi.destroy()
        
        tk.Button(ekle_penceresi, text="Kaydet", command=kaydet).pack(pady=20)

    button_list = tk.Button(diziler_penceresi, text="Dizi Listem", width=20, command=dizi_listesi_goster)
    button_list.pack(pady=10)

    button_add = tk.Button(diziler_penceresi, text="Dizi Ekle", width=20, command=dizi_ekle_penceresi)
    button_add.pack(pady=10)

    button_back = tk.Button(diziler_penceresi, text="Geri", relief='flat', command=lambda: geri_don(diziler_penceresi, ana_pencere))
    button_back.pack(side='bottom', pady=20)

def Filmlerim(ana_pencere):
    ana_pencere.withdraw()
    filmler_penceresi = tk.Toplevel(ana_pencere)
    filmler_penceresi.title("Film Defterim")
    filmler_penceresi.geometry("340x580")
    filmler_penceresi.configure(bg='black')

    label = tk.Label(filmler_penceresi, text="Filmlerim", fg='white', bg='black')
    label.pack(pady=(80, 50))

    def film_listesi_goster():
        liste_penceresi = tk.Toplevel(filmler_penceresi)
        liste_penceresi.title("Film Listem")
        liste_penceresi.geometry("300x400")
        liste_penceresi.configure(bg='black')
        
        filmler = film_listele()
        if filmler:
            for film in filmler:
                tk.Label(liste_penceresi, text=film, fg='white', bg='black').pack()
        else:
            tk.Label(liste_penceresi, text="Henüz film eklenmedi", fg='white', bg='black').pack()

    def film_ekle_penceresi():
        ekle_penceresi = tk.Toplevel(filmler_penceresi)
        ekle_penceresi.title("Film Ekle")
        ekle_penceresi.geometry("300x200")
        ekle_penceresi.configure(bg='black')
        
        tk.Label(ekle_penceresi, text="Film Adı:", fg='white', bg='black').pack(pady=10)
        film_adi_entry = tk.Entry(ekle_penceresi)
        film_adi_entry.pack(pady=10)
        
        def kaydet():
            if film_ekle(film_adi_entry.get()):
                tk.messagebox.showinfo("Başarılı", "Film başarıyla eklendi!")
            else:
                tk.messagebox.showerror("Hata", "Film eklenirken bir hata oluştu")
            ekle_penceresi.destroy()
        
        tk.Button(ekle_penceresi, text="Kaydet", command=kaydet).pack(pady=20)

    button_list = tk.Button(filmler_penceresi, text="Film Listem", width=20, command=film_listesi_goster)
    button_list.pack(pady=10)

    button_add = tk.Button(filmler_penceresi, text="Film Ekle", width=20, command=film_ekle_penceresi)
    button_add.pack(pady=10)
    
    button_back = tk.Button(filmler_penceresi, text="Geri", relief='flat', command=lambda: geri_don(filmler_penceresi, ana_pencere))
    button_back.pack(side='bottom', pady=20)

root = tk.Tk()
root.title("Film Defterim")
root.geometry("340x580")
root.configure(bg='black')

title_font = tkfont.Font(family="Georgia", size=32, weight="bold", slant="italic")
button_font = ("Helvetica", 14)

label_main = tk.Label(root, text="FİLM DEFTERİM", font=title_font, bg='black', fg='white')
label_main.pack(pady=(80, 50)) 

button_go = tk.Button(root, text="Filmlerim", font=button_font, 
                        command=lambda: Filmlerim(root), bg='white', fg='black', width=20)
button_go.pack(pady=10)

button_go1 = tk.Button(root, text="Dizilerim", font=button_font, 
                         command=lambda: Dizilerim(root), bg='white', fg='black', width=20)
button_go1.pack(pady=10)

root.mainloop()

#BU KODLARLA ÇALIŞTIR

# cd ~/Desktop/PYTHON
# source .venv/bin/activate  
# python deneme5.py



