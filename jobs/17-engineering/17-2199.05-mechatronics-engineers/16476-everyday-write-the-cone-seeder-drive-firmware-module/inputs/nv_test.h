/*
 * File:     nv_test.h
 * Product:  Common, host unit tests
 * Document: SWP-012 section 5
 * Issue:    D, 2025-02-11, T. Watson
 *
 * Minimal unit test macros. Include from one .c file only.
 *
 *   NV_TEST(CD01_one_issue_per_tick) { ... NV_CHECK(x); ... }
 *   int main(void) { NV_RUN(CD01_one_issue_per_tick); return NV_SUMMARY(); }
 */
#ifndef NV_TEST_H
#define NV_TEST_H

#include <stdio.h>

static int nv_run_count;
static int nv_fail_count;
static int nv_test_failed;

#define NV_TEST(name) static void nv_t_##name(void)

#define NV_CHECK(cond)                                                      \
    do {                                                                    \
        if (!(cond)) {                                                      \
            printf("    %s:%d: check failed: %s\n", __FILE__, __LINE__,     \
                   #cond);                                                  \
            nv_test_failed = 1;                                             \
        }                                                                   \
    } while (0)

#define NV_CHECK_EQ(actual, expected)                                       \
    do {                                                                    \
        long nv_a = (long)(actual);                                         \
        long nv_e = (long)(expected);                                       \
        if (nv_a != nv_e) {                                                 \
            printf("    %s:%d: %s = %ld, expected %ld\n", __FILE__,         \
                   __LINE__, #actual, nv_a, nv_e);                          \
            nv_test_failed = 1;                                             \
        }                                                                   \
    } while (0)

#define NV_RUN(name)                                                        \
    do {                                                                    \
        nv_test_failed = 0;                                                 \
        nv_t_##name();                                                      \
        nv_run_count++;                                                     \
        nv_fail_count += nv_test_failed;                                    \
        printf("%s  %s\n", nv_test_failed ? "FAIL" : "PASS", #name);        \
    } while (0)

#define NV_SUMMARY()                                                        \
    (printf("%d tests, %d failed\n", nv_run_count, nv_fail_count),          \
     (nv_fail_count == 0) ? 0 : 1)

#endif /* NV_TEST_H */
