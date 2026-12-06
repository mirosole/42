#include <stdio.h>
#include<unistd.h>

int ft_strlen(char *str){
    int i;
    i = 0;

    while(str[i]){
        i++;
    }
    return i;
}

void ft_putstr(char *str){
    int i;
    i = 0;

    while (str[i])
    {
        write(1, &str[i], 1);
        i++;
    }
}

char *ft_strcpy(char *dest, char *src){
    int i = 0;

    while(src[i]){
        dest[i] = src[i];
        i++;
    }
    dest[i] = '\0';
    return dest;
}

void ft_swap(int *a, int *b){
    int temp;

    temp = *a;
    *a = *b;
    *b = temp;
}



int main(int argc, char** argv){
    (void)argc;
    (void)argv;
    ft_putstr("abc");
}