int main(int argc, char **argv){
    int i = 0;
    while (argv[1][i])
    {
        i++;
    }
    argv[1][i] = '\0';
    while(i != 0){
        i--;
        write(1, &argv[1][i],1);
    }
    write(1, "\n", 1);
    return (0);
}