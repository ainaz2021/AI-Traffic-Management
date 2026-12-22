import random
random.seed(42)
q = [[0.0]*3 for _ in range(3)]
for _ in range(3000):
    load = random.randrange(3)
    action = random.randrange(3) if random.random()<0.2 else max(range(3),key=lambda a:q[load][a])
    reward = -abs(load-action)-0.1*action
    q[load][action] += 0.1*(reward-q[load][action])
print("Learned policies:", [max(range(3),key=lambda a:row[a]) for row in q])
