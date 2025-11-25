class TabelaHashProfessor:
    def __init__(self, size=53):
        self.size = size
        self.count = 0
        self.tabela = [[] for _ in range(size)] 

    def _hash(self, key):
        hash_val = 0
        primo = 37
        for char in key:
            hash_val = (hash_val * primo) + ord(char)
        return hash_val % self.size 

    def insert(self, nome):
        posicao = self._hash(nome)
        bucket = self.tabela[posicao]

        if nome not in bucket:
            bucket.append(nome)
            self.count += 1
            return posicao
        else:
            return posicao

    def exibir_relatorio(self):
        print(f"\n{'='*40}")
        print(f"TABELA HASH - RELATÓRIO")
        print(f"{'='*40}")

        vazios = 0
        um_elemento = 0
        com_colisao = 0
        total_colisoes_geral = 0
        
        for i, bucket in enumerate(self.tabela):
            status = str(bucket) if bucket else "[ ]"
            print(f"Índice {i:<2} | {status}")
            
            tamanho = len(bucket)
            
            if tamanho == 0:
                vazios += 1
            elif tamanho == 1:
                um_elemento += 1
            else:
                com_colisao += 1
                total_colisoes_geral += (tamanho - 1)

        print(f"\n{'='*40}")
        print("ESTATÍSTICAS")
        print(f"{'='*40}")
        print(f"Buckets Vazios: {vazios}")
        print(f"Buckets com 1 Elemento: {um_elemento}")
        print(f"Buckets com Colisão (>1 Elemento): {com_colisao}")
        print(f"Total de Colisões (Itens excedentes): {total_colisoes_geral}")

        load_factor = self.count / self.size
        print(f"Load Factor: {load_factor:.2f}")

tabela = TabelaHashProfessor()

nomes_teste = [
    "João", "João Silva", "Ana Clara", "Ana Cláudia", "Andressa", "André",
    "Roberta", "Roberto", "Carla", "Karl", "Marcos", "Marcus",
    "Pablo", "Pabllo", "Lucas", "Lúcia", "Pedro", "Pedra",
    "Felipe", "Felipe Souza", "Camila", "Camilla", "Rafael", "Raphael",
    "Sofia", "Sophia", "Raphaela", "Edécio"
]

print("Inserindo nomes...\n")
for nome in nomes_teste:
    idx = tabela.insert(nome)
    print(f"{nome}: {idx}")

tabela.exibir_relatorio()