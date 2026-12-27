/* Literal checker for schedules with sinks (PROOF.md, Section 9).
 *
 * This file does not share any code or idea with the search program sinkc.c: it is a
 * transcription into C of the function check() of sinks.py, that is, of the definition.
 *
 *   checkc [graphs.g6] < certificates
 *   checkc -t < certificates        (test mode: one verdict per line, never stops)
 *
 * Every input line is "<graph6> <word>" or "<graph6> NONE".  In a word every vertex (a digit in
 * base 36) occurs twice: the first occurrence is its creation, the second its pick.  The program
 * verifies (S1) and, at every creation, (S2) or (S3).  If a file of graphs is given, the i-th
 * input line must carry the i-th graph of that file, and both must end together.
 *
 * Output: the graphs marked NONE, one per line, on stdout; a summary on stderr.
 * Exit status 0 only if every word is valid (and the graphs agree with the file).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 16
static int n;
static unsigned adj[MAXN];
static int created[MAXN], picked[MAXN];

static int adjacent(int a, int b) { return (adj[a] >> b) & 1; }

static int decode(const char *g) {
    int m = (unsigned char)g[0] - 63, k = 0;
    if (m < 0 || m > MAXN || strlen(g) != 1u + (size_t)(m * (m - 1) + 11) / 12) return -1;
    memset(adj, 0, sizeof adj);
    for (int j = 1; j < m; j++)
        for (int i = 0; i < j; i++, k++) {
            int x = (unsigned char)g[1 + k / 6] - 63;
            if (x < 0 || x > 63) return -1;
            if ((x >> (5 - k % 6)) & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
        }
    return m;
}

/* the neighbours of x created after x and not yet picked just before time t */
static unsigned open_uppers(int x, int t) {
    unsigned r = 0;
    for (int w = 0; w < n; w++)
        if (adjacent(x, w) && created[x] < created[w] && created[w] < t && t < picked[w]) r |= 1u << w;
    return r;
}

static int s2(int y) {
    int t = created[y];
    for (int u = 0; u < n; u++) {
        if (!(adjacent(u, y) && created[u] < t)) continue;
        unsigned ws = open_uppers(u, t);
        if (ws & (ws - 1)) return 0;                       /* two open upper neighbours */
        for (int w = 0; w < n; w++) {
            if (!((ws >> w) & 1)) continue;
            if (open_uppers(w, t)) return 0;
            if (!(picked[w] < picked[y])) return 0;
        }
    }
    return 1;
}

static int s3(int y) {
    int t = created[y];
    unsigned seen = 0;
    if (picked[y] != t + 1) return 0;
    for (int u = 0; u < n; u++) {
        if (!adjacent(u, y)) continue;
        if (!(created[u] < t)) return 0;
        unsigned ws = open_uppers(u, t);
        if (ws & (ws - 1)) return 0;
        for (int w = 0; w < n; w++) {
            if (!((ws >> w) & 1)) continue;
            if (open_uppers(w, t)) return 0;
            if (adjacent(w, y)) return 0;
            if ((seen >> w) & 1) return 0;
            seen |= 1u << w;
        }
    }
    return 1;
}

/* 0: valid; otherwise a code of the first failure.  *sinks receives the number of sinks. */
static int check(const char *word, int *sinks) {
    if ((int)strlen(word) != 2 * n) return 1;
    for (int v = 0; v < n; v++) created[v] = picked[v] = -1;
    for (int t = 0; t < 2 * n; t++) {
        char c = word[t];
        int v = (c >= '0' && c <= '9') ? c - '0' : (c >= 'a' && c <= 'z') ? c - 'a' + 10 : -1;
        if (v < 0 || v >= n) return 2;
        if (created[v] < 0) created[v] = t;
        else if (picked[v] < 0) picked[v] = t;
        else return 3;
    }
    for (int v = 0; v < n; v++)
        if (created[v] < 0 || picked[v] < 0 || !(created[v] < picked[v])) return 4;
    for (int u = 0; u < n; u++)                                     /* (S1) */
        for (int v = 0; v < n; v++)
            if (adjacent(u, v) && created[u] < created[v] && !(picked[v] < picked[u])) return 5;
    *sinks = 0;
    for (int y = 0; y < n; y++) {
        if (s2(y)) continue;
        if (!s3(y)) return 6;
        ++*sinks;
    }
    return 0;
}

int main(int argc, char **argv) {
    char line[1024], ref[1024];
    FILE *graphs = NULL;
    unsigned long long total = 0, valid = 0, none = 0, with_sinks = 0;
    int test = argc > 1 && !strcmp(argv[1], "-t");
    if (!test && argc > 1 && !(graphs = fopen(argv[1], "r"))) { perror(argv[1]); return 2; }
    while (fgets(line, sizeof line, stdin)) {
        char *g = strtok(line, " \t\r\n");
        char *w = g ? strtok(NULL, " \t\r\n") : NULL;
        if (!g || *g == '#') continue;
        if (!w) { fprintf(stderr, "line without a word: %s\n", g); return 1; }
        if (graphs) {
            if (!fgets(ref, sizeof ref, graphs)) { fprintf(stderr, "more certificates than graphs\n"); return 1; }
            ref[strcspn(ref, " \t\r\n")] = 0;
            if (strcmp(ref, g)) { fprintf(stderr, "graph mismatch: expected %s, got %s\n", ref, g); return 1; }
        }
        if ((n = decode(g)) < 0) { fprintf(stderr, "bad graph6: %s\n", g); return 1; }
        ++total;
        if (!strcmp(w, "NONE")) { ++none; if (!test) puts(g); continue; }
        int sinks = 0, err = check(w, &sinks);
        if (test) { printf("%s %s %s %d\n", g, w, err ? "BAD" : "OK", err ? err : sinks); continue; }
        if (err) { fprintf(stderr, "INVALID (code %d): %s %s\n", err, g, w); return 1; }
        ++valid;
        with_sinks += sinks > 0;
    }
    if (graphs && fgets(ref, sizeof ref, graphs)) { fprintf(stderr, "more graphs than certificates\n"); return 1; }
    if (ferror(stdin) || fflush(stdout) || ferror(stdout)) return 1;
    fprintf(stderr, "lines %llu valid %llu none %llu words_using_sinks %llu\n", total, valid, none, with_sinks);
    return 0;
}
