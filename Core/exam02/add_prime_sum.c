#include<unistd.h>

int ft_atoi(char* input){
    int result = 0;
    int i = 0;
    while(input[i]){
        if (input[i] < '0' || input[i] > '9')
            return (0);
        result = result * 10 + (input[i] - '0');
        i++;
    }
    return result;
}
int is_prime(int add){
    int i = 2;

    while (i < add)
    {
        if (add % i == 0)
            return (0);
        i++;
    }
    return (1);
}

void ft_putnbr(int n)
{
    char d;

    if (n > 9)
    {
        ft_putnbr(n / 10);
    }

    d = (n % 10) + '0';
    write(1, &d, 1);
}

int main(int argc, char** argv){
    if(argc == 2){
        int num = ft_atoi(argv[1]);
        int sum = 0;
        int add = 2;
        while(add <= num){
            if(is_prime(add))
                sum += add;
            add++;
        }
        ft_putnbr(sum);
        write(1, "\n", 1);
    }
    else{
        write(1, "0", 1);
        write(1, "\n", 1);

    }
    return 0;
}