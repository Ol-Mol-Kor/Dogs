import requests
from tkinter import *
from tkinter import messagebox as mb
from tkinter import ttk
from PIL import Image, ImageTk
from io import BytesIO


def get_random_dog_image():
    try:
        response = requests.get('https://dog.ceo/api/breeds/image/random')
        response.raise_for_status()
        data = response.json()  # обрабатываем json
        # print(data)
        # print(data['status'])
        # print(data['message'])
        return data['message']  #  получаем ссылку на изображение с сайта
    except Exception as e:
        messagebox.showerror("Ошибка", f"Ошибка при запросе к API: {e}")
        return None


def show_image():  # функция загрузки изображения в метку
    image_url = get_random_dog_image()  # получаем ссылку на картинку через функцию выше
    if image_url:  # если ссылка не пустая, то True
        try:
            response = requests.get(image_url, stream=True)  # ответ = запросу
            response.raise_for_status()  # получаем статус ответа
            img_data = BytesIO(response.content)  # загружаем запрос
            img = Image.open(img_data)  # получаем картинки под размер 300-300
            img_size = (int(width_spinbox.get()), int(height_spinbox.get()))
            img.thumbnail(img_size)
            # img.thumbnail((300, 300))
            img = ImageTk.PhotoImage(img)  # обрабатываем картинку
            # new_window = Toplevel(window)  # новое окно
            # new_window.title("Случайное изображение пёсика")
            tab = ttk.Frame(notebook)
            notebook.add(tab, text=f'Изображение №{notebook.index('end') + 1}')  # чтобы у картинок был № с 1
            label = ttk.Label(tab, image=img)
            # label = ttk.Label(new_window, image=img)
            label.pack(padx=10, pady=10)
            # label.config(image=img)  #  загружаем картинку
            label.image = img

        except requests.RequestException as e:
            mb.showerror("Ошибка", f"Не удалось загрузить изображение: {e}")
    progress.stop()  # Останавливаем прогрессбар после загрузки картинки

def prog():
    progress['value'] = 0  # Ставим прогрессбар в начальное положение
    progress.start(30)  # Запускаем прогрессбар и увеличиваем значение от 0 до 100 за 3 секунды
    window.after(3000, show_image)  # когда прогрессбар вырастет, он запустит функцию выше


window = Tk()
window.title("Картинки с собачками")
window.geometry("360x420")

label = ttk.Label()
label.pack(padx=10, pady=10)

button = ttk.Button(text="Загрузить изображение", command=prog)
button.pack(padx=10, pady=10)

progress = ttk.Progressbar(mode='determinate', length=300)  # Используем ttk.Progressbar для индикации загрузки
progress.pack(padx=10, pady=10)

# Ширина спинбокса
width_label = ttk.Label(text="Ширина:")
width_label.pack(side='left', padx=(10, 0))
width_spinbox = ttk.Spinbox(from_=200, to=500, increment=50, width=5)
width_spinbox.pack(side='left', padx=(0, 10))
width_spinbox.set(300)  # чтобы по умолчанию стоял размер 300 и его можно было менять

# Высота
height_label = ttk.Label(text="Высота:")
height_label.pack(side='left', padx=(10, 0))
height_spinbox = ttk.Spinbox(from_=200, to=500, increment=50, width=5)
height_spinbox.pack(side='left', padx=(0, 10))
height_spinbox(300)

top_level_window = Toplevel(window)  # Создаем окно для Notebook  с закладками
top_level_window.title("Изображения собачек")

notebook = ttk.Notebook(top_level_window)
notebook.pack(expand=True, fill='both', pady=10, padx=10)

window.mainloop()
