class Funcionario:
    def __init__(self, nome, cpf, salario):
        self.nome = nome
        self.cpf = cpf
        self.salario = salario
    def Bonus_Normal(self):
        return self.salario * 1.05

class Gerente(Funcionario):
    def __init__(self, nome, cpf, salario, idade, equipe):
        super().__init__(nome, cpf, salario)
        self.idade = idade
        self.equipe = equipe

    def Bonus_Normal(self):
        return self.salario * 1.15 # vai ser aumentado 15% do salario

class Diretor(Funcionario):
    def __init__(self, nome, cpf, salario, idade, certificado):
        super().__init__(nome, cpf, salario)
        self.idade = idade
        self.certificado = certificado

    def Bonus_Normal(self):
        return self.salario * 1.15 # vai ser aumentado 15% do salario

class Secretario(Funcionario):
    def __init__(self, nome, cpf, salario, idade, diploma):
        super().__init__(nome, cpf, salario)
        self.idade = idade
        self.diploma = diploma

    def Bonus_Normal(self):
        return self.salario * 1.15 # vai ser aumentado 15% do salario

class Presidente(Funcionario):
    def __init__(self, nome, cpf, salario, idade, acoes):
        super().__init__(nome, cpf, salario)
        self.idade = idade
        self.acoes = acoes

    def Bonus_Normal(self):
        return self.salario * 1.25 # vai ser aumentado 25% do salario

#Definindo os funcionarios
f1 = Funcionario("Ana", "123", 3000)
g1 = Gerente("Carlos", "456", 5000, 36, "a")
d1 = Diretor("Beatriz", "789", 8000, 47, "Aws")
s1 = Secretario("Luiza", "321", 2500, 22, "Unifavip")
p1 = Presidente("Marcos", "654", 15000, 89, True)

#Execução Geral
print(f"{f1.nome} Salario atual:{f1.salario} com bonus 5%: {f1.Bonus_Normal()}")
print(f"{g1.nome} Salario atual:{g1.salario} com bonus 15%:  {g1.Bonus_Normal()}")
print(f"{d1.nome} Salario atual:{d1.salario} com bonus 15%: {d1.Bonus_Normal()}")
print(f"{s1.nome} Salario atual:{s1.salario} com bonus 15%: {s1.Bonus_Normal()}")
print(f"{p1.nome} Salario atual:{p1.salario} com bonus 25%: {p1.Bonus_Normal()}")