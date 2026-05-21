import re

def validar_cpf(cpf: str) -> bool:
    # Remove tudo que não for número
    cpf = re.sub(r'\D', '', cpf)

    # CPF precisa ter 11 dígitos
    if len(cpf) != 11:
        return False

    # Evita CPFs com todos os números iguais (ex: 11111111111)
    if cpf == cpf[0] * 11:
        return False

    # Validação do primeiro dígito
    soma = 0
    for i in range(9):
        soma += int(cpf[i]) * (10 - i)

    resto = (soma * 10) % 11
    if resto == 10:
        resto = 0

    if resto != int(cpf[9]):
        return False

    # Validação do segundo dígito
    soma = 0
    for i in range(10):
        soma += int(cpf[i]) * (11 - i)

    resto = (soma * 10) % 11
    if resto == 10:
        resto = 0

    if resto != int(cpf[10]):
        return False

    return True



def validar_telefone(telefone: str) -> bool:
    # Remove tudo que não for número
    telefone = re.sub(r'\D', '', telefone)

    # Precisa ter entre 10 e 11 dígitos (fixo ou celular)
    if len(telefone) not in [10, 11]:
        return False

    # DDD não pode começar com 0
    ddd = telefone[:2]
    if ddd.startswith('0'):
        return False

    # Se for celular (11 dígitos), precisa começar com 9 após DDD
    if len(telefone) == 11:
        if telefone[2] != '9':
            return False

    return True