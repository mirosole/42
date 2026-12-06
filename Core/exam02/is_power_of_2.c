
int is_power_of_2(unsigned int n){
    if(n == 0){
        return 0;
    }
    unsigned int min = n - 1;
    unsigned int res;
    res = n & min;
    if(res != 0){
        return 0;
    }
    return 1;
}