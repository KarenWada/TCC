from pathlib import Path
exp=Path(__file__).resolve().parent.parent / 'Experimentos_TDTSP'
resultados={3:exp/'Nivel_3/Resultados',4:exp/'Nivel_4/Resultados/N4_V1'}
"""Análise dos arquivos originais, sem executar o otimizador."""
from pathlib import Path
import csv
import numpy as np
from scipy import stats



def ler(linhas):
    dados = {}
    for r in csv.reader(linhas, delimiter='\t'):
        if not r: continue
        nome = Path(r[0]).stem
        vals = list(map(float,r[3:8]))
        assert nome not in dados and int(r[2])==5 and min(vals)==float(r[8])
        dados[nome] = vals
    return dados

def comparacao(x,y):
    print('Vitórias N3, N4, empates:',(x<y).sum(),(x>y).sum(),(x==y).sum())
    print('OFV médias e melhoria percentual média:', x.mean(), y.mean(), (100*(x-y)/x).mean())

def isolados(n):
    m = {}
    pasta=exp/('Comparacao_MH/N3' if n==3 else 'Comparacao_N4_MH/N4')
    for f in pasta.glob('*/*.csv'):
        m.setdefault(f.parent.name,{}).update(ler(f.read_text().splitlines()))
    assert len(m)==10
    return m

def matriz(dados,nomes):
    return np.array([dados[k] for k in nomes])

a,b=[ler((resultados[j]/'Results_RKO.csv').read_text().splitlines()) for j in [3,4]]
assert a.keys()==b.keys() and len(a)==225
nomes=sorted(a)
x,y=matriz(a,nomes),matriz(b,nomes)
comparacao(x.mean(1),y.mean(1))
u,v=x.min(1),y.min(1)
comparacao(u,v)
print(stats.wilcoxon(u,v,zero_method='wilcox'))
print(stats.wilcoxon(x.ravel(),y.ravel(),zero_method='wilcox'))
for i in [2,1]:
    grupos=np.array([k.split('_')[i] for k in nomes])
    for g in sorted(set(grupos),key=int if i==2 else str):
        print(g)
        comparacao(u[grupos==g],v[grupos==g])
tabelas=[]
for j,d in [(3,a),(4,b)]:
    m=isolados(j)
    amostra=sorted(m['SA'])
    assert len(amostra)==30 and all(sorted(r)==amostra for r in m.values())
    if j==3: ordem=amostra
    assert ordem==amostra
    m['RKO']=d
    metodos=sorted(m)
    valores=np.array([matriz(m[k],amostra).min(1) for k in metodos])
    tabelas.append(valores)
    print('N',j,stats.friedmanchisquare(*valores))
    ranks=stats.rankdata(valores,axis=0).mean(1)
    print(dict(zip(metodos,ranks.tolist())))
    k,n=valores.shape
    # Nemenyi para blocos completos, distribuição da amplitude studentizada
    dif=np.abs(ranks[:,None]-ranks[None,:])
    prob=stats.studentized_range.sf(dif/np.sqrt(k*(k+1)/(12*n)),k,np.inf)
    print('Pares significativos:',[(metodos[i],metodos[j]) for i,j in zip(*np.where(np.triu(prob<0.05,1)))])
for k,l,r in zip(metodos,*tabelas):
    print(k)
    comparacao(l,r)
