import tkinter as tk
from tkinter import messagebox
import requests
from bs4 import BeautifulSoup
import csv

def extract_data():
    url = "https://books.toscrape.com/"

    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text,"html.parser")

        products = soup.find_all("article",class_="product_pod")

        with open("products.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Product Name", "Price", "Rating"])

            for product in products:
                name = product.h3.a["title"]
                price = product.find("p", class_="price_color").text

                rating_tag = product.find("p",class_="star-rating")
                rating = rating_tag["class"] [1]

                writer.writerow([name, price, rating])

        messagebox.showinfo(
            "Success",
            "Product data extracted and saved to products.csv"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk()
root.title("Product Information Extractor")
root.geometry("4000x250")

extract_btn = tk.Button(
    root,
    text="E-Commerce Product Extractor",
    font=("Arial", 12),
    command=extract_data
)
extract_btn.pack(pady=20)

status = tk.Label(
    root,
    text="Click button to extarct products",
    font=("Arial", 10)
)
status.pack()

root.mainloop()