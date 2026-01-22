#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int x;
    int y;
} koordinata;

int main(){
    int a = 2;
    int b = 3;
    int n = 4;
    koordinata *spisok = (koordinata*)malloc(n * sizeof(koordinata));
    spisok[0].x = 1;
    spisok[0].y = 2;
    printf("%d", spisok[0].x + spisok[0].y);
}