import tkinter as tk
from tkinter import messagebox

class CalculadoraMediaSimples:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de Média")
        self.root.geometry("400x500")
        self.root.configure(bg='#f0f0f0')
        
        # Variáveis
        self.nota1_var = tk.StringVar()
        self.nota2_var = tk.StringVar()
        
        self.criar_interface()
        
    def criar_interface(self):
        # Título
        titulo = tk.Label(self.root, 
                         text="📊 Calculadora de Média",
                         font=('Arial', 20, 'bold'),
                         bg='#f0f0f0',
                         fg='#2c3e50')
        titulo.pack(pady=20)
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Card de entrada
        input_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        input_frame.pack(fill='x', pady=10)
        
        # Título do card
        tk.Label(input_frame, 
                text="Insira as Notas",
                font=('Arial', 14, 'bold'),
                bg='white',
                fg='#2c3e50').pack(pady=15)
        
        # Campo Nota 1
        tk.Label(input_frame, 
                text="Primeira Nota:",
                font=('Arial', 12),
                bg='white',
                fg='#34495e').pack(anchor='w', padx=20, pady=(10, 5))
        
        self.nota1_entry = tk.Entry(input_frame, 
                                   textvariable=self.nota1_var,
                                   font=('Arial', 14),
                                   width=20,
                                   justify='center',
                                   relief='solid',
                                   bd=2)
        self.nota1_entry.pack(pady=(0, 10), padx=20)
        
        # Campo Nota 2
        tk.Label(input_frame, 
                text="Segunda Nota:",
                font=('Arial', 12),
                bg='white',
                fg='#34495e').pack(anchor='w', padx=20, pady=(10, 5))
        
        self.nota2_entry = tk.Entry(input_frame, 
                                   textvariable=self.nota2_var,
                                   font=('Arial', 14),
                                   width=20,
                                   justify='center',
                                   relief='solid',
                                   bd=2)
        self.nota2_entry.pack(pady=(0, 20), padx=20)
        
        # Botão de cálculo
        self.calc_btn = tk.Button(input_frame,
                                 text="🧮 Calcular Média",
                                 font=('Arial', 14, 'bold'),
                                 bg='#3498db',
                                 fg='white',
                                 relief='raised',
                                 bd=3,
                                 command=self.calcular_media,
                                 padx=20,
                                 pady=10)
        self.calc_btn.pack(pady=20)
        
        # Card de resultado
        self.result_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        self.result_frame.pack(fill='x', pady=10)
        
        # Labels de resultado (inicialmente vazios)
        self.status_label = tk.Label(self.result_frame,
                                   text="",
                                   font=('Arial', 16, 'bold'),
                                   bg='white',
                                   fg='#2c3e50')
        self.status_label.pack(pady=20)
        
        self.media_label = tk.Label(self.result_frame,
                                  text="",
                                  font=('Arial', 14),
                                  bg='white',
                                  fg='#7f8c8d')
        self.media_label.pack(pady=(0, 20))
        
        # Bind Enter key
        self.root.bind('<Return>', lambda e: self.calcular_media())
        
    def calcular_media(self):
        try:
            # Obter valores
            nota1_str = self.nota1_var.get().strip()
            nota2_str = self.nota2_var.get().strip()
            
            # Validar se os campos não estão vazios
            if not nota1_str or not nota2_str:
                messagebox.showwarning("Atenção", "Por favor, preencha ambas as notas!")
                return
            
            # Converter para float
            nota1 = float(nota1_str)
            nota2 = float(nota2_str)
            
            # Validar faixa de notas (0 a 10)
            if not (0 <= nota1 <= 10) or not (0 <= nota2 <= 10):
                messagebox.showerror("Erro", "As notas devem estar entre 0 e 10!")
                return
            
            # Calcular média
            media = (nota1 + nota2) / 2
            media_arredondada = round(media, 2)
            
            # Mostrar resultado
            self.mostrar_resultado(media_arredondada)
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira apenas números válidos!")
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro: {str(e)}")
    
    def mostrar_resultado(self, media):
        # Determinar status e cor
        if media >= 7:
            status = "✅ APROVADO"
            cor_status = "#27ae60"  # Verde
            cor_media = "#2ecc71"   # Verde claro
        else:
            status = "❌ REPROVADO"
            cor_status = "#e74c3c"  # Vermelho
            cor_media = "#c0392b"   # Vermelho escuro
        
        # Atualizar labels
        self.status_label.config(text=status, fg=cor_status)
        self.media_label.config(text=f"Média: {media}", fg=cor_media)
        
        # Mostrar card de resultado
        self.result_frame.pack(fill='x', pady=10)
        
        # Animar botão
        self.calc_btn.config(text="✅ Calculado!")
        self.root.after(1000, lambda: self.calc_btn.config(text="🧮 Calcular Média"))

def main():
    root = tk.Tk()
    app = CalculadoraMediaSimples(root)
    root.mainloop()

if __name__ == "__main__":
    main()
