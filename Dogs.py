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
            img.thumbnail((300, 300))
            img = ImageTk.PhotoImage(img)  # обрабатываем картинку
            label.config(image=img)  #  загружаем картинку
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

window.mainloop()
