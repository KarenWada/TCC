from pathlib import Path
exp=Path(__file__).resolve().parent.parent.parent / 'Experimentos_TDTSP'
resultados={3:exp/'Nivel_3/Resultados',4:exp/'Nivel_4/Resultados/N4_V1'}
from pathlib import Path
import csv, subprocess, tempfile, re, os
from collections import Counter
os.chdir(Path(__file__).resolve().parent)
dados={f.name:f for f in (exp.parent/'Instances/KP').glob('*_customers/Instance_*.txt')}
assert len(dados)==225
def compilar(n,p):
    h=(exp/f'Nivel_{n}/N{n}_V1.h').read_text()
    # Expor a sequência final sem alterar a lógica do decoder.
    a,b=('return totalTravelTime;', 'for(auto par:rk_sorted) std::cout<<par.second<<" ";') if n==3 else ('return bestCost;', 'for(int j:route) std::cout<<j<<" ";')
    assert h.count(a)==1
    cpp=p/'teste.cpp'
    cpp.write_text('''#include <iostream>
#include <vector>
struct TSol{std::vector<double> rk;};
'''+h.replace(a,b+a)+'''
int main(int argc,char**argv){
    TProblemData data; ReadData(argv[1],data);
    TSol s; s.rk.resize(data.n);
    for(double &x:s.rk) if(!(std::cin>>x))return 2;
    double custo=Decoder(s,data);
    std::cout.precision(17);
    std::cout<<custo<<"\\n";
    FreeMemoryProblem(data);
}''')
    subprocess.run(['g++','-O2','-std=c++17',str(cpp),'-o',str(p/'teste')],check=True)
def avaliar(arq,rota):
    dados=list(map(int,arq.read_bytes().split()))
    m,H,T=dados[:3]
    assert len(dados)==3+m+H*m*m
    assert sorted(rota)==list(range(1,m))
    tempo=custo=i=0
    for j in rota+[0]:
        h=tempo//T
        if h>=H: return '', '',False
        t=dados[3+m+(h*m+i)*m+j]
        tempo+=t+(dados[3+j] if j else 0)
        custo+=t
        i=j
    return custo,tempo,tempo<H*T
import random,sys
controle='--controle' in sys.argv
rng=random.Random(42)
with tempfile.TemporaryDirectory() as tmp, open('controle.csv' if controle else 'conferencia.csv','w',newline='') as f:
    w=csv.writer(f,delimiter=';')
    w.writerow('nivel instancia clientes repeticoes_de_chaves registrado decoder independente retorno horizonte_ok custo_confere registro_confere rota_com_deposito'.split())
    for n in [3,4]:
        p=Path(tmp)
        compilar(n,p)
        c=Counter()
        vistos=set()
        for bloco in (resultados[n]/'Solutions_RKO.txt').read_text().split('Instance:')[1:]:
            arq=dados[Path(bloco.splitlines()[0].strip()).name]
            assert arq not in vistos
            vistos.add(arq)
            keys=re.search(r'Sol:([^\n]+)',bloco)[1]
            reg=float(re.search(r'ofv:\s*([\d.]+)',bloco)[1])
            if controle:
                vals=list(map(float,keys.split()))
                # Desempatar apenas chaves iguais, preservando a ordem entre valores distintos.
                ordem=sorted(range(len(vals)),key=lambda i:(vals[i],rng.random()))
                keys=' '.join(str((ordem.index(i)+1)/(len(vals)+1)) for i in range(len(vals)))
            *r,d=subprocess.check_output([str(p/'teste'),str(arq)],input=keys,text=True).split()
            rota=list(map(int,r))
            assert len(rota)==len(keys.split())
            v,t,ok=avaliar(arq,rota)
            rep=len(rota)-len(set(map(float,keys.split())))
            c[ok,v==float(d),v==reg,rep>0]+=1
            w.writerow([n,arq.stem,len(rota),rep,int(reg),float(d),v,t,ok,v==float(d),v==reg,' '.join(['0']+r+['0'])])
        assert len(vistos)==225
        print(n,c)

with open('horizonte_indireto.csv','w',newline='') as f:
    w=csv.writer(f,delimiter=';')
    w.writerow(['nivel','instancia','execucao','ofv','servico','retorno_estimado','limite','dentro'])
    for n in [3,4]:
        cont=Counter()
        for r in csv.reader(open(resultados[n]/'Results_RKO.csv'),delimiter='\t'):
            if not r: continue
            arq=dados[Path(r[0]).name]
            with open(arq) as a:
                tokens=(int(t) for l in a for t in l.split())
                m,H,T=next(tokens),next(tokens),next(tokens)
                assert next(tokens)==0
                serv=sum(next(tokens) for _ in range(m-1))
            for j,v in enumerate(r[3:8],1):
                t=float(v)+serv
                w.writerow([n,arq.stem,j,float(v),serv,t,H*T,t<H*T])
                cont[t<H*T]+=1
        print('Horizonte condicional',n,cont)
