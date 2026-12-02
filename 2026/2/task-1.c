#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int taskOne() {
  FILE *fp = fopen("input", "r");

  char *pattern = "roygbv";
  char *ptr = pattern;
  char *end = pattern + strlen(pattern) - 1;
  char ch;
  int distance = 0;
  while ((ch = fgetc(fp)) != EOF) {
    if (ch == '\n') {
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
    for (int i = 0; i < patternSize; i++)
      if (ch == pattern[i]) {
        counter[i]++;
        break;
      }
  }
  fclose(fp);

  int distance = 0;

  char *first;
  for (int i = 0; i < patternSize; i++) {
    if (counter[i] > 0) {
      distance += patternSize - i;
      if (counter[i] > 1) {
        distance += patternSize * (counter[i] - 1);
      }
      first = pattern + i;
      counter[i] = 0;
      break;
    }
  }

  bool done = false;
  char *prev = first;
  while (!done) {
    done = true;

    char *current = prev;
    do {
      // Go backwards through pattern to find next char
      current--;
      if (current < pattern) {
        current = end;
      }

      int count = counter[current - pattern];
      if (count == 0) {
        continue;
      }
      done = false;

      char *tmp = prev;
      int gap = 0;
      do {
        tmp++;
        gap++;
        if (tmp > end) {
          tmp = pattern;
        }
      } while (tmp != current);

      distance += gap;

      if (count > 1) {
        distance += patternSize * (count - 1);
      }

      counter[current - pattern] = 0;
      prev = current;
      break;
    } while (first != current);
  }

  return distance;
}

int main(int argc, char *argv[]) {
  printf("%d\n", taskOne());
  printf("%d\n", taskTwo());
  return EXIT_SUCCESS;
}
