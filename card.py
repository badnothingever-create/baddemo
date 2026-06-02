import models
import tkinter
from PIL import Image, ImageTk
from tkinter import ttk, messagebox, filedialog

class merch_card(ttk.Frame):
    def __init__(self, id, category, name, description, manufacturer, supplier, price, unit_of_measurement, quantity_in_stock, discount, image_path, master=None, current_user=None, *args, **kwargs):
        super().__init__(master, *args, **kwargs)

        #базовый элемент карточки товара
        bg = "#2E8B57" if (discount or 0) > 15 else "#7FFF00"
        canv = tkinter.Canvas(self, bg=bg, width=780, height=153)
        id = id

        image_frame = ttk.Frame(canv)
        imagecan = tkinter.Canvas(image_frame)
        imagecan.pack(expand="True", fill="both")

        self.img_tk = None
        if image_path and isinstance(image_path, str) and image_path.strip():
            from PIL import ImageTk, Image
            pil_img = Image.open(image_path)
            pil_img.thumbnail((128, 145), Image.Resampling.LANCZOS)
            self.img_tk = ImageTk.PhotoImage(pil_img)
            imagecan.create_image(64, 72, image=self.img_tk, anchor="center")
        else:
            from PIL import ImageTk, Image
            pil_img = Image.open("./import/picture.png")
            pil_img.thumbnail((128,45), Image.Resampling.LANCZOS)
            self.img_tk = ImageTk.PhotoImage(pil_img)
            imagecan.create_image(64, 72, image=self.img_tk, anchor="center")

        #фрейм с информацией о товаре
        data_frame = ttk.Frame(canv, borderwidth=1, relief="solid")
        category_lb = ttk.Label(data_frame, text=f"{category} | {name}")
        descripion_lb = ttk.Label(data_frame, text=f"Описание: {description}")
        manufacturer_lb = ttk.Label(data_frame, text=f"Производитель: {manufacturer}")
        supplier_lb = ttk.Label(data_frame, text=f"Поставщик: {supplier}")
        price_lb = ttk.Label(data_frame, text=f"Цена: {price}")
        unit_of_measurement_lb = ttk.Label(data_frame, text=f"Ед. измерения: {unit_of_measurement}")
        quantity_in_stock_lb = ttk.Label(data_frame, text=f"Количество на складе: {quantity_in_stock}")
        category_lb.pack(anchor="nw")
        descripion_lb.pack(anchor="nw")
        manufacturer_lb.pack(anchor="nw")
        supplier_lb.pack(anchor="nw")
        if discount > 0:
            final_price = round(price * (100-discount) / 100, 2)
            price_frame = ttk.Frame(data_frame)
            original_price = tkinter.Label(price_frame, text=f"{price}", fg="red", font=("TkDefaultFont", 10, "overstrike"))
            original_price.pack(side="left")
            final_lb = tkinter.Label(price_frame, text=f"{final_price}")
            final_lb.pack(side="left")
            price_frame.pack(anchor="nw")
        else:
            price_lb.pack(anchor="nw")

        quantity_in_stock_lb.pack(anchor="nw")
        unit_of_measurement_lb.pack(anchor="nw")
        quantity_in_stock_lb.pack(anchor="nw")

        #фрейм со скидкой
        discount_frame = ttk.Frame(canv, borderwidth=1, relief="solid")
        discount_lb = ttk.Label(discount_frame, text=f"{discount}%")
        discount_lb.pack()

        #помещаем фреймы на канвас
        image_frame.place(width=128, height=145, x=6, y=6)
        data_frame.place(width=550, height=145, x=136, y=6)
        discount_frame.place(width=90, height=145, x=688, y=6)
        canv.pack()

        #Методы выделения при наведении
        if discount > 15:
            def item_hover_on(event):
                canv.config(bg="#00FA9A")
            def item_hover_off(event):
                canv.config(bg="#2E8B57")
        else:
            def item_hover_on(event):
                canv.config(bg="#00FA9A")
            def item_hover_off(event):
                canv.config(bg="#7FFF00")

        canv.bind("<Enter>", item_hover_on)
        canv.bind("<Leave>", item_hover_off)

        def double_click(event):
            match current_user.role.name if current_user else None:
                case "Администратор":
                    edit_delete_dialog = tkinter.Tk()
                    edit_delete_dialog.title("Редактировать карточку")
                    edit_delete_dialog.geometry("300x600")
                    
                    # Получаем текущие данные товара
                    current_item = models.db.query(models.Products).filter(models.Products.product_articule == id).first()
                    if not current_item:
                        messagebox.showerror("Ошибка", "Товар не найден!")
                        edit_delete_dialog.destroy()
                        return

                    # Создаем поля для редактирования
                    category_lb = ttk.Label(edit_delete_dialog, text="Категория")
                    name_lb = ttk.Label(edit_delete_dialog, text="Имя")
                    description_lb = ttk.Label(edit_delete_dialog, text="Описание")
                    manufacturer_lb = ttk.Label(edit_delete_dialog, text="Производитель")
                    supplier_lb = ttk.Label(edit_delete_dialog, text="Поставщик")
                    price_lb = ttk.Label(edit_delete_dialog, text="Цена")
                    unit_of_measurement_lb = ttk.Label(edit_delete_dialog, text="Ед. измерения")
                    quantity_in_stock_lb = ttk.Label(edit_delete_dialog, text="Количество на складе")
                    discount_lb = ttk.Label(edit_delete_dialog, text="Действующая скидка")
                    image_path_lb = ttk.Label(edit_delete_dialog, text="Путь к изображению")

                    category_field = ttk.Combobox(edit_delete_dialog, values=[c.name for c in models.db.query(models.Categories).all()], state="readonly")
                    category_field.set(current_item.category.name)
                    name_field = ttk.Entry(edit_delete_dialog)
                    name_field.insert(0, current_item.name)
                    description_field = ttk.Entry(edit_delete_dialog)
                    description_field.insert(0, current_item.description)
                    manufacturer_field = ttk.Combobox(edit_delete_dialog, values=[m.name for m in models.db.query(models.Manufacturers).all()])
                    manufacturer_field.set(current_item.manufacturer.name)
                    supplier_field = ttk.Combobox(edit_delete_dialog, values=[s.name for s in models.db.query(models.Supplier).all()])
                    supplier_field.set(current_item.supplier.name)
                    price_field = ttk.Entry(edit_delete_dialog)
                    price_field.insert(0, current_item.price)
                    unit_of_measurement_field = ttk.Entry(edit_delete_dialog)
                    unit_of_measurement_field.insert(0, current_item.unit_of_measurement)
                    quantity_in_stock_field = ttk.Entry(edit_delete_dialog)
                    quantity_in_stock_field.insert(0, current_item.quantity_in_stock)
                    discount_field = ttk.Entry(edit_delete_dialog)
                    discount_field.insert(0, current_item.discount)
                    image_path = current_item.image_path if current_item.image_path is not None else ""
                    image_path_field = ttk.Entry(edit_delete_dialog)
                    image_path_field.insert(0, image_path)

                    category_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
                    category_field.pack(anchor="nw", fill='x', padx=5, pady=2)
                    name_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
                    name_field.pack(anchor="nw", fill='x', padx=5, pady=2)
                    description_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
                    description_field.pack(anchor="nw", fill='x', padx=5, pady=2)
                    manufacturer_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
                    manufacturer_field.pack(anchor="nw", fill='x', padx=5, pady=2)
                    supplier_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
                    supplier_field.pack(anchor="nw", fill='x', padx=5, pady=2)
                    price_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
                    price_field.pack(anchor="nw", fill='x', padx=5, pady=2)
                    unit_of_measurement_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
                    unit_of_measurement_field.pack(anchor="nw", fill='x', padx=5, pady=2)
                    quantity_in_stock_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
                    quantity_in_stock_field.pack(anchor="nw", fill='x', padx=5, pady=2)
                    discount_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
                    discount_field.pack(anchor="nw", fill='x', padx=5, pady=2)
                    image_path_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
                    image_path_field.pack(anchor="nw", fill='x', padx=5, pady=2)

                    def open_file():
                        filepath = filedialog.askopenfilename(filetypes=(("Image files", "*.png *.jpg *.jpeg *.gif *.bmp"), ("All files", "*.*")))
                        image_path_field.insert(0, filepath)

                    dialbt = ttk.Button(edit_delete_dialog, text="Выбор изображения...", command=open_file)
                    dialbt.pack(anchor="nw")

                    def save_changes():
                        category_obj = models.db.query(models.Categories).filter(models.Categories.name == category_field.get()).first()
                        supplier_obj = models.db.query(models.Supplier).filter(models.Supplier.name == supplier_field.get()).first()
                        manufacturer_obj = models.db.query(models.Manufacturers).filter(models.Manufacturers.name == manufacturer_field.get()).first()

                        # Обновляем существующую запись
                        current_item.product_name = name_field.get()
                        current_item.category_id = category_obj.category_id  
                        current_item.description = description_field.get()
                        current_item.manufacturer_id = manufacturer_obj.manufacturer_id
                        current_item.supplier_id = supplier_obj.supplier_id
                        current_item.unit = unit_of_measurement_field.get()
                        current_item.price = price_field.get()
                        current_item.discount = discount_field.get()
                        current_item.stock_quantity = quantity_in_stock_field.get()
                        current_item.photo = image_path_field.get()
                            
                        models.db.commit()
                        messagebox.showinfo("Успех", "Изменения сохранены!")
                        edit_delete_dialog.destroy()

                    def delete_item():
                        if messagebox.askyesno("Подтверждение", "Удалить эту карточку?"):
                            models.db.delete(current_item)
                            models.db.commit()
                            edit_delete_dialog.destroy()

                    # Кнопки сохранения и удаления
                    button_frame = ttk.Frame(edit_delete_dialog)
                    button_frame.pack(fill='x', padx=5, pady=10)
                    
                    save_bt = ttk.Button(button_frame, text="Сохранить", command=save_changes)
                    save_bt.pack(side='left', padx=5)
                    
                    delete_bt = ttk.Button(button_frame, text="Удалить", command=delete_item)
                    delete_bt.pack(side='right', padx=5)
                
                case _:
                    return

        imagecan.bind("<Double-Button-1>", double_click)
        data_frame.bind("<Double-Button-1>", double_click)
        discount_frame.bind("<Double-Button-1>", double_click)        
        canv.bind("<Double-Button-1>", double_click)