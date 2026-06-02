import tkinter
from tkinter import ttk, messagebox, filedialog, PhotoImage, Tk
import models
from card import merch_card

current_user = None
def merch_update(master, search_query="", supplier_filter=None, sort_order=None):
    for widget in master.winfo_children():
        widget.destroy()
    
    from sqlalchemy import or_

    query = models.db.query(models.Products)\
        .join(models.Categories, models.Products.category_id == models.Categories.category_id)\
        .join(models.Manufacturers, models.Products.manufacturer_id == models.Manufacturers.manufacturer_id)\
        .join(models.Supplier, models.Products.supplier_id == models.Supplier.supplier_id)
    
    if search_query.strip():
        token = f"%{search_query}%"
        query = query.filter(
            or_(
                models.Products.name.ilike(token),
                models.Products.description.ilike(token),
                models.Products.unit_of_measurement.ilike(token),
                models.Products.product_articule.ilike(token),
                models.Products.image_path.ilike(token),
                models.Categories.name.ilike(token),
                models.Manufacturers.name.ilike(token),
                models.Supplier.name.ilike(token)
            )
        )
    
    if supplier_filter and supplier_filter != "Все поставщики":
        query = query.filter(models.Supplier.name == supplier_filter)

    if sort_order == "По возрастанию":
        query = query.order_by(models.Products.quantity_in_stock.asc())
    elif sort_order == "По убыванию":
        query = query.order_by(models.Products.quantity_in_stock.desc())

    for entry in query.all():
        fr = merch_card(entry.product_articule, entry.category.name, entry.name, entry.description, entry.manufacturer.name, entry.supplier.name, entry.price, entry.unit_of_measurement, entry.quantity_in_stock, entry.discount, entry.image_path, master, current_user=current_user)
        fr.pack()

def refresh_catalog(event=None):
    merch_update(
        catalog_list, 
        search_query=search_field.get(),
        sort_order=sort_combobox.get() or None,
        supplier_filter=filter_combobox.get() or None
    )

def on_search(event=None):
    refresh_catalog()

def auth():
    result = models.db.query(models.Users).filter(models.Users.login == login_field.get()).first()
    if(result != None and result.password==password_field.get()):
        global current_user
        current_user = result
        messagebox.showinfo(title="Успех", message="Вы успешно вошли!")
        show_catalogue()
        user_lb.configure(text=f"{result.name} {result.surname} {result.patronymic}")
        enter_bt.configure(text="Выйти", command=exit)
        login_field.delete(0, tkinter.END)
        password_field.delete(0, tkinter.END)
        match result.role.name:
            case "Администратор":
                filter_combobox.pack(side="right")
                sort_combobox.pack(side="right")
                search_field.pack(side="right")
                create_bt.pack(side="left")
            case "Менеджер":
                search_field.pack(side="right")
                filter_combobox.pack(side="right")
                sort_combobox.pack(side="right")

    else:
        messagebox.showerror(title="Ошибка", message="Неправильный логин или пароль!")

def exit():
    global current_user
    current_user = None
    show_auth()
    create_bt.pack_forget()
    search_field.pack_forget()
    filter_combobox.pack_forget()
    sort_combobox.pack_forget()
    user_lb.configure(text="Гость")
    auth_frame.pack(expand=True, anchor="center")

def show_auth():
    catalog_frame.pack_forget()
    auth_frame.pack(expand=True, anchor="center")

def show_catalogue():
    auth_frame.pack_forget()
    catalog_frame.pack(fill="both", expand=True)
    search_field.delete(0, tkinter.END)
    supplier = ["Все поставщики"] + [
        supplier.name for supplier in models.db.query(models.Supplier).order_by(models.Supplier.name).all()
    ]
    filter_combobox.configure(values=supplier)
    filter_combobox.set("Все поставщики")
    sort_combobox.set("")
    merch_update(catalog_list)
    catalog_list.pack(fill="both", expand=True)

def show_create_dialog():
    create_dialog = tkinter.Tk()
    create_dialog.title("Создать товар")
    create_dialog.geometry("300x600")
    
    category_field = ttk.Combobox(create_dialog, values = [c.name for c in models.db.query(models.Categories).all()], state="readonly")
    name_field = ttk.Entry(create_dialog)
    description_field = ttk.Entry(create_dialog)
    manufacturer_field = ttk.Combobox(create_dialog, values=[m.name for m in models.db.query(models.Manufacturers).all()], state="readonly")
    supplier_field = ttk.Combobox(create_dialog, values=[s.name for s in models.db.query(models.Supplier).all()], state="readonly")
    price_field = ttk.Entry(create_dialog)
    measure_field = ttk.Entry(create_dialog)
    quantity_in_stock_field = ttk.Entry(create_dialog)
    discount_field = ttk.Entry(create_dialog)
    image_path_field = ttk.Entry(create_dialog)

    category_lb = ttk.Label(create_dialog, text="Категория")
    name_lb = ttk.Label(create_dialog, text="Имя")
    description_lb = ttk.Label(create_dialog, text="Описание")
    manufacturer_lb = ttk.Label(create_dialog, text="Производитель")
    supplier_lb = ttk.Label(create_dialog, text="Поставщик")
    price_lb = ttk.Label(create_dialog, text="Цена")
    measure_lb = ttk.Label(create_dialog, text="Ед. измерения")
    quantity_in_stock_lb = ttk.Label(create_dialog, text="Количество на складе")
    discount_lb = ttk.Label(create_dialog, text="Действующая скидка")
    image_path_lb = ttk.Label(create_dialog, text="Путь к изображению")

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
    measure_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
    measure_field.pack(anchor="nw", fill='x', padx=5, pady=2)
    quantity_in_stock_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
    quantity_in_stock_field.pack(anchor="nw", fill='x', padx=5, pady=2)
    discount_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
    discount_field.pack(anchor="nw", fill='x', padx=5, pady=2)
    image_path_lb.pack(anchor="nw", fill='x', padx=5, pady=2)
    image_path_field.pack(anchor="nw", fill='x', padx=5, pady=2)

    def open_file():
        filepath = tkinter.filedialog.askopenfilename(filetypes=(("Image files", "*.png *.jpg *.jpeg *.gif *.bmp"), ("All files", "*.*")))
        image_path_field.insert(0, filepath)

    image_path_bt = ttk.Button(create_dialog, text="Выбор изображения...", command=open_file)
    image_path_bt.pack(anchor="nw")

    def save_changes():
        category_obj = models.db.query(models.Categories).filter(models.Categories.name == category_field.get()).first()
        supplier_obj = models.db.query(models.Supplier).filter(models.Supplier.name == supplier_field.get()).first()
        manufacturer_obj = models.db.query(models.Manufacturers).filter(models.Manufacturers.name == manufacturer_field.get()).first()

        new_entry = models.Products()
        new_entry.product_articule = str(models.db.query(models.Products).count() + 1)
        new_entry.name = name_field.get()
        new_entry.category_id = category_obj.category_id
        new_entry.description = description_field.get()
        new_entry.manufacturer_id = manufacturer_obj.manufacturer_id
        new_entry.supplier_id = supplier_obj.supplier_id
        new_entry.unit_of_measurement = measure_field.get()
        new_entry.price = price_field.get()
        new_entry.discount = discount_field.get()
        new_entry.quantity_in_stock = quantity_in_stock_field.get()
        new_entry.image_path = image_path_field.get()

        models.db.add(new_entry)
        models.db.commit()

        tkinter.messagebox.showinfo("Успех", "Изменения сохранены!")
        create_dialog.destroy()
            
    save_bt = ttk.Button(create_dialog, text="Сохранить", command=save_changes)
    save_bt.pack(side='left', padx=5)

root = Tk()
root.title("Главное окно")
root.geometry("800x600")
root.resizable(False, False)
ico = PhotoImage(file="./import/Icon.png")
root.iconphoto(False, ico)

nav_frame = ttk.Frame(root, relief="solid", borderwidth=1)
user_lb = ttk.Label(nav_frame, text="Гость")
enter_bt = ttk.Button(nav_frame, text="Войти", command=show_auth)
catalogue_bt = ttk.Button(nav_frame, text="Каталог", command=show_catalogue)

nav_frame.pack(fill="x", anchor="n")
enter_bt.pack(side="right")
catalogue_bt.pack(side="right")
user_lb.pack(side="right")

catalog_frame = ttk.Frame(root)
tools_frame = ttk.Frame(catalog_frame, relief="solid")
catalog_list = ttk.Frame(catalog_frame)
create_bt = ttk.Button(tools_frame, text="Создать", command=show_create_dialog)
filter_combobox = ttk.Combobox(tools_frame, values = ["Без фильтрации"] + [entry[0] for entry in models.db.query(models.Categories.name)], state="readonly")
sort_combobox = ttk.Combobox(tools_frame, values=["По возрастанию", "По убыванию"])
search_field = ttk.Entry(tools_frame)

auth_frame = ttk.Frame(root, relief="solid", borderwidth=1)
login_field = ttk.Entry(auth_frame)
password_field = ttk.Entry(auth_frame, show="*")
login_lb = ttk.Label(auth_frame, text="Логин")
password_lb = ttk.Label(auth_frame, text="Пароль")
auth_bt = ttk.Button(auth_frame, text="Войти", command=auth)

auth_frame.pack(expand=True, anchor="center")
login_lb.pack()
login_field.pack()
password_lb.pack()
password_field.pack()
auth_bt.pack()

tools_frame.pack(expand="True", side="top", fill="x")

filter_combobox.bind("<<ComboboxSelected>>", on_search)
sort_combobox.bind("<<ComboboxSelected>>", refresh_catalog)
search_field.bind("<KeyRelease>", refresh_catalog)

root.mainloop()