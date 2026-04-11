#include <stdio.h>
#include <string.h>

int main() {
    
    // buffer of size 16
    char buffer[16];
    char input[100];

    // take input from user
    printf("Enter some text: ");
    scanf("%s", input);

    // unsafe copy
    strcpy(buffer, input);

    // print result
    printf("Buffer content: %s\n", buffer);

    return 0;
}

/*
ANSWERS:

1) What happens with long input?
If the user enters more than 16 characters, strcpy() will still copy everything.
This causes buffer overflow, meaning data goes beyond the buffer size.

2) Why is this dangerous?
It can overwrite other memory, crash the program, or allow attackers to run malicious code.

3) How would you fix it?
Use safe functions like:
- strncpy(buffer, input, sizeof(buffer) - 1);
- Or use fgets() for safer input handling
*/
