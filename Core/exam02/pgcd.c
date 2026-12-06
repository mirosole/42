#include<stdio.h>
#include <stdlib.h>

int main (int argc, char** argv){
    if(argc == 3){
        int a = atoi(argv[1]);
        int b = atoi(argv[2]);
        int mod;
        while (a % b != 0){
            mod = a % b; 
            a = b;
            b = mod;
        }
        printf("%d\n", b);
        return 0;
    }
    printf("\n");
    return 0;
}