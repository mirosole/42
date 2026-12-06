#include<stdlib.h>
int *ft_rrange(int start, int end){
    int len;
    int i;
    int step = 1;
    if(start > end){
        len = start - end + 1;
        step = -1;
    }
    else{
        len = end - start + 1;
    }
    int *arr;
    arr = malloc(sizeof(int)*len);
    if(arr == NULL)
        return NULL;
    i = len - 1;
    while(i >= 0){
        arr[i] = start;
        start += step;
        i--;
    }
    return arr;
}