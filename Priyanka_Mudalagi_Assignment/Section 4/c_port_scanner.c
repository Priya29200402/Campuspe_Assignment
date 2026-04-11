#include <stdio.h>
#include <unistd.h>
#include <arpa/inet.h>
#include <sys/socket.h>

// function to scan a single port
void scan_port(int port) {
    int sock;
    struct sockaddr_in target;

    // create socket
    sock = socket(AF_INET, SOCK_STREAM, 0);

    target.sin_family = AF_INET;
    target.sin_port = htons(port);
    target.sin_addr.s_addr = inet_addr("127.0.0.1");

    // try to connect
    if (connect(sock, (struct sockaddr *)&target, sizeof(target)) == 0) {
        printf("Port %d: OPEN\n", port);
    } else {
        printf("Port %d: CLOSED\n", port);
    }

    close(sock);
}

int main() {
    
    // ports to scan
    int ports[] = {22, 80, 443, 3306};
    int i;

    printf("Scanning localhost (127.0.0.1)...\n\n");

    // loop through ports
    for (i = 0; i < 4; i++) {
        scan_port(ports[i]);
    }

    return 0;
}
