import numpy as np
import matplotlib.pyplot as plt

# IIT Concept: Effect Repertoire of a 2-Node System (AND / XOR logical network)
# 状態空間: (0,0), (0,1), (1,0), (1,1)
states = ['00', '01', '10', '11']

# 現在の状態が m = (1, 1) であると仮定
# 統合された全体システム（Whole system）
# Aの次の状態 = AND(A, B), Bの次の状態 = XOR(A, B)
# 現在が(1,1)の場合、A=1, B=0となるため、未来の状態は確実に(1,0)となる（確率1.0）
p_whole = [0.0, 0.0, 1.0, 0.0]

# システムを分割（Cut）した場合（AとBを独立として扱う）
# Aは相方Bの情報が欠落するため、AND(1, Unknown) -> 0か1か半々 (0.5, 0.5)
# Bは相方Aの情報が欠落するため、XOR(Unknown, 1) -> 0か1か半々 (0.5, 0.5)
# 結果として、4つの状態が均等に発生する（一様分布）
q_cut = [0.25, 0.25, 0.25, 0.25]

x = np.arange(len(states))
width = 0.35

fig, ax = plt.subplots(figsize=(8, 5))
rects1 = ax.bar(x - width/2, p_whole, width, label='Whole System $p_{eff}$')
rects2 = ax.bar(x + width/2, q_cut, width, label='Cut System $q_{eff}^{\pi}$')

ax.set_ylabel('Probability')
ax.set_title('Integrated Information (IIT) in an AND/XOR Network')
ax.set_xticks(x)
ax.set_xticklabels(states)
ax.legend()

# 統合情報量 Phi (KLダイバージェンス) の計算
# D_KL(P || Q) = P(i) * log2(P(i)/Q(i))
# Pが1.0（インデックス2）、Qが0.25なので、D_KL = 1.0 * log2(1.0 / 0.25) = 2.0 bits.
phi = 1.0 * np.log2(1.0 / 0.25)
ax.text(1.5, 0.8, f'Integrated Information $\Phi$ = {phi} bits', 
        bbox=dict(facecolor='white', alpha=0.5, edgecolor='black'))

plt.tight_layout()
plt.show()
