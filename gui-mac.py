import customtkinter as ctk
from tkinter import filedialog

from encode_jpg import encode_dct
from decode_jpg import decode_dct

# -- Palette --
SLATE  = "#6b7280"
ROSE   = "#e8918a"
CREAM  = "#f5e6c8"
FONT_B = ("Comic Sans MS", 12, "bold")
FONT_R = ("Comic Sans MS", 11)

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# -- Main window --
window = ctk.CTk()
window.title("Steganosauro")
window.geometry("520x620")
window.configure(fg_color=SLATE)

# -- Header --
header = ctk.CTkFrame(window, fg_color=SLATE)
header.pack(pady=30)
ctk.CTkLabel(header, text="STEGANOSAURO", fg_color=SLATE, text_color=ROSE,
             font=("Comic Sans MS", 18, "bold")).pack()
ctk.CTkFrame(header, fg_color=ROSE, height=4, width=200).pack(pady=10)

# -- Tab frames --
frame_encode = ctk.CTkFrame(window, fg_color=CREAM)
frame_decode  = ctk.CTkFrame(window, fg_color=CREAM)

def show_encode():
    frame_decode.pack_forget()
    frame_encode.pack(fill="both", expand=True)
    btn_enc.configure(fg_color=ROSE, text_color=CREAM)
    btn_dec.configure(fg_color=SLATE, text_color=CREAM)

def show_decode():
    frame_encode.pack_forget()
    frame_decode.pack(fill="both", expand=True)
    btn_dec.configure(fg_color=ROSE, text_color=CREAM)
    btn_enc.configure(fg_color=SLATE, text_color=CREAM)

# -- Navigation --
nav = ctk.CTkFrame(window, fg_color=SLATE)
nav.pack(pady=10)
btn_enc = ctk.CTkButton(nav, text="ENCODE", command=show_encode,
                        font=("Comic Sans MS", 12, "bold"),
                        fg_color=SLATE, text_color=CREAM,
                        hover_color=ROSE, corner_radius=6, width=110)
btn_enc.pack(side="left", padx=5)
btn_dec = ctk.CTkButton(nav, text="DECODE", command=show_decode,
                        font=("Comic Sans MS", 12, "bold"),
                        fg_color=SLATE, text_color=CREAM,
                        hover_color=ROSE, corner_radius=6, width=110)
btn_dec.pack(side="left", padx=5)

# -- Field helper --
def draw_field(parent, label_text, var, browse_cmd):
    container = ctk.CTkFrame(parent, fg_color=CREAM)
    container.pack(pady=12, padx=40, fill="x")

    ctk.CTkLabel(container, text=label_text, fg_color=CREAM, text_color=SLATE,
                 font=("Comic Sans MS", 11)).pack(anchor="w")

    entry_frame = ctk.CTkFrame(container, fg_color=SLATE, corner_radius=6)
    entry_frame.pack(fill="x", padx=2,pady=2)

    entry = ctk.CTkEntry(entry_frame, textvariable=var, fg_color=CREAM,
                         text_color=SLATE, font=("Comic Sans MS", 11),
                         border_width=0, corner_radius=6)
    entry.pack(side="left", padx=2, pady=2, fill="x", expand=True)

    ctk.CTkButton(entry_frame, text="●", command=browse_cmd,
                  fg_color=CREAM, text_color=ROSE, hover_color=CREAM,
                  width=30, corner_radius=0, font=("Arial", 14)).pack(side="right", padx=2, pady=2)

# ════════════════════════════════
#  ENCODE
# ════════════════════════════════
path_c = ctk.StringVar()
path_s = ctk.StringVar()
path_o = ctk.StringVar()

def browse_cover():
    path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg")])
    if path: path_c.set(path)

def browse_secret():
    path = filedialog.askopenfilename(filetypes=[("All files", "*.*")])
    if path: path_s.set(path)

def browse_output():
    path = filedialog.asksaveasfilename(defaultextension=".jpg",
                                        filetypes=[("JPEG", "*.jpg")])
    if path: path_o.set(path)

def run_encode():
    if not path_c.get() or not path_s.get() or not path_o.get():
        encode_status.configure(text="Fill all fields", text_color=ROSE)
        return

    encode_btn.configure(text="ENCODING...")
    encode_status.configure(text="")
    window.update()

    try:
        success, message = encode_dct(path_c.get(), path_o.get(), path_s.get())
    except Exception as e:
        encode_btn.configure(text="START ENCODING")
        encode_status.configure(text=f"Unexpected error: {e}", text_color=ROSE)
        return

    encode_btn.configure(text="START ENCODING")
    if success:
        encode_status.configure(text=message, text_color="#6dbf7e")
    else:
        encode_status.configure(text=message, text_color=ROSE)

draw_field(frame_encode, "Cover Image", path_c, browse_cover)
draw_field(frame_encode, "Secret File", path_s, browse_secret)
draw_field(frame_encode, "Output Path", path_o, browse_output)

encode_status = ctk.CTkLabel(frame_encode, text="", fg_color=CREAM,
                              text_color=ROSE, font=("Comic Sans MS", 12, "bold"))
encode_status.pack()

encode_btn = ctk.CTkButton(frame_encode, text="START ENCODING", command=run_encode,
                           fg_color=ROSE, text_color=CREAM,
                           font=("Comic Sans MS", 12, "bold"),
                           hover_color=SLATE, corner_radius=8,
                           width=200, height=44)
encode_btn.pack(pady=10)

# ════════════════════════════════
#  DECODE
# ════════════════════════════════
path_stego = ctk.StringVar()
path_out   = ctk.StringVar()

def browse_stego():
    path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg")])
    if path: path_stego.set(path)

def run_decode():
    if not path_stego.get() or not path_out.get():
        decode_status.configure(text="Fill all fields", text_color=ROSE)
        return

    decode_btn.configure(text="DECODING...")
    decode_status.configure(text="")
    window.update()

    try:
        success, message = decode_dct(path_stego.get(), path_out.get())
    except Exception as e:
        decode_btn.configure(text="START DECODING")
        decode_status.configure(text=f"Unexpected error: {e}", text_color=ROSE)
        return

    decode_btn.configure(text="START DECODING")
    if success:
        decode_status.configure(text=message, text_color="#6dbf7e")
    else:
        decode_status.configure(text=message, text_color=ROSE)

draw_field(frame_decode, "Stego Image", path_stego, browse_stego)

# output field
container = ctk.CTkFrame(frame_decode, fg_color=CREAM)
container.pack(pady=12, padx=40, fill="x")
ctk.CTkLabel(container, text="Output Name", fg_color=CREAM, text_color=SLATE,
             font=("Comic Sans MS", 11)).pack(anchor="w")
entry_frame = ctk.CTkFrame(container, fg_color=SLATE, corner_radius=6)
entry_frame.pack(fill="x", pady=5)
inner = ctk.CTkFrame(entry_frame, fg_color=CREAM, corner_radius=6)
inner.pack(fill="x", padx=2, pady=2)
ctk.CTkEntry(inner, textvariable=path_out, fg_color=CREAM, text_color=SLATE,
             font=("Comic Sans MS", 11), border_width=0,
             corner_radius=0).pack(fill="x", padx=2, pady=2)

ctk.CTkLabel(frame_decode, text="extension is added automatically",
             fg_color=CREAM, text_color=ROSE,
             font=("Comic Sans MS", 8)).pack(pady=(0, 20))

decode_status = ctk.CTkLabel(frame_decode, text="", fg_color=CREAM,
                              text_color=ROSE, font=("Comic Sans MS", 12, "bold"))
decode_status.pack()

decode_btn = ctk.CTkButton(frame_decode, text="START DECODING", command=run_decode,
                           fg_color=ROSE, text_color=CREAM,
                           font=("Comic Sans MS", 12, "bold"),
                           hover_color=SLATE, corner_radius=8,
                           width=200, height=44)
decode_btn.pack(pady=10)

show_encode()
window.mainloop()