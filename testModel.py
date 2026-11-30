from model.model import Model

model = Model()

model.costruisci_grafo(300)

print(model.get_num_nodes())
print(model.get_num_edges())

for u, v, data in model.get_all_edges():
    print(u, v, data["weight"])