#---------------------мэйн------------------------------
def merch_update(master, search_query="", supplier_filter=None, sort_order=None):    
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



def refresh_catalog(event=None):
    merch_update(
        catalog_list, 
        search_query=search_field.get(),
        sort_order=sort_combobox.get() or None,
        supplier_filter=filter_combobox.get() or None
    )



filter_combobox = ttk.Combobox(tools_frame, values = ["Без фильтрации"] + [entry[0] for entry in models.db.query(models.Categories.name)], state="readonly")


    supplier = ["Все поставщики"] + [
        supplier.name for supplier in models.db.query(models.Supplier).order_by(models.Supplier.name).all()
    ]
    filter_combobox.configure(values=supplier)
    filter_combobox.set("Все поставщики")


current_user = None


        fr = merch_card(entry.product_articule, entry.category.name, entry.name, entry.description, entry.manufacturer.name, entry.supplier.name, entry.price, entry.unit_of_measurement, entry.quantity_in_stock, entry.discount, entry.image_path, master, current_user=current_user)



        new_entry.product_articule = str(models.db.query(models.Products).count() + 1)


filter_combobox.bind("<<ComboboxSelected>>", on_search)
sort_combobox.bind("<<ComboboxSelected>>", refresh_catalog)
search_field.bind("<KeyRelease>", refresh_catalog)



tools_frame.pack(expand="True", side="top", fill="x")
catalog_list.pack(fill="both", expand=True)



def refresh_catalog(event=None):
    merch_update(
        catalog_list, 
        search_query=search_field.get(),
        sort_order=sort_combobox.get() or None,
        supplier_filter=filter_combobox.get() or None
    )


#--------------------сейчас будет кард----------------------------


class merch_card(ttk.Frame):
    def __init__(self, id, category, name, description, manufacturer, supplier, price, unit_of_measurement, quantity_in_stock, discount, image_path, master=None, current_user=None, *args, **kwargs):



        bg = "#2E8B57" if (discount or 0) > 15 else "#7FFF00"
        canv = tkinter.Canvas(self, bg=bg, width=780, height=153)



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
                    # ... диалог редактирования
                case _:
                    return
                


            current_item = models.db.query(models.Products).filter(models.Products.product_articule == id).first()
            category_field.set(current_item.category.name)
            # ...
            unit_of_measurement_field.insert(0, current_item.unit_of_measurement)
            quantity_in_stock_field.insert(0, current_item.quantity_in_stock)
            image_path_field.insert(0, current_item.image_path)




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
            


