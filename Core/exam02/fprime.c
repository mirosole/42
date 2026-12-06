#include<stdio.h>
#include <stdlib.h>
 
int main(int argc, char** argv){
    if(argc == 2){

        int div = 2;
        int num = atoi(argv[1]);
        if (num == 1)
    		printf("1");
        while(num > 1){
            if(num % div == 0){
                num /= div;
                printf("%d", div);
                if(num > 1){
                    printf("*");
                }
            }
            else{
                div++;
            }
        }
    }   
    printf("\n");
    return 0;
}