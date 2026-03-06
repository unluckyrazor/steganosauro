import tkinter as tk
from tkinter import filedialog

from encode_jpg import encode_dct
from decode_jpg import decode_dct


SLATE  = "#6b7280"
ROSE   = "#e8918a"
CREAM  = "#f5e6c8"
FONT_B = ("Comic Sans MS", 12, "bold")
FONT_R = ("Comic Sans MS", 11)

#main
window = tk.Tk()
window.title("Steganosauro")
window.geometry("520x620")
window.configure(bg=SLATE)
window.iconbitmap("stegos.ico")

# header --
header = tk.Frame(window, bg=SLATE)
header.pack(pady=30)
tk.Label(header, text="STEGANOSAURO", bg=SLATE, fg=ROSE,
         font=("Comic Sans MS", 18, "bold")).pack()
tk.Frame(header, bg=ROSE, height=4, width=200).pack(pady=10)

# tabs
frame_encode = tk.Frame(window, bg=CREAM)
frame_decode  = tk.Frame(window, bg=CREAM)

def show_encode():
    frame_decode.pack_forget()
    frame_encode.pack(fill="both", expand=True)
    btn_enc.config(bg=ROSE, fg=CREAM)
    btn_dec.config(bg=SLATE, fg=CREAM)

def show_decode():
    frame_encode.pack_forget()
    frame_decode.pack(fill="both", expand=True)
    btn_dec.config(bg=ROSE, fg=CREAM)
    btn_enc.config(bg=SLATE, fg=CREAM)

# nav
nav = tk.Frame(window, bg=SLATE)
nav.pack(pady=10)
btn_enc = tk.Button(nav, text="ENCODE", command=show_encode,
                    font=FONT_B, bg=SLATE, fg=CREAM, relief="flat", padx=20, bd=0)
btn_enc.pack(side="left", padx=5)
btn_dec = tk.Button(nav, text="DECODE", command=show_decode,
                    font=FONT_B, bg=SLATE, fg=CREAM, relief="flat", padx=20, bd=0)
btn_dec.pack(side="left", padx=5)

# helper per i campi input
def draw_field(parent, label_text, var, browse_cmd):  #si prende il padre, testo, che tipo di testo e il comando di sfoglia
    container = tk.Frame(parent, bg=CREAM)
    container.pack(pady=12, padx=40, fill="x")

    tk.Label(container, text="" + label_text, bg=CREAM, fg=SLATE,
             font=FONT_R).pack(anchor="w")

    border = tk.Frame(container, bg=SLATE, padx=2, pady=2)
    border.pack(fill="x", pady=5)

    inner = tk.Frame(border, bg=CREAM)
    inner.pack(fill="x")

    tk.Entry(inner, textvariable=var, bg=CREAM, fg=SLATE,
             font=FONT_R, relief="flat", bd=0).pack(side="left", padx=10,
                                                     fill="x", expand=True)
    tk.Button(inner, text="●", command=browse_cmd, bg=CREAM, fg=ROSE,
              relief="flat", font=("Arial", 14), bd=0,
              cursor="hand2").pack(side="right", padx=5)

# 
#  ENCODE
# 
path_c = tk.StringVar()
path_s = tk.StringVar()
path_o = tk.StringVar()

def browse_cover():
    path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg")])
    if path:
        path_c.set(path)

def browse_secret():
    path = filedialog.askopenfilename(filetypes=[("All files", "*.*")])
    if path:
        path_s.set(path)

def browse_output():
    path = filedialog.asksaveasfilename(defaultextension=".jpg",
                                        filetypes=[("JPEG", "*.jpg")])
    if path:
        path_o.set(path)

def run_encode():
    if not path_c.get() or not path_s.get() or not path_o.get():
        encode_status.config(text="Fill all fields", fg=ROSE)
        return

    encode_btn.config(text="ENCODING...")
    encode_status.config(text="")
    window.update()

    try:
        success, message = encode_dct(path_c.get(), path_o.get(), path_s.get())
    except Exception as e:
        encode_btn.config(text="START ENCODING")
        encode_status.config(text=f"Unexpected error: {e}", fg=ROSE)
        return

    encode_btn.config(text="START ENCODING")
    if success:
        encode_status.config(text= message, fg="#6dbf7e")
    else:
        encode_status.config(text= message, fg=ROSE)

draw_field(frame_encode, "Cover Image", path_c, browse_cover)
draw_field(frame_encode, "Secret File", path_s, browse_secret)
draw_field(frame_encode, "Output Path", path_o, browse_output)

encode_status = tk.Label(frame_encode, text="", bg=CREAM, fg=ROSE, font=FONT_B)
encode_status.pack()

encode_btn = tk.Button(frame_encode, text="START ENCODING", command=run_encode,
                       bg=ROSE, fg=CREAM, font=FONT_B,
                       relief="flat", padx=25, pady=10, cursor="hand2",
                       activebackground=SLATE, activeforeground=CREAM)
encode_btn.pack(pady=10)

#  DECODE
path_stego = tk.StringVar()
path_out   = tk.StringVar()

def browse_stego():
    path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg")])
    if path:
        path_stego.set(path)

def run_decode():
    if not path_stego.get() or not path_out.get():
        decode_status.config(text="Fill all fields", fg=ROSE)
        return

    decode_btn.config(text="DECODING...")
    decode_status.config(text="")
    window.update()

    try:
        success, message = decode_dct(path_stego.get(), path_out.get())
    except Exception as e:
        decode_btn.config(text="START DECODING")
        decode_status.config(text=f"Unexpected error: {e}", fg=ROSE)
        return

    decode_btn.config(text="START DECODING")
    if success:
        decode_status.config(text= message, fg="#6dbf7e")
    else:
        decode_status.config(text= message, fg=ROSE)

draw_field(frame_decode, "Stego Image", path_stego, browse_stego)

# campo out 
container = tk.Frame(frame_decode, bg=CREAM)
container.pack(pady=12, padx=40, fill="x")
tk.Label(container, text="Output Name", bg=CREAM, fg=SLATE,
         font=FONT_R).pack(anchor="w")
border = tk.Frame(container, bg=SLATE, padx=2, pady=2)
border.pack(fill="x", pady=5)

inner = tk.Frame(border, bg=CREAM)
inner.pack(fill="x")

tk.Entry(inner, textvariable=path_out, bg=CREAM, fg=SLATE,
         font=FONT_R, relief="flat", bd=0).pack(fill="x", padx=10, pady=5)
tk.Label(frame_decode, text="extension is added automatically",
         bg=CREAM, fg=ROSE, font=("Comic Sans MS", 8)).pack(pady=(0, 20))

decode_status = tk.Label(frame_decode, text="", bg=CREAM, fg=ROSE, font=FONT_B)
decode_status.pack()

decode_btn = tk.Button(frame_decode, text="START DECODING", command=run_decode,
                       bg=ROSE, fg=CREAM, font=FONT_B,
                       relief="flat", padx=25, pady=10, cursor="hand2",
                       activebackground=SLATE, activeforeground=CREAM)
decode_btn.pack(pady=10)


show_encode()

window.mainloop()