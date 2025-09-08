import tkinter as tk
from tkinter import ttk, messagebox
import math

class CalculadoraMedia:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de Média - Sistema de Notas")
        self.root.geometry("500x600")
        self.root.configure(bg='#f0f0f0')
        self.root.resizable(False, False)
        
        # Configurar estilo
        self.setup_styles()
        
        # Criar interface
        self.create_widgets()
        
    def setup_styles(self):
        """Configurar estilos personalizados"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar cores
        style.configure('Title.TLabel', 
                       font=('Arial', 24, 'bold'),
                       background='#f0f0f0',
                       foreground='#2c3e50')
        
        style.configure('Subtitle.TLabel',
                       font=('Arial', 12),
                       background='#f0f0f0',
                       foreground='#7f8c8d')
        
        style.configure('Custom.TEntry',
                       font=('Arial', 14),
                       padding=10,
                       relief='flat',
                       borderwidth=2)
        
        style.configure('Calculate.TButton',
                       font=('Arial', 14, 'bold'),
                       padding=(20, 10))
        
        style.configure('Result.TLabel',
                       font=('Arial', 16, 'bold'),
                       padding=20)
    
    def create_widgets(self):
        """Criar todos os elementos da interface"""
        
        # Título principal
        title_frame = tk.Frame(self.root, bg='#f0f0f0')
        title_frame.pack(pady=30)
        
        title_label = ttk.Label(title_frame, 
                               text="📊 Calculadora de Média",
                               style='Title.TLabel')
        title_label.pack()
        
        subtitle_label = ttk.Label(title_frame,
                                  text="Sistema de Avaliação Acadêmica",
                                  style='Subtitle.TLabel')
        subtitle_label.pack(pady=(5, 0))
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(pady=20, padx=40, fill='both', expand=True)
        
        # Card de entrada de dados
        input_card = tk.Frame(main_frame, bg='white', relief='raised', bd=1)
        input_card.pack(fill='x', pady=10)
        
        # Título do card
        card_title = tk.Label(input_card, 
                             text="📝 Insira as Notas",
                             font=('Arial', 16, 'bold'),
                             bg='white',
                             fg='#2c3e50')
        card_title.pack(pady=20)
        
        # Frame para os campos de entrada
        fields_frame = tk.Frame(input_card, bg='white')
        fields_frame.pack(pady=20, padx=30)
        
        # Campo Nota 1
        nota1_frame = tk.Frame(fields_frame, bg='white')
        nota1_frame.pack(fill='x', pady=10)
        
        tk.Label(nota1_frame, 
                text="Primeira Nota:",
                font=('Arial', 12, 'bold'),
                bg='white',
                fg='#34495e').pack(anchor='w')
        
        self.nota1_entry = ttk.Entry(nota1_frame, 
                                    style='Custom.TEntry',
                                    width=20,
                                    justify='center')
        self.nota1_entry.pack(pady=(5, 0))
        self.nota1_entry.bind('<KeyPress>', self.validate_input)
        
        # Campo Nota 2
        nota2_frame = tk.Frame(fields_frame, bg='white')
        nota2_frame.pack(fill='x', pady=10)
        
        tk.Label(nota2_frame, 
                text="Segunda Nota:",
                font=('Arial', 12, 'bold'),
                bg='white',
                fg='#34495e').pack(anchor='w')
        
        self.nota2_entry = ttk.Entry(nota2_frame, 
                                    style='Custom.TEntry',
                                    width=20,
                                    justify='center')
        self.nota2_entry.pack(pady=(5, 0))
        self.nota2_entry.bind('<KeyPress>', self.validate_input)
        
        # Botão de cálculo
        button_frame = tk.Frame(input_card, bg='white')
        button_frame.pack(pady=30)
        
        self.calculate_btn = ttk.Button(button_frame,
                                      text="🧮 Calcular Média",
                                      style='Calculate.TButton',
                                      command=self.calcular_media)
        self.calculate_btn.pack()
        
        # Card de resultado
        self.result_card = tk.Frame(main_frame, bg='white', relief='raised', bd=1)
        self.result_card.pack(fill='x', pady=10)
        
        # Resultado (inicialmente oculto)
        self.result_label = tk.Label(self.result_card,
                                   text="",
                                   font=('Arial', 18, 'bold'),
                                   bg='white',
                                   fg='#2c3e50')
        self.result_label.pack(pady=30)
        
        self.media_label = tk.Label(self.result_card,
                                  text="",
                                  font=('Arial', 14),
                                  bg='white',
                                  fg='#7f8c8d')
        self.media_label.pack()
        
        # Bind Enter key
        self.root.bind('<Return>', lambda e: self.calcular_media())
        
    def validate_input(self, event):
        """Validar entrada para aceitar apenas números e ponto decimal"""
        char = event.char
        if char and not (char.isdigit() or char == '.' or char == '\b'):
            return 'break'
    
    def calcular_media(self):
        """Calcular a média e mostrar o resultado"""
        try:
            # Obter valores
            nota1_str = self.nota1_entry.get().strip()
            nota2_str = self.nota2_entry.get().strip()
            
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
            
            # Mostrar resultado
            self.mostrar_resultado(media)
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira apenas números válidos!")
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro: {str(e)}")
    
    def mostrar_resultado(self, media):
        """Mostrar o resultado com cores dinâmicas"""
        # Arredondar para 2 casas decimais
        media_arredondada = round(media, 2)
        
        # Determinar cor e status baseado na média
        if media >= 7:
            status = "✅ APROVADO"
            cor_status = "#27ae60"  # Verde
            cor_media = "#2ecc71"   # Verde claro
        else:
            status = "❌ REPROVADO"
            cor_status = "#e74c3c"  # Vermelho
            cor_media = "#c0392b"   # Vermelho escuro
        
        # Atualizar labels
        self.result_label.config(text=status, fg=cor_status)
        self.media_label.config(text=f"Média: {media_arredondada}", fg=cor_media)
        
        # Mostrar card de resultado
        self.result_card.pack(fill='x', pady=10)
        
        # Animar o botão
        self.animate_button()
    
    def animate_button(self):
        """Animação do botão após cálculo"""
        original_text = self.calculate_btn['text']
        self.calculate_btn.config(text="✅ Calculado!")
        self.root.after(1000, lambda: self.calculate_btn.config(text=original_text))

def main():
    root = tk.Tk()
    app = CalculadoraMedia(root)
    root.mainloop()

if __name__ == "__main__":
    main()
