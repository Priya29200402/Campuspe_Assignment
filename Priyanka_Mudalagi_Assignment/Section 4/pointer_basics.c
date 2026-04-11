#include <stdio.h>

int main() {
    
    // create variable
    int port = 80;
    
    // create pointer to port
    int *ptr = &port;
    
    // print using variable
    printf("Port value (using variable): %d\n", port);
    
    // print using pointer
    printf("Port value (using pointer): %d\n", *ptr);
    
    // change value using pointer
    *ptr = 443;
    
    // print new value
    printf("New port value: %d\n", port);
    
    return 0;
}
