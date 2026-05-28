import re
import customtkinter as ctk

# Configuração global do visual da janela
ctk.set_appearance_mode("System")  # Segue o modo do sistema (Dark/Light)
ctk.set_default_color_theme("blue") # Tema de cor base

def validate_email(email):
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return bool(re.match(pattern, email))

def on_validate():
    email = email_entry.get().strip()
    
    if not email:
        result_label.configure(text="Por favor, digite um e-mail.", text_color="#FFCC00")
        return
        
    if validate_email(email):
        result_label.configure(text="E-mail Válido! ✨", text_color="#2ECC71") # Verde moderno
    else:
        result_label.configure(text="E-mail Inválido! ❌", text_color="#E74C3C") # Vermelho moderno

# --- Construção da Interface Gráfica ---
app = ctk.CTk()
app.title("Validador de E-mail")
app.geometry("450x300")
app.resizable(False, False)

# Título Principal (Colorido/Estilizado)
title_label = ctk.CTkLabel(
    app, 
    text="Validador de E-mail", 
    font=ctk.CTkFont(family="Helvetica", size=24, weight="bold"),
    text_color="#3498DB" # Azul vibrante
)
title_label.pack(pady=(30, 10))

# Subtítulo descritivo
subtitle_label = ctk.CTkLabel(
    app, 
    text="Insira o endereço abaixo para verificar a estrutura:", 
    font=ctk.CTkFont(size=13)
)
subtitle_label.pack(pady=(0, 20))

# Campo de Entrada (Entry)
email_entry = ctk.CTkEntry(
    app, 
    placeholder_text="exemplo@dominio.com", 
    width=300,
    height=40,
    border_width=2,
    corner_radius=8
)
email_entry.pack(pady=10)

# Botão de Validação personalizado
validate_button = ctk.CTkButton(
    app, 
    text="Validar E-mail", 
    command=on_validate,
    width=150,
    height=40,
    corner_radius=8,
    font=ctk.CTkFont(weight="bold"),
    fg_color="#2980B9",      # Cor do botão
    hover_color="#3498DB"   # Cor ao passar o mouse
)
validate_button.pack(pady=10)

# Label para exibir o Resultado
result_label = ctk.CTkLabel(
    app, 
    text="", 
    font=ctk.CTkFont(family="Helvetica", size=16, weight="bold")
)
result_label.pack(pady=(15, 0))

# Inicia o loop da aplicação
app.mainloop()