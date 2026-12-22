simbolos = ('0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F') #lista de simbolos, os restos existentes

bases_suportadas = (2, 8, 10, 16)

# AQUI É DECIMAL PARA BASE ↓
def decimal_para_base(numero, base):
    if numero == 0:
        return "0" #se o numero for 0, vai parar aqui e retornar 0
    restos = []
    while numero > 0:
        resto = numero % base #numero diividido pela base, o resto da divisao
        restos.append(simbolos[resto]) # append adicina o resto no final da lista restos, o numero resto é uma posiçao dentro da turpa simbolos
        numero = numero // base # se o numero comecou como 5038 que divide por 2, o resto 0 é guardado na lista restos, o novo numero dessa nova volta vira 2519 e se repete ENQUANTO

    restos = "".join(map(str, restos[::-1])) # o restos[::-1] faz a lista (restos) virar ao contrario, o (map(str transforma os numeros em string, o "".join cola tudo sem espaço

    return restos #aqui retorna tudo, após calcular todos os restos, inverter a ordem e tirar os espaços

#AQUI DE BASE PARA DECIMAL ↓
def base_para_decimal(texto, base):
    total = 0 # aqui fica guardado o valor total depois de toda as contas
    for i in range(len(texto)): # aqui conta a posiçao dos numeros de esquerda para direita, i é a posiçao atual a cada volta atualiza
        valor = (simbolos.index(texto[i])) # O (texto[i]) pega a caractere da posiçao e o .index verifica qual numero/letra ele é na tupla simbolos
        expoente = len(texto) - 1 - i # len(texto) é a quantidade de caractere, - 1 e - i que é o numero da volta atual.
        total = total + (valor * base ** expoente) # aqui nos parenteses multiplica tudo e depois soma, EX: 1 * 16 ** 3
    return total

#AQUI PARA VERIFICAR OS VALORES VALIDOS ↓
def valor_valido(texto, base):
    if texto == '':
        return False
    permitidos = simbolos[:base]
    for caractere in texto:
        if caractere not in permitidos:
            return False
    return True

#AQUI PARA CONVERTER ↓
def converter(texto, base_origem, base_destino):
    if base_origem not in bases_suportadas or base_destino not in bases_suportadas:
        raise ValueError('Valor nao suportado')
    if not valor_valido(texto, base_origem):
        raise ValueError('Valor invalido')
    decimal = base_para_decimal(texto, base_origem)
    resultado = decimal_para_base(decimal, base_destino)
    return resultado


