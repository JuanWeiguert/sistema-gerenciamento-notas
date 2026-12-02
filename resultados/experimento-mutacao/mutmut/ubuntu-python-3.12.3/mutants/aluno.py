import unicodedata


from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict
mutants_x_calcular_media__mutmut: MutantDict = {}  # type: ignore # mutmut generated

@_mutmut_mutated(mutants_x_calcular_media__mutmut)
def calcular_media(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_orig(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_1(nota1, nota2, nota3):

    if nota1 is None or nota2 is None and nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_2(nota1, nota2, nota3):

    if nota1 is None and nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_3(nota1, nota2, nota3):

    if nota1 is not None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_4(nota1, nota2, nota3):

    if nota1 is None or nota2 is not None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_5(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is not None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_6(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError(None)

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_7(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("XXNota inválida. Nenhuma das notas pode ser None.XX")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_8(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("nota inválida. nenhuma das notas pode ser none.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_9(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("NOTA INVÁLIDA. NENHUMA DAS NOTAS PODE SER NONE.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_10(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_11(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(None):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_12(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError(None)
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_13(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("XXNota inválida. Todas as notas devem ser números.XX")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_14(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("nota inválida. todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_15(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("NOTA INVÁLIDA. TODAS AS NOTAS DEVEM SER NÚMEROS.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_16(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 and nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_17(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 and nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_18(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 and nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_19(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 and nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_20(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 and nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_21(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 <= 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_22(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 1 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_23(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 >= 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_24(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 11 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_25(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 <= 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_26(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 1 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_27(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 >= 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_28(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 11 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_29(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 <= 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_30(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 1 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_31(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 >= 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_32(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 11:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_33(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError(None)

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_34(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("XXNota inválida. Todas as notas devem estar entre 0 e 10.XX")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_35(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("nota inválida. todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_36(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("NOTA INVÁLIDA. TODAS AS NOTAS DEVEM ESTAR ENTRE 0 E 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_37(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = None
    media = soma / 3

    return media

def x_calcular_media__mutmut_38(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 - nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_39(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 - nota2 + nota3
    media = soma / 3

    return media

def x_calcular_media__mutmut_40(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = None

    return media

def x_calcular_media__mutmut_41(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma * 3

    return media

def x_calcular_media__mutmut_42(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 4

    return media

mutants_x_calcular_media__mutmut['_mutmut_orig'] = x_calcular_media__mutmut_orig # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_1'] = x_calcular_media__mutmut_1 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_2'] = x_calcular_media__mutmut_2 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_3'] = x_calcular_media__mutmut_3 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_4'] = x_calcular_media__mutmut_4 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_5'] = x_calcular_media__mutmut_5 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_6'] = x_calcular_media__mutmut_6 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_7'] = x_calcular_media__mutmut_7 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_8'] = x_calcular_media__mutmut_8 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_9'] = x_calcular_media__mutmut_9 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_10'] = x_calcular_media__mutmut_10 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_11'] = x_calcular_media__mutmut_11 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_12'] = x_calcular_media__mutmut_12 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_13'] = x_calcular_media__mutmut_13 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_14'] = x_calcular_media__mutmut_14 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_15'] = x_calcular_media__mutmut_15 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_16'] = x_calcular_media__mutmut_16 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_17'] = x_calcular_media__mutmut_17 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_18'] = x_calcular_media__mutmut_18 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_19'] = x_calcular_media__mutmut_19 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_20'] = x_calcular_media__mutmut_20 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_21'] = x_calcular_media__mutmut_21 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_22'] = x_calcular_media__mutmut_22 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_23'] = x_calcular_media__mutmut_23 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_24'] = x_calcular_media__mutmut_24 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_25'] = x_calcular_media__mutmut_25 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_26'] = x_calcular_media__mutmut_26 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_27'] = x_calcular_media__mutmut_27 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_28'] = x_calcular_media__mutmut_28 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_29'] = x_calcular_media__mutmut_29 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_30'] = x_calcular_media__mutmut_30 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_31'] = x_calcular_media__mutmut_31 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_32'] = x_calcular_media__mutmut_32 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_33'] = x_calcular_media__mutmut_33 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_34'] = x_calcular_media__mutmut_34 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_35'] = x_calcular_media__mutmut_35 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_36'] = x_calcular_media__mutmut_36 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_37'] = x_calcular_media__mutmut_37 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_38'] = x_calcular_media__mutmut_38 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_39'] = x_calcular_media__mutmut_39 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_40'] = x_calcular_media__mutmut_40 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_41'] = x_calcular_media__mutmut_41 # type: ignore # mutmut generated
mutants_x_calcular_media__mutmut['x_calcular_media__mutmut_42'] = x_calcular_media__mutmut_42 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_normalizar_nome__mutmut)
def normalizar_nome(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_orig(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_1(nome):
    nome = None
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_2(nome):
    nome = unicodedata.normalize(None, nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_3(nome):
    nome = unicodedata.normalize("NFD", None)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_4(nome):
    nome = unicodedata.normalize(nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_5(nome):
    nome = unicodedata.normalize("NFD", )
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_6(nome):
    nome = unicodedata.normalize("XXNFDXX", nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_7(nome):
    nome = unicodedata.normalize("nfd", nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_8(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = None
    return nome.strip().lower()


def x_normalizar_nome__mutmut_9(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = "".join(
        None
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_10(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = "XXXX".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_11(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(None) != "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_12(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) == "Mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_13(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "XXMnXX"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_14(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "mn"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_15(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "MN"
    )
    return nome.strip().lower()


def x_normalizar_nome__mutmut_16(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().upper()

mutants_x_normalizar_nome__mutmut['_mutmut_orig'] = x_normalizar_nome__mutmut_orig # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_1'] = x_normalizar_nome__mutmut_1 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_2'] = x_normalizar_nome__mutmut_2 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_3'] = x_normalizar_nome__mutmut_3 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_4'] = x_normalizar_nome__mutmut_4 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_5'] = x_normalizar_nome__mutmut_5 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_6'] = x_normalizar_nome__mutmut_6 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_7'] = x_normalizar_nome__mutmut_7 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_8'] = x_normalizar_nome__mutmut_8 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_9'] = x_normalizar_nome__mutmut_9 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_10'] = x_normalizar_nome__mutmut_10 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_11'] = x_normalizar_nome__mutmut_11 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_12'] = x_normalizar_nome__mutmut_12 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_13'] = x_normalizar_nome__mutmut_13 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_14'] = x_normalizar_nome__mutmut_14 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_15'] = x_normalizar_nome__mutmut_15 # type: ignore # mutmut generated
mutants_x_normalizar_nome__mutmut['x_normalizar_nome__mutmut_16'] = x_normalizar_nome__mutmut_16 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_validar_nota__mutmut)
def validar_nota(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_orig(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_1(nota):
    
    if nota is not None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_2(nota):
    
    if nota is None:
        raise ValueError(None)

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_3(nota):
    
    if nota is None:
        raise ValueError("XXNota inválida. A nota não pode ser None.XX")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_4(nota):
    
    if nota is None:
        raise ValueError("nota inválida. a nota não pode ser none.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_5(nota):
    
    if nota is None:
        raise ValueError("NOTA INVÁLIDA. A NOTA NÃO PODE SER NONE.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_6(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) or not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_7(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_8(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError(None)

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_9(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("XXNota inválida. A nota não pode ficar vazia.XX")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_10(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("nota inválida. a nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_11(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("NOTA INVÁLIDA. A NOTA NÃO PODE FICAR VAZIA.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_12(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = None
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_13(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(None)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_14(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError(None)

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_15(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("XXNota inválida. A nota deve ser um número.XX")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_16(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("nota inválida. a nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_17(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("NOTA INVÁLIDA. A NOTA DEVE SER UM NÚMERO.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_18(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_19(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError(None)

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_20(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("XXNota inválida. A nota deve ser um número.XX")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_21(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("nota inválida. a nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_22(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("NOTA INVÁLIDA. A NOTA DEVE SER UM NÚMERO.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_23(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 and nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_24(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota <= 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_25(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 1 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_26(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota >= 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_27(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 11:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_28(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError(None)

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_29(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("XXNota inválida. A nota deve estar entre 0 e 10.XX")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_30(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("nota inválida. a nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_31(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("NOTA INVÁLIDA. A NOTA DEVE ESTAR ENTRE 0 E 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_32(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(None, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_33(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, None) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_34(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_35(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, ) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_36(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 2) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_37(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) == nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_38(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError(None)


def x_validar_nota__mutmut_39(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("XXNota inválida. A nota deve ter no máximo uma casa decimal.XX")


def x_validar_nota__mutmut_40(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("nota inválida. a nota deve ter no máximo uma casa decimal.")


def x_validar_nota__mutmut_41(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("NOTA INVÁLIDA. A NOTA DEVE TER NO MÁXIMO UMA CASA DECIMAL.")

mutants_x_validar_nota__mutmut['_mutmut_orig'] = x_validar_nota__mutmut_orig # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_1'] = x_validar_nota__mutmut_1 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_2'] = x_validar_nota__mutmut_2 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_3'] = x_validar_nota__mutmut_3 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_4'] = x_validar_nota__mutmut_4 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_5'] = x_validar_nota__mutmut_5 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_6'] = x_validar_nota__mutmut_6 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_7'] = x_validar_nota__mutmut_7 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_8'] = x_validar_nota__mutmut_8 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_9'] = x_validar_nota__mutmut_9 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_10'] = x_validar_nota__mutmut_10 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_11'] = x_validar_nota__mutmut_11 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_12'] = x_validar_nota__mutmut_12 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_13'] = x_validar_nota__mutmut_13 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_14'] = x_validar_nota__mutmut_14 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_15'] = x_validar_nota__mutmut_15 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_16'] = x_validar_nota__mutmut_16 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_17'] = x_validar_nota__mutmut_17 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_18'] = x_validar_nota__mutmut_18 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_19'] = x_validar_nota__mutmut_19 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_20'] = x_validar_nota__mutmut_20 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_21'] = x_validar_nota__mutmut_21 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_22'] = x_validar_nota__mutmut_22 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_23'] = x_validar_nota__mutmut_23 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_24'] = x_validar_nota__mutmut_24 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_25'] = x_validar_nota__mutmut_25 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_26'] = x_validar_nota__mutmut_26 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_27'] = x_validar_nota__mutmut_27 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_28'] = x_validar_nota__mutmut_28 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_29'] = x_validar_nota__mutmut_29 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_30'] = x_validar_nota__mutmut_30 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_31'] = x_validar_nota__mutmut_31 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_32'] = x_validar_nota__mutmut_32 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_33'] = x_validar_nota__mutmut_33 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_34'] = x_validar_nota__mutmut_34 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_35'] = x_validar_nota__mutmut_35 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_36'] = x_validar_nota__mutmut_36 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_37'] = x_validar_nota__mutmut_37 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_38'] = x_validar_nota__mutmut_38 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_39'] = x_validar_nota__mutmut_39 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_40'] = x_validar_nota__mutmut_40 # type: ignore # mutmut generated
mutants_x_validar_nota__mutmut['x_validar_nota__mutmut_41'] = x_validar_nota__mutmut_41 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_validar_nome__mutmut)
def validar_nome(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_orig(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_1(nome):
    
    if isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_2(nome):
    
    if not isinstance(nome, str):
        raise ValueError(None)
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_3(nome):
    
    if not isinstance(nome, str):
        raise ValueError("XXNome inválido. O nome deve ser uma string.XX")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_4(nome):
    
    if not isinstance(nome, str):
        raise ValueError("nome inválido. o nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_5(nome):
    
    if not isinstance(nome, str):
        raise ValueError("NOME INVÁLIDO. O NOME DEVE SER UMA STRING.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_6(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_7(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError(None)

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_8(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("XXNome inválido. O nome não pode estar vazio.XX")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_9(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("nome inválido. o nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_10(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("NOME INVÁLIDO. O NOME NÃO PODE ESTAR VAZIO.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_11(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError(None)

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_12(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("XXNome inválido. O nome não pode conter apenas números.XX")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_13(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("nome inválido. o nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_14(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("NOME INVÁLIDO. O NOME NÃO PODE CONTER APENAS NÚMEROS.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_15(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) >= 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_16(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 51:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_17(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError(None)


def x_validar_nome__mutmut_18(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("XXNome inválido. O nome não pode ter mais de 50 caracteres.XX")


def x_validar_nome__mutmut_19(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("nome inválido. o nome não pode ter mais de 50 caracteres.")


def x_validar_nome__mutmut_20(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("NOME INVÁLIDO. O NOME NÃO PODE TER MAIS DE 50 CARACTERES.")

mutants_x_validar_nome__mutmut['_mutmut_orig'] = x_validar_nome__mutmut_orig # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_1'] = x_validar_nome__mutmut_1 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_2'] = x_validar_nome__mutmut_2 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_3'] = x_validar_nome__mutmut_3 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_4'] = x_validar_nome__mutmut_4 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_5'] = x_validar_nome__mutmut_5 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_6'] = x_validar_nome__mutmut_6 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_7'] = x_validar_nome__mutmut_7 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_8'] = x_validar_nome__mutmut_8 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_9'] = x_validar_nome__mutmut_9 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_10'] = x_validar_nome__mutmut_10 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_11'] = x_validar_nome__mutmut_11 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_12'] = x_validar_nome__mutmut_12 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_13'] = x_validar_nome__mutmut_13 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_14'] = x_validar_nome__mutmut_14 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_15'] = x_validar_nome__mutmut_15 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_16'] = x_validar_nome__mutmut_16 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_17'] = x_validar_nome__mutmut_17 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_18'] = x_validar_nome__mutmut_18 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_19'] = x_validar_nome__mutmut_19 # type: ignore # mutmut generated
mutants_x_validar_nome__mutmut['x_validar_nome__mutmut_20'] = x_validar_nome__mutmut_20 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_verificar_situacao__mutmut)
def verificar_situacao(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_orig(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_1(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(None)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_2(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = None

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_3(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(None, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_4(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, None, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_5(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, None)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_6(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_7(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_8(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, )

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_9(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media > 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_10(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 8:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_11(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "XXAprovadoXX"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_12(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_13(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "APROVADO"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_14(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media > 5:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_15(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 6:
        return "Recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_16(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "XXRecuperaçãoXX"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_17(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "recuperação"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_18(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "RECUPERAÇÃO"
   
    
    return "Reprovado"


def x_verificar_situacao__mutmut_19(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "XXReprovadoXX"


def x_verificar_situacao__mutmut_20(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "reprovado"


def x_verificar_situacao__mutmut_21(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    media = calcular_media(nota1, nota2, nota3)

    if media >= 7:
        return "Aprovado"
        
    if media >= 5:
        return "Recuperação"
   
    
    return "REPROVADO"

mutants_x_verificar_situacao__mutmut['_mutmut_orig'] = x_verificar_situacao__mutmut_orig # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_1'] = x_verificar_situacao__mutmut_1 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_2'] = x_verificar_situacao__mutmut_2 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_3'] = x_verificar_situacao__mutmut_3 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_4'] = x_verificar_situacao__mutmut_4 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_5'] = x_verificar_situacao__mutmut_5 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_6'] = x_verificar_situacao__mutmut_6 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_7'] = x_verificar_situacao__mutmut_7 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_8'] = x_verificar_situacao__mutmut_8 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_9'] = x_verificar_situacao__mutmut_9 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_10'] = x_verificar_situacao__mutmut_10 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_11'] = x_verificar_situacao__mutmut_11 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_12'] = x_verificar_situacao__mutmut_12 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_13'] = x_verificar_situacao__mutmut_13 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_14'] = x_verificar_situacao__mutmut_14 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_15'] = x_verificar_situacao__mutmut_15 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_16'] = x_verificar_situacao__mutmut_16 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_17'] = x_verificar_situacao__mutmut_17 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_18'] = x_verificar_situacao__mutmut_18 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_19'] = x_verificar_situacao__mutmut_19 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_20'] = x_verificar_situacao__mutmut_20 # type: ignore # mutmut generated
mutants_x_verificar_situacao__mutmut['x_verificar_situacao__mutmut_21'] = x_verificar_situacao__mutmut_21 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_gerar_boletim__mutmut)
def gerar_boletim(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_orig(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_1(nome, nota1, nota2, nota3):

    validar_nome(None)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_2(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(None)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_3(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(None)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_4(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(None)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_5(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = None

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_6(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(None, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_7(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, None, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_8(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, None)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_9(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_10(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_11(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, )

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_12(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = None

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_13(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(None, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_14(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, None, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_15(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, None)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_16(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_17(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_18(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, )

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_19(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = None

    return boletim


def x_gerar_boletim__mutmut_20(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "XXnomeXX": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_21(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "NOME": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_22(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "XXnota1XX": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_23(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "NOTA1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_24(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "XXnota2XX": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_25(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "NOTA2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_26(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "XXnota3XX": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_27(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "NOTA3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_28(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "XXmediaXX": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_29(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "MEDIA": media,
        "situacao": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_30(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "XXsituacaoXX": situacao
    }

    return boletim


def x_gerar_boletim__mutmut_31(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "SITUACAO": situacao
    }

    return boletim

mutants_x_gerar_boletim__mutmut['_mutmut_orig'] = x_gerar_boletim__mutmut_orig # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_1'] = x_gerar_boletim__mutmut_1 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_2'] = x_gerar_boletim__mutmut_2 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_3'] = x_gerar_boletim__mutmut_3 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_4'] = x_gerar_boletim__mutmut_4 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_5'] = x_gerar_boletim__mutmut_5 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_6'] = x_gerar_boletim__mutmut_6 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_7'] = x_gerar_boletim__mutmut_7 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_8'] = x_gerar_boletim__mutmut_8 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_9'] = x_gerar_boletim__mutmut_9 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_10'] = x_gerar_boletim__mutmut_10 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_11'] = x_gerar_boletim__mutmut_11 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_12'] = x_gerar_boletim__mutmut_12 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_13'] = x_gerar_boletim__mutmut_13 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_14'] = x_gerar_boletim__mutmut_14 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_15'] = x_gerar_boletim__mutmut_15 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_16'] = x_gerar_boletim__mutmut_16 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_17'] = x_gerar_boletim__mutmut_17 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_18'] = x_gerar_boletim__mutmut_18 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_19'] = x_gerar_boletim__mutmut_19 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_20'] = x_gerar_boletim__mutmut_20 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_21'] = x_gerar_boletim__mutmut_21 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_22'] = x_gerar_boletim__mutmut_22 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_23'] = x_gerar_boletim__mutmut_23 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_24'] = x_gerar_boletim__mutmut_24 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_25'] = x_gerar_boletim__mutmut_25 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_26'] = x_gerar_boletim__mutmut_26 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_27'] = x_gerar_boletim__mutmut_27 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_28'] = x_gerar_boletim__mutmut_28 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_29'] = x_gerar_boletim__mutmut_29 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_30'] = x_gerar_boletim__mutmut_30 # type: ignore # mutmut generated
mutants_x_gerar_boletim__mutmut['x_gerar_boletim__mutmut_31'] = x_gerar_boletim__mutmut_31 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_adicionar_aluno__mutmut)
def adicionar_aluno(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_orig(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_1(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(None)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_2(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(None)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_3(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(None)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_4(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(None)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_5(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(None, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_6(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, None) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_7(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_8(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, ) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_9(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_10(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError(None)
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_11(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("XXAluno já existe na lista.XX")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_12(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_13(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("ALUNO JÁ EXISTE NA LISTA.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_14(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = None

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_15(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(None, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_16(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, None, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_17(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, None, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_18(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, None)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_19(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_20(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_21(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_22(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, )

    lista_alunos.append(boletim)

    return lista_alunos


def x_adicionar_aluno__mutmut_23(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(None)

    return lista_alunos

mutants_x_adicionar_aluno__mutmut['_mutmut_orig'] = x_adicionar_aluno__mutmut_orig # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_1'] = x_adicionar_aluno__mutmut_1 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_2'] = x_adicionar_aluno__mutmut_2 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_3'] = x_adicionar_aluno__mutmut_3 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_4'] = x_adicionar_aluno__mutmut_4 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_5'] = x_adicionar_aluno__mutmut_5 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_6'] = x_adicionar_aluno__mutmut_6 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_7'] = x_adicionar_aluno__mutmut_7 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_8'] = x_adicionar_aluno__mutmut_8 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_9'] = x_adicionar_aluno__mutmut_9 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_10'] = x_adicionar_aluno__mutmut_10 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_11'] = x_adicionar_aluno__mutmut_11 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_12'] = x_adicionar_aluno__mutmut_12 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_13'] = x_adicionar_aluno__mutmut_13 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_14'] = x_adicionar_aluno__mutmut_14 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_15'] = x_adicionar_aluno__mutmut_15 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_16'] = x_adicionar_aluno__mutmut_16 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_17'] = x_adicionar_aluno__mutmut_17 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_18'] = x_adicionar_aluno__mutmut_18 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_19'] = x_adicionar_aluno__mutmut_19 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_20'] = x_adicionar_aluno__mutmut_20 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_21'] = x_adicionar_aluno__mutmut_21 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_22'] = x_adicionar_aluno__mutmut_22 # type: ignore # mutmut generated
mutants_x_adicionar_aluno__mutmut['x_adicionar_aluno__mutmut_23'] = x_adicionar_aluno__mutmut_23 # type: ignore # mutmut generated
mutants_x_buscar_aluno__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_buscar_aluno__mutmut)
def buscar_aluno(lista_alunos, nome):
    
    validar_nome(nome)

    nome_busca = normalizar_nome(nome)

    for aluno in lista_alunos:

        if normalizar_nome(aluno["nome"]) == nome_busca:
            return aluno 

    return None


def x_buscar_aluno__mutmut_orig(lista_alunos, nome):
    
    validar_nome(nome)

    nome_busca = normalizar_nome(nome)

    for aluno in lista_alunos:

        if normalizar_nome(aluno["nome"]) == nome_busca:
            return aluno 

    return None


def x_buscar_aluno__mutmut_1(lista_alunos, nome):
    
    validar_nome(None)

    nome_busca = normalizar_nome(nome)

    for aluno in lista_alunos:

        if normalizar_nome(aluno["nome"]) == nome_busca:
            return aluno 

    return None


def x_buscar_aluno__mutmut_2(lista_alunos, nome):
    
    validar_nome(nome)

    nome_busca = None

    for aluno in lista_alunos:

        if normalizar_nome(aluno["nome"]) == nome_busca:
            return aluno 

    return None


def x_buscar_aluno__mutmut_3(lista_alunos, nome):
    
    validar_nome(nome)

    nome_busca = normalizar_nome(None)

    for aluno in lista_alunos:

        if normalizar_nome(aluno["nome"]) == nome_busca:
            return aluno 

    return None


def x_buscar_aluno__mutmut_4(lista_alunos, nome):
    
    validar_nome(nome)

    nome_busca = normalizar_nome(nome)

    for aluno in lista_alunos:

        if normalizar_nome(None) == nome_busca:
            return aluno 

    return None


def x_buscar_aluno__mutmut_5(lista_alunos, nome):
    
    validar_nome(nome)

    nome_busca = normalizar_nome(nome)

    for aluno in lista_alunos:

        if normalizar_nome(aluno["XXnomeXX"]) == nome_busca:
            return aluno 

    return None


def x_buscar_aluno__mutmut_6(lista_alunos, nome):
    
    validar_nome(nome)

    nome_busca = normalizar_nome(nome)

    for aluno in lista_alunos:

        if normalizar_nome(aluno["NOME"]) == nome_busca:
            return aluno 

    return None


def x_buscar_aluno__mutmut_7(lista_alunos, nome):
    
    validar_nome(nome)

    nome_busca = normalizar_nome(nome)

    for aluno in lista_alunos:

        if normalizar_nome(aluno["nome"]) != nome_busca:
            return aluno 

    return None

mutants_x_buscar_aluno__mutmut['_mutmut_orig'] = x_buscar_aluno__mutmut_orig # type: ignore # mutmut generated
mutants_x_buscar_aluno__mutmut['x_buscar_aluno__mutmut_1'] = x_buscar_aluno__mutmut_1 # type: ignore # mutmut generated
mutants_x_buscar_aluno__mutmut['x_buscar_aluno__mutmut_2'] = x_buscar_aluno__mutmut_2 # type: ignore # mutmut generated
mutants_x_buscar_aluno__mutmut['x_buscar_aluno__mutmut_3'] = x_buscar_aluno__mutmut_3 # type: ignore # mutmut generated
mutants_x_buscar_aluno__mutmut['x_buscar_aluno__mutmut_4'] = x_buscar_aluno__mutmut_4 # type: ignore # mutmut generated
mutants_x_buscar_aluno__mutmut['x_buscar_aluno__mutmut_5'] = x_buscar_aluno__mutmut_5 # type: ignore # mutmut generated
mutants_x_buscar_aluno__mutmut['x_buscar_aluno__mutmut_6'] = x_buscar_aluno__mutmut_6 # type: ignore # mutmut generated
mutants_x_buscar_aluno__mutmut['x_buscar_aluno__mutmut_7'] = x_buscar_aluno__mutmut_7 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_remover_aluno__mutmut)
def remover_aluno(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("Aluno não encontrado na lista.")


def x_remover_aluno__mutmut_orig(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("Aluno não encontrado na lista.")


def x_remover_aluno__mutmut_1(lista_alunos, nome):
   
    validar_nome(None)
  
    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("Aluno não encontrado na lista.")


def x_remover_aluno__mutmut_2(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = None

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("Aluno não encontrado na lista.")


def x_remover_aluno__mutmut_3(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(None, nome)

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("Aluno não encontrado na lista.")


def x_remover_aluno__mutmut_4(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(lista_alunos, None)

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("Aluno não encontrado na lista.")


def x_remover_aluno__mutmut_5(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(nome)

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("Aluno não encontrado na lista.")


def x_remover_aluno__mutmut_6(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(lista_alunos, )

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("Aluno não encontrado na lista.")


def x_remover_aluno__mutmut_7(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("Aluno não encontrado na lista.")


def x_remover_aluno__mutmut_8(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is not None:
        lista_alunos.remove(None)
        return aluno

    else:
     raise ValueError("Aluno não encontrado na lista.")


def x_remover_aluno__mutmut_9(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError(None)


def x_remover_aluno__mutmut_10(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("XXAluno não encontrado na lista.XX")


def x_remover_aluno__mutmut_11(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("aluno não encontrado na lista.")


def x_remover_aluno__mutmut_12(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("ALUNO NÃO ENCONTRADO NA LISTA.")

mutants_x_remover_aluno__mutmut['_mutmut_orig'] = x_remover_aluno__mutmut_orig # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_1'] = x_remover_aluno__mutmut_1 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_2'] = x_remover_aluno__mutmut_2 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_3'] = x_remover_aluno__mutmut_3 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_4'] = x_remover_aluno__mutmut_4 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_5'] = x_remover_aluno__mutmut_5 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_6'] = x_remover_aluno__mutmut_6 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_7'] = x_remover_aluno__mutmut_7 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_8'] = x_remover_aluno__mutmut_8 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_9'] = x_remover_aluno__mutmut_9 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_10'] = x_remover_aluno__mutmut_10 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_11'] = x_remover_aluno__mutmut_11 # type: ignore # mutmut generated
mutants_x_remover_aluno__mutmut['x_remover_aluno__mutmut_12'] = x_remover_aluno__mutmut_12 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_atualizar_notas__mutmut)
def atualizar_notas(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_orig(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_1(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(None)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_2(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = None

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_3(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(None, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_4(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, None)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_5(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_6(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, )

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_7(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is not None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_8(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(None)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_9(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = None
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_10(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["XXnota1XX"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_11(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["NOTA1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_12(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = None
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_13(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["XXnota2XX"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_14(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["NOTA2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_15(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = None
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_16(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["XXnota3XX"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_17(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["NOTA3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_18(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = None
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_19(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["XXmediaXX"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_20(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["MEDIA"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_21(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(None, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_22(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, None, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_23(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, None)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_24(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_25(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_26(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, )
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_27(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = None

    return aluno


def x_atualizar_notas__mutmut_28(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["XXsituacaoXX"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_29(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["SITUACAO"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_30(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(None, nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_31(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, None, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_32(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, None)

    return aluno


def x_atualizar_notas__mutmut_33(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota2, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_34(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota3)

    return aluno


def x_atualizar_notas__mutmut_35(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, )

    return aluno

mutants_x_atualizar_notas__mutmut['_mutmut_orig'] = x_atualizar_notas__mutmut_orig # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_1'] = x_atualizar_notas__mutmut_1 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_2'] = x_atualizar_notas__mutmut_2 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_3'] = x_atualizar_notas__mutmut_3 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_4'] = x_atualizar_notas__mutmut_4 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_5'] = x_atualizar_notas__mutmut_5 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_6'] = x_atualizar_notas__mutmut_6 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_7'] = x_atualizar_notas__mutmut_7 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_8'] = x_atualizar_notas__mutmut_8 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_9'] = x_atualizar_notas__mutmut_9 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_10'] = x_atualizar_notas__mutmut_10 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_11'] = x_atualizar_notas__mutmut_11 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_12'] = x_atualizar_notas__mutmut_12 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_13'] = x_atualizar_notas__mutmut_13 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_14'] = x_atualizar_notas__mutmut_14 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_15'] = x_atualizar_notas__mutmut_15 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_16'] = x_atualizar_notas__mutmut_16 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_17'] = x_atualizar_notas__mutmut_17 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_18'] = x_atualizar_notas__mutmut_18 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_19'] = x_atualizar_notas__mutmut_19 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_20'] = x_atualizar_notas__mutmut_20 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_21'] = x_atualizar_notas__mutmut_21 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_22'] = x_atualizar_notas__mutmut_22 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_23'] = x_atualizar_notas__mutmut_23 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_24'] = x_atualizar_notas__mutmut_24 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_25'] = x_atualizar_notas__mutmut_25 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_26'] = x_atualizar_notas__mutmut_26 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_27'] = x_atualizar_notas__mutmut_27 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_28'] = x_atualizar_notas__mutmut_28 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_29'] = x_atualizar_notas__mutmut_29 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_30'] = x_atualizar_notas__mutmut_30 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_31'] = x_atualizar_notas__mutmut_31 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_32'] = x_atualizar_notas__mutmut_32 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_33'] = x_atualizar_notas__mutmut_33 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_34'] = x_atualizar_notas__mutmut_34 # type: ignore # mutmut generated
mutants_x_atualizar_notas__mutmut['x_atualizar_notas__mutmut_35'] = x_atualizar_notas__mutmut_35 # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_calcular_media_geral_da_turma__mutmut)
def calcular_media_geral_da_turma(lista_alunos):

    if len(lista_alunos) == 0:
        return 0  
 
    soma = 0

    for aluno in lista_alunos:

        soma = soma + aluno["media"]  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_orig(lista_alunos):

    if len(lista_alunos) == 0:
        return 0  
 
    soma = 0

    for aluno in lista_alunos:

        soma = soma + aluno["media"]  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_1(lista_alunos):

    if len(lista_alunos) != 0:
        return 0  
 
    soma = 0

    for aluno in lista_alunos:

        soma = soma + aluno["media"]  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_2(lista_alunos):

    if len(lista_alunos) == 1:
        return 0  
 
    soma = 0

    for aluno in lista_alunos:

        soma = soma + aluno["media"]  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_3(lista_alunos):

    if len(lista_alunos) == 0:
        return 1  
 
    soma = 0

    for aluno in lista_alunos:

        soma = soma + aluno["media"]  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_4(lista_alunos):

    if len(lista_alunos) == 0:
        return 0  
 
    soma = None

    for aluno in lista_alunos:

        soma = soma + aluno["media"]  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_5(lista_alunos):

    if len(lista_alunos) == 0:
        return 0  
 
    soma = 1

    for aluno in lista_alunos:

        soma = soma + aluno["media"]  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_6(lista_alunos):

    if len(lista_alunos) == 0:
        return 0  
 
    soma = 0

    for aluno in lista_alunos:

        soma = None  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_7(lista_alunos):

    if len(lista_alunos) == 0:
        return 0  
 
    soma = 0

    for aluno in lista_alunos:

        soma = soma - aluno["media"]  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_8(lista_alunos):

    if len(lista_alunos) == 0:
        return 0  
 
    soma = 0

    for aluno in lista_alunos:

        soma = soma + aluno["XXmediaXX"]  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_9(lista_alunos):

    if len(lista_alunos) == 0:
        return 0  
 
    soma = 0

    for aluno in lista_alunos:

        soma = soma + aluno["MEDIA"]  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_10(lista_alunos):

    if len(lista_alunos) == 0:
        return 0  
 
    soma = 0

    for aluno in lista_alunos:

        soma = soma + aluno["media"]  

    media_geral = None  
    return media_geral  


def x_calcular_media_geral_da_turma__mutmut_11(lista_alunos):

    if len(lista_alunos) == 0:
        return 0  
 
    soma = 0

    for aluno in lista_alunos:

        soma = soma + aluno["media"]  

    media_geral = soma * len(lista_alunos)  
    return media_geral  

mutants_x_calcular_media_geral_da_turma__mutmut['_mutmut_orig'] = x_calcular_media_geral_da_turma__mutmut_orig # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut['x_calcular_media_geral_da_turma__mutmut_1'] = x_calcular_media_geral_da_turma__mutmut_1 # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut['x_calcular_media_geral_da_turma__mutmut_2'] = x_calcular_media_geral_da_turma__mutmut_2 # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut['x_calcular_media_geral_da_turma__mutmut_3'] = x_calcular_media_geral_da_turma__mutmut_3 # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut['x_calcular_media_geral_da_turma__mutmut_4'] = x_calcular_media_geral_da_turma__mutmut_4 # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut['x_calcular_media_geral_da_turma__mutmut_5'] = x_calcular_media_geral_da_turma__mutmut_5 # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut['x_calcular_media_geral_da_turma__mutmut_6'] = x_calcular_media_geral_da_turma__mutmut_6 # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut['x_calcular_media_geral_da_turma__mutmut_7'] = x_calcular_media_geral_da_turma__mutmut_7 # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut['x_calcular_media_geral_da_turma__mutmut_8'] = x_calcular_media_geral_da_turma__mutmut_8 # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut['x_calcular_media_geral_da_turma__mutmut_9'] = x_calcular_media_geral_da_turma__mutmut_9 # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut['x_calcular_media_geral_da_turma__mutmut_10'] = x_calcular_media_geral_da_turma__mutmut_10 # type: ignore # mutmut generated
mutants_x_calcular_media_geral_da_turma__mutmut['x_calcular_media_geral_da_turma__mutmut_11'] = x_calcular_media_geral_da_turma__mutmut_11 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_contar_situacoes_da_turma__mutmut)
def contar_situacoes_da_turma(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_orig(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_1(lista_alunos):

    resultado = None

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_2(lista_alunos):

    resultado = {
        "XXAprovadoXX": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_3(lista_alunos):

    resultado = {
        "aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_4(lista_alunos):

    resultado = {
        "APROVADO": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_5(lista_alunos):

    resultado = {
        "Aprovado": 1,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_6(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "XXRecuperaçãoXX": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_7(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_8(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "RECUPERAÇÃO": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_9(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 1,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_10(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "XXReprovadoXX": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_11(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_12(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "REPROVADO": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_13(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 1
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_14(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = None

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_15(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["XXsituacaoXX"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_16(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["SITUACAO"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_17(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = None 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_18(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] - 1 

    return resultado  


def x_contar_situacoes_da_turma__mutmut_19(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 2 

    return resultado  

mutants_x_contar_situacoes_da_turma__mutmut['_mutmut_orig'] = x_contar_situacoes_da_turma__mutmut_orig # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_1'] = x_contar_situacoes_da_turma__mutmut_1 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_2'] = x_contar_situacoes_da_turma__mutmut_2 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_3'] = x_contar_situacoes_da_turma__mutmut_3 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_4'] = x_contar_situacoes_da_turma__mutmut_4 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_5'] = x_contar_situacoes_da_turma__mutmut_5 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_6'] = x_contar_situacoes_da_turma__mutmut_6 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_7'] = x_contar_situacoes_da_turma__mutmut_7 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_8'] = x_contar_situacoes_da_turma__mutmut_8 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_9'] = x_contar_situacoes_da_turma__mutmut_9 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_10'] = x_contar_situacoes_da_turma__mutmut_10 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_11'] = x_contar_situacoes_da_turma__mutmut_11 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_12'] = x_contar_situacoes_da_turma__mutmut_12 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_13'] = x_contar_situacoes_da_turma__mutmut_13 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_14'] = x_contar_situacoes_da_turma__mutmut_14 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_15'] = x_contar_situacoes_da_turma__mutmut_15 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_16'] = x_contar_situacoes_da_turma__mutmut_16 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_17'] = x_contar_situacoes_da_turma__mutmut_17 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_18'] = x_contar_situacoes_da_turma__mutmut_18 # type: ignore # mutmut generated
mutants_x_contar_situacoes_da_turma__mutmut['x_contar_situacoes_da_turma__mutmut_19'] = x_contar_situacoes_da_turma__mutmut_19 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_melhores_alunos_da_turma__mutmut)
def melhores_alunos_da_turma(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_orig(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_1(lista_alunos):

    if len(lista_alunos) != 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_2(lista_alunos):

    if len(lista_alunos) == 1:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_3(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = None

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_4(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[1]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_5(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = None  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_6(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[2:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_7(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["XXmediaXX"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_8(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["MEDIA"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_9(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] >= melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_10(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["XXmediaXX"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_11(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["MEDIA"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_12(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = None  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_13(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = None 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_14(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["XXmediaXX"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_15(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["MEDIA"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_16(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] != melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_17(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["XXmediaXX"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_18(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["MEDIA"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def x_melhores_alunos_da_turma__mutmut_19(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(None) 

    return melhores_alunos

mutants_x_melhores_alunos_da_turma__mutmut['_mutmut_orig'] = x_melhores_alunos_da_turma__mutmut_orig # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_1'] = x_melhores_alunos_da_turma__mutmut_1 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_2'] = x_melhores_alunos_da_turma__mutmut_2 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_3'] = x_melhores_alunos_da_turma__mutmut_3 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_4'] = x_melhores_alunos_da_turma__mutmut_4 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_5'] = x_melhores_alunos_da_turma__mutmut_5 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_6'] = x_melhores_alunos_da_turma__mutmut_6 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_7'] = x_melhores_alunos_da_turma__mutmut_7 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_8'] = x_melhores_alunos_da_turma__mutmut_8 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_9'] = x_melhores_alunos_da_turma__mutmut_9 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_10'] = x_melhores_alunos_da_turma__mutmut_10 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_11'] = x_melhores_alunos_da_turma__mutmut_11 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_12'] = x_melhores_alunos_da_turma__mutmut_12 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_13'] = x_melhores_alunos_da_turma__mutmut_13 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_14'] = x_melhores_alunos_da_turma__mutmut_14 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_15'] = x_melhores_alunos_da_turma__mutmut_15 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_16'] = x_melhores_alunos_da_turma__mutmut_16 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_17'] = x_melhores_alunos_da_turma__mutmut_17 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_18'] = x_melhores_alunos_da_turma__mutmut_18 # type: ignore # mutmut generated
mutants_x_melhores_alunos_da_turma__mutmut['x_melhores_alunos_da_turma__mutmut_19'] = x_melhores_alunos_da_turma__mutmut_19 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_ordenar_alunos_por_media__mutmut)
def ordenar_alunos_por_media(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_orig(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_1(lista_alunos):

    ranking = None  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_2(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(None): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_3(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(None, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_4(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, None): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_5(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_6(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, ): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_7(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i - 1, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_8(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 2, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_9(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["XXmediaXX"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_10(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["MEDIA"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_11(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["media"] >= ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_12(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["XXmediaXX"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_13(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["MEDIA"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_14(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = None 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_15(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = None 
                ranking[j] = temporario 

    return ranking 


def x_ordenar_alunos_por_media__mutmut_16(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = None 

    return ranking 

mutants_x_ordenar_alunos_por_media__mutmut['_mutmut_orig'] = x_ordenar_alunos_por_media__mutmut_orig # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_1'] = x_ordenar_alunos_por_media__mutmut_1 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_2'] = x_ordenar_alunos_por_media__mutmut_2 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_3'] = x_ordenar_alunos_por_media__mutmut_3 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_4'] = x_ordenar_alunos_por_media__mutmut_4 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_5'] = x_ordenar_alunos_por_media__mutmut_5 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_6'] = x_ordenar_alunos_por_media__mutmut_6 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_7'] = x_ordenar_alunos_por_media__mutmut_7 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_8'] = x_ordenar_alunos_por_media__mutmut_8 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_9'] = x_ordenar_alunos_por_media__mutmut_9 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_10'] = x_ordenar_alunos_por_media__mutmut_10 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_11'] = x_ordenar_alunos_por_media__mutmut_11 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_12'] = x_ordenar_alunos_por_media__mutmut_12 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_13'] = x_ordenar_alunos_por_media__mutmut_13 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_14'] = x_ordenar_alunos_por_media__mutmut_14 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_15'] = x_ordenar_alunos_por_media__mutmut_15 # type: ignore # mutmut generated
mutants_x_ordenar_alunos_por_media__mutmut['x_ordenar_alunos_por_media__mutmut_16'] = x_ordenar_alunos_por_media__mutmut_16 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_buscar_aluno_por_media__mutmut)
def buscar_aluno_por_media(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], 1) == round(media, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_orig(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], 1) == round(media, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_1(lista_alunos, media):
    resultado = None

    for aluno in lista_alunos:
        if round(aluno["media"], 1) == round(media, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_2(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(None, 1) == round(media, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_3(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], None) == round(media, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_4(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(1) == round(media, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_5(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], ) == round(media, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_6(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["XXmediaXX"], 1) == round(media, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_7(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["MEDIA"], 1) == round(media, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_8(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], 2) == round(media, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_9(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], 1) != round(media, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_10(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], 1) == round(None, 1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_11(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], 1) == round(media, None):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_12(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], 1) == round(1):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_13(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], 1) == round(media, ):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_14(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], 1) == round(media, 2):
            resultado.append(aluno) 

    return resultado


def x_buscar_aluno_por_media__mutmut_15(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], 1) == round(media, 1):
            resultado.append(None) 

    return resultado

mutants_x_buscar_aluno_por_media__mutmut['_mutmut_orig'] = x_buscar_aluno_por_media__mutmut_orig # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_1'] = x_buscar_aluno_por_media__mutmut_1 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_2'] = x_buscar_aluno_por_media__mutmut_2 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_3'] = x_buscar_aluno_por_media__mutmut_3 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_4'] = x_buscar_aluno_por_media__mutmut_4 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_5'] = x_buscar_aluno_por_media__mutmut_5 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_6'] = x_buscar_aluno_por_media__mutmut_6 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_7'] = x_buscar_aluno_por_media__mutmut_7 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_8'] = x_buscar_aluno_por_media__mutmut_8 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_9'] = x_buscar_aluno_por_media__mutmut_9 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_10'] = x_buscar_aluno_por_media__mutmut_10 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_11'] = x_buscar_aluno_por_media__mutmut_11 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_12'] = x_buscar_aluno_por_media__mutmut_12 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_13'] = x_buscar_aluno_por_media__mutmut_13 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_14'] = x_buscar_aluno_por_media__mutmut_14 # type: ignore # mutmut generated
mutants_x_buscar_aluno_por_media__mutmut['x_buscar_aluno_por_media__mutmut_15'] = x_buscar_aluno_por_media__mutmut_15 # type: ignore # mutmut generated

