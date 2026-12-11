#include <stdio.h>
#if defined(__GNUC__) || defined(__clang__)
__attribute__((constructor)) static void forja_disable_stdout_buffer(void) {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}
#endif
