import customtkinter as ctk
from views.menu import MenuPrincipal

# Configurações globais da interface do sistema.
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# Ponto de entrada da aplicação desktop.
app = MenuPrincipal()

# Inicia o loop principal da interface.
app.mainloop()