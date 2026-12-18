#include <iostream>
#include <vector>
struct TSol{std::vector<double> rk;};
#ifdef N4
#include "../../Experimentos_TDTSP/Nivel_4/N4_V1.h"
#else
#include "../../Experimentos_TDTSP/Nivel_3/N3_V1.h"
#endif
int main(){
    TSol s;
    TProblemData data;
    char nome[]="../../Instances/KP/10_14_customers/Instance_L_10_01.txt";
    ReadData(nome,data);
    s.rk.resize(data.n);
    for(double &x:s.rk) if(!(std::cin>>x)) return 2;
    std::cout<<Decoder(s,data)<<"\n";
    FreeMemoryProblem(data);
}
