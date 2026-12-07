#include <stdio.h>

//Function to add two numbers
int add(int a,  b) {
    return a + b;
}

int main() {
    int x = 5;
    int y = 7;

    // Call the function
    int sum = add(x, y);

    // Print the result
    printf("Sum of %d and %d is %d\n", x, y, sum);

    // Example loop
    for (int i = 1; i <= 5; i++) {
        printf("Loop iteration: %d\n", i);
    }

    return 0;