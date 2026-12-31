#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]){
    if (argc < 2) {
        printf("Usage: %s <N>\n", argv[0]);
        return 1;
    }

    int N=atoi(argv[1]);
    int i, sum = 0;

    for(i=1; i <= N; i++){
        sum += i;
    }

    printf("Sum: %i\n", sum);
    return 0;
}