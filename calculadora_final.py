import tkinter as tk
from tkinter import messagebox

def calcular_media():
    try:
        # Obter valores dos campos
        nota1_str = entrada_nota1.get().strip()
        nota2_str = entrada_nota2.get().strip()
        
        # Verificar se os campos não estão vazios
        if not nota1_str or not nota2_str:
            messagebox.showwarning("Atenção", "Por favor, preencha ambas as notas!")
            return
        
        # Converter para números
        nota1 = float(nota1_str)
        nota2 = float(nota2_str)
        
        # Verificar se as notas estão entre 0 e 10
        if not (0 <= nota1 <= 10) or not (0 <= nota2 <= 10):
            messagebox.showerror("Erro", "As notas devem estar entre 0 e 10!")
            return
        
        # Calcular a média
        media = (nota1 + nota2) / 2
        media_arredondada = round(media, 2)
        
        # Mostrar resultado
        resultado_texto = f"Média: {media_arredondada}"
        if media >= 7:
            status = "✅ APROVADO"
            cor = "green"
        else:
            status = "❌ REPROVADO"
            cor = "red"
        
        # Atualizar os labels
        label_resultado.config(text=resultado_texto, fg=cor)
        label_status.config(text=status, fg=cor)
        
        # Mostrar mensagem de confirmação
        messagebox.showinfo("Resultado", f"Nota 1: {nota1}\nNota 2: {nota2}\nMédia: {media_arredondada}\nStatus: {status}")
        
    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira apenas números válidos!")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {str(e)}")

# Criar a janela principal
janela = tk.Tk()
janela.title("Calculadora de Média")
janela.geometry("400x450")
janela.configure(bg='#f0f0f0')

# Título
titulo = tk.Label(janela, 
                 text="📊 Calculadora de Média",
                 font=('Arial', 20, 'bold'),
                 bg='#f0f0f0',
                 fg='#2c3e50')
titulo.pack(pady=20)

# Frame principal
frame_principal = tk.Frame(janela, bg='#f0f0f0')
frame_principal.pack(pady=20, padx=20, fill='both', expand=True)

# Card de entrada
card_entrada = tk.Frame(frame_principal, bg='white', relief='raised', bd=2)
card_entrada.pack(fill='x', pady=10)

# Título do card
tk.Label(card_entrada, 
        text="Insira as Notas",
        font=('Arial', 14, 'bold'),
        bg='white',
        fg='#2c3e50').pack(pady=15)

# Campo Nota 1
tk.Label(card_entrada, 
        text="Primeira Nota:",
        font=('Arial', 12),
        bg='white',
        fg='#34495e').pack(anchor='w', padx=20, pady=(10, 5))

entrada_nota1 = tk.Entry(card_entrada, 
                        font=('Arial', 14),
                        width=20,
                        justify='center',
                        relief='solid',
                        bd=2)
entrada_nota1.pack(pady=(0, 10), padx=20)

# Campo Nota 2
tk.Label(card_entrada, 
        text="Segunda Nota:",
        font=('Arial', 12),
        bg='white',
        fg='#34495e').pack(anchor='w', padx=20, pady=(10, 5))

entrada_nota2 = tk.Entry(card_entrada, 
                        font=('Arial', 14),
                        width=20,
                        justify='center',
                        relief='solid',
                        bd=2)
entrada_nota2.pack(pady=(0, 20), padx=20)

# Botão de cálculo
botao_calcular = tk.Button(card_entrada,
                          text="🧮 Calcular Média",
                          font=('Arial', 14, 'bold'),
                          bg='#3498db',
                          fg='white',
                          relief='raised',
                          bd=3,
                          command=calcular_media,
                          padx=20,
                          pady=10)
botao_calcular.pack(pady=20)

# Card de resultado
card_resultado = tk.Frame(frame_principal, bg='white', relief='raised', bd=2)
card_resultado.pack(fill='x', pady=10)

# Labels de resultado
label_resultado = tk.Label(card_resultado,
                          text="",
                          font=('Arial', 16, 'bold'),
                          bg='white',
                          fg='#2c3e50')
label_resultado.pack(pady=20)

label_status = tk.Label(card_resultado,
                       text="",
                       font=('Arial', 14),
                       bg='white',
                       fg='#7f8c8d')
label_status.pack(pady=(0, 20))

# Bind Enter key
janela.bind('<Return>', lambda e: calcular_media())

# Instruções
instrucoes = tk.Label(janela,
                     text="💡 Digite as notas e pressione Enter ou clique em Calcular",
                     font=('Arial', 10),
                     bg='#f0f0f0',
                     fg='#7f8c8d')
instrucoes.pack(pady=10)

# Iniciar a aplicação
print("Iniciando calculadora...")
print("Se a janela não aparecer, verifique se o Python está instalado corretamente.")
janela.mainloop()
