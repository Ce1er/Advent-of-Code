#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

bool charInArray(char ch, char *arr, int size) {
  for (int i = 0; i < size; i++) {
    if (ch == arr[i]) {
      return true;
    }
  }
  return false;
}

int taskOne() {
  FILE *fp = fopen("input", "r");

  char *pattern = "roygbv";
  char *ptr = pattern;
  char *end = pattern + strlen(pattern) - 1;
  char ch;
  int distance = 0;
  while ((ch = fgetc(fp)) != EOF) {
    if (!charInArray(ch, pattern, strlen(pattern))) {
      break;
    }
    do {
      ptr++;
      distance++;
      if (ptr > end) {
        ptr = pattern;
      }
    } while (ch != *ptr);
  }
  fclose(fp);

  return distance;
}

int taskTwo() {
  FILE *fp = fopen("input", "r");

  char *pattern = "roygbv";
  char *end = pattern + strlen(pattern) - 1;
  int patternSize = strlen(pattern);
  int counter[patternSize];
  for (int i = 0; i < patternSize; i++) {
    counter[i] = 0;
  }

  char ch;
  while ((ch = fgetc(fp)) != EOF) {
    // printf("a\n");
    for (int i = 0; i < patternSize; i++)
      if (ch == pattern[i]) {
        counter[i]++;
        break;
      }
  }
  fclose(fp);

  int distance = 0;

  // Optimal order:
  // Closest to start
  // Then closest to end

  // Start with a pointer at 0
  // Increment by 6
  // Handle out of bounds
  // Go backwards to find counter[i] > 0
  // Repeat with pointer at new location
  // Can set counter[i]=0 when it is done being used
  // char *ptr = pattern;
  char *first;
  for (int i = 0; i < patternSize; i++) {
    // ptr++;
    // if (ptr > end) {
    //   ptr = pattern;
    // }
    if (counter[i] > 0) {
      distance += patternSize - i;
      if (counter[i] > 1) {
        distance += patternSize * (counter[i] - 1);
      }
      printf("Char: %c, Distance: %d\n", pattern[i], distance);
      first = pattern + i;
      counter[i] = 0;
      break;
    }
  }

  bool done = false;
  char *prev = first;
  while (!done) {
    printf("a\n");
    done = true;

    char *ptr2 = prev;
    do {
      ptr2--;
      if (ptr2 < pattern) {
        ptr2 = end;
      }

      int count = counter[ptr2 - pattern];
      if (count != 0) {
        char *tmp = prev;
        int gap = 0;
        do {
          tmp++;
          gap++;
          if (tmp > end) {
            tmp = pattern;
          }
        } while (tmp != ptr2);

        done = false;
        distance += gap;

        if (count > 1) {
          distance += patternSize * (count - 1);
        }

        counter[ptr2 - pattern] = 0;
        prev = ptr2;
        break;
      }
    } while (first != ptr2);
  }

  return distance;
}

int main(int argc, char *argv[]) {
  printf("%d\n", taskOne());
  printf("%d\n", taskTwo());
  return EXIT_SUCCESS;
}
