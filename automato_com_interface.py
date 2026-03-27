import tkinter as tk

def verificar_cadeia():
    cadeia = entrada.get()

    if not cadeia:
        resultado.config(text="⚠️ Digite uma cadeia!", fg="#ff9800")
        return

    # Verifica caracteres
    for i in cadeia:
        if i not in ["0", "1"]:
            resultado.config(
                text="❌ Use apenas 0 e 1",
                fg="#f44336"
            )
            return

    # Verifica final
    if cadeia[-1] == "1":
        resultado.config(
            text=f"✅ Cadeia válida: {cadeia}",
            fg="#4caf50"
        )
    else:
        resultado.config(
            text=f"⚠️ Não termina com 1",
            fg="#ff9800"
        )


# Janela principal
janela = tk.Tk()
janela.title("Verificador de Cadeia")
janela.geometry("420x250")
janela.configure(bg="#1e1e2f")  # fundo escuro

# Container central
frame = tk.Frame(janela, bg="#2c2c3e", padx=20, pady=20)
frame.pack(expand=True)

# Título
titulo = tk.Label(
    frame,
    text="🔍 Verificador de Cadeia",
    font=("Segoe UI", 16, "bold"),
    bg="#2c2c3e",
    fg="white"
)
titulo.pack(pady=(0, 15))

# Entrada
entrada = tk.Entry(
    frame,
    font=("Segoe UI", 12),
    justify="center",
    bd=0,
    relief="flat"
)
entrada.pack(ipady=5, fill="x", pady=5)

# Botão estilizado
botao = tk.Button(
    frame,
    text="Verificar",
    font=("Segoe UI", 11, "bold"),
    bg="#4caf50",
    fg="white",
    activebackground="#45a049",
    activeforeground="white",
    bd=0,
    padx=10,
    pady=5,
    command=verificar_cadeia
)
botao.pack(pady=15, fill="x")

# Resultado
resultado = tk.Label(
    frame,
    text="",
    font=("Segoe UI", 11),
    bg="#2c2c3e"
)
resultado.pack()

# Rodar
janela.mainloop()