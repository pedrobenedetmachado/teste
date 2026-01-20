palavras = ('programar', 'lingua', 'python', 'curso', 'gratis', 'estudar', 'trabalhar', 'praticar'
            'mercado', 'futuro')
for p in palavras:
    print(f'Na palavra {p} temos ')
    for letra in p:
        if letra.lower() in 'aeiou':
            print(letra, end= ' ')