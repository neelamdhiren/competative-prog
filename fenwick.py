class FenwickTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)
    
    def update(self, idx, delta):
        while idx <= self.n:
            self.tree[idx] += delta
            idx += idx & (-idx)
    
    def query(self, idx):
        result = 0
        while idx > 0:
            result += self.tree[idx]
            idx -= idx & (-idx)
        return result
patients = [18, 22, 20, 25, 19, 23, 21]
n = len(patients)
ft = FenwickTree(n)

for i in range(n):
    ft.update(i + 1, patients[i])

print("Patients till Day 5 =", ft.query(5))

# Update Day 4 from 25 → 27
delta = 27 - patients[3]
patients[3] = 27
ft.update(4, delta)

print("After update till Day 5 =", ft.query(5))

