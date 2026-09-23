
import tkinter as tk
from tkinter import messagebox
import qrcode
from PIL import Image, ImageTk


# Create main window
root = tk.Tk()
root.title("UPI Payment QR Generator")
root.geometry("500x650")
root.resizable(False, False)


# ---------------- FUNCTIONS ----------------

def generate_qr():
    # Get values from input fields
    name = name_entry.get().strip()
    upi_id = upi_entry.get().strip()
    amount = amount_entry.get().strip()

    # Check if fields are empty
    if name == "" or upi_id == "" or amount == "":
        messagebox.showerror(
            "Error",
            "Please fill all the fields!"
        )
        return

    # Create UPI payment link
    upi_link = (
        f"upi://pay?"
        f"pa={upi_id}"
        f"&pn={name}"
        f"&am={amount}"
        f"&cu=INR"
    )

    # Generate QR code
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )

    qr.add_data(upi_link)
    qr.make(fit=True)

    # Create QR image
    qr_image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    # Save QR image
    qr_image.save("payment_qr.png")

    # Resize image for GUI
    qr_image = qr_image.resize((280, 280))

    # Convert image for Tkinter
    qr_photo = ImageTk.PhotoImage(qr_image)

    # Display QR code
    qr_label.config(image=qr_photo)
    qr_label.image = qr_photo

    messagebox.showinfo(
        "Success",
        "QR Code Generated Successfully!"
    )


def clear_fields():
    name_entry.delete(0, tk.END)
    upi_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

    qr_label.config(image="")
    qr_label.image = None


def exit_app():
    root.destroy()


# ---------------- TITLE ----------------

title_label = tk.Label(
    root,
    text="UPI PAYMENT QR GENERATOR",
    font=("Arial", 20, "bold")
)

title_label.pack(pady=20)


# ---------------- NAME ----------------

name_label = tk.Label(
    root,
    text="Enter Name",
    font=("Arial", 12)
)

name_label.pack()

name_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 12)
)

name_entry.pack(pady=8)


# ---------------- UPI ID ----------------

upi_label = tk.Label(
    root,
    text="Enter UPI ID",
    font=("Arial", 12)
)

upi_label.pack()

upi_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 12)
)

upi_entry.pack(pady=8)


# ---------------- AMOUNT ----------------

amount_label = tk.Label(
    root,
    text="Enter Amount (₹)",
    font=("Arial", 12)
)

amount_label.pack()

amount_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 12)
)

amount_entry.pack(pady=8)


# ---------------- GENERATE BUTTON ----------------

generate_button = tk.Button(
    root,
    text="GENERATE QR CODE",
    font=("Arial", 12, "bold"),
    command=generate_qr
)

generate_button.pack(pady=15)


# ---------------- QR CODE DISPLAY ----------------

qr_label = tk.Label(
    root,
    text="QR Code will appear here",
    font=("Arial", 11)
)

qr_label.pack(pady=10)


# ---------------- CLEAR BUTTON ----------------

clear_button = tk.Button(
    root,
    text="CLEAR",
    width=15,
    command=clear_fields
)

clear_button.pack(pady=5)


# ---------------- EXIT BUTTON ----------------

exit_button = tk.Button(
    root,
    text="EXIT",
    width=15,
    command=exit_app
)

exit_button.pack(pady=5)


# Run application
root.mainloop()

