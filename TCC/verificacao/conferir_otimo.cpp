// Uso: g++ -O2 -std=c++17 conferir_otimo.cpp -o conferir && ./conferir < Instance_L_10_01.txt
// Enumeracao completa para a instancia de 10 clientes, com tempos inteiros.
#include <algorithm>
#include <iostream>
#include <numeric>
#include <limits>
#include <vector>
int main(){
    int n,h,largura;
    if(!(std::cin>>n>>h>>largura)||n!=11||h!=15||largura!=3600) return 1;
    std::vector<int> servico(n),tempo(h*n*n),rota(n-1),melhor;
    for(auto &s:servico) if(!(std::cin>>s)||s<0) return 2;
    for(auto &t:tempo) if(!(std::cin>>t)||t<0) return 3;
    std::string extra;
    if(servico[0]!=0 || std::cin>>extra) return 4;
    std::iota(rota.begin(),rota.end(),1);
    long long minimo=std::numeric_limits<long long>::max(),chegada=0;
    int total=0,validas=0,otimas=0;
    do {
        ++total;
        long long relogio=0,custo=0;
        int origem=0;
        for(int k=0;k<n;++k){
            int destino=(k==n-1?0:rota[k]);
            if(relogio>=h*largura) break;
            int viagem=tempo[(relogio/largura*n+origem)*n+destino];
            custo+=viagem;
            relogio+=viagem;
            relogio+=servico[destino];
            origem=destino;
        }
        if(relogio>=h*largura) continue;
        ++validas;
        if(custo<minimo){
            minimo=custo; melhor=rota; chegada=relogio; otimas=0;
        }
        if(custo==minimo) ++otimas;
    } while(std::next_permutation(rota.begin(),rota.end()));
    std::cout<<"Permutacoes: "<<total<<"\nFactiveis: "<<validas<<"\nOtimas: "<<otimas<<"\n";
    if(otimas==0) return 5;
    std::cout<<"OFV: "<<minimo<<"\nRetorno: "<<chegada<<"\nRota: 0";
    for(int i:melhor) std::cout<<" "<<i;
    std::cout<<" 0\n";
}
