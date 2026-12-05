#include <iostream>

long long factorial(int n) {
  if (n < 2) {
    return 1;
  }
  return n * factorial(n - 1);
}

int main() {
  std::cout << factorial(5) << std::endl;
  return 0;
}