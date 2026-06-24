class Carro:
    def __init__(self, marca, modelo, placa, valor_diaria):
        self.id = marca
        self.tipo = modelo
        self.__valor = valor_diaria
        self.disponivel = True

    def exibir(self):
        print(f"Carro {self.id}-{self.tipo}-{self.__valor}-{self.disponivel}")

    def alugar(self):
        if (self.disponivel == True):
            self.disponivel = False
            print("Carro alugado com sucesso!!")
        else:
            print("O carro já foi alugado")

    def devolver(self):
        if(self.disponivel == False):
            self.disponivel = True
            print("Carro liberado com sucesso")
        else:
            print("O carro já está disponível para ser alugado!")

    def devolver(self, novo_valor):
        self.__valor = novo_valor