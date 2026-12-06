
unsigned int lcm(unsigned int a, unsigned int b){
    unsigned int mod;
    unsigned int a_orig = a;
    unsigned int b_orig = b;
    if (a == 0 || b == 0)
        return (0);
    while(a % b != 0){
        mod = a % b;
        a = b;
        b = mod;
    }
    return(a_orig / b * b_orig);
}