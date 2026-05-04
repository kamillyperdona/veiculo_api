from veiculo import Veiculo, Carro, Moto

# Criando 3 veículos (dados inventados)
v1 = Carro('Chevrolet', 'Onix', 2024, 4)
v2 = Moto('Yamaha', 'MT-03', 2023, 321)
v3 = Carro('Volkswagen', 'Golf', 2021, 4)

garagem = [v1, v2, v3]

# Percorrer a lista e imprimir cada veículo
for v in garagem:
    print(v)

# Imprimir quantos são Carros e quantos são Motos
carros = [v for v in garagem if isinstance(v, Carro)]
motos = [v for v in garagem if isinstance(v, Moto)]

print(f'Carros: {len(carros)} | Motos: {len(motos)}')

