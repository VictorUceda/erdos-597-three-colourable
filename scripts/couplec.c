/* couplec.c -- schedules with sinks and couplings (PROOF.md, Section 9, Theorem 9.14):
 * exhaustive search.
 *
 *   cc -O2 -o couplec couplec.c
 *   couplec    < graphs.g6   one line per graph: "<graph6> <word>" or "<graph6> NONE".  In the
 *                            word every vertex (a digit in base 16) occurs twice, first for its
 *                            creation, then for its pick.
 *   couplec -s < graphs.g6   the same without couplings, i.e. schedules with sinks.
 *
 * Every word should be re-checked with "python3 couplings.py check", a transcription of the
 * definition that shares nothing with this program.  Graphs with at most 16 vertices.
 *
 * The search is plain: in every state it branches over all legal moves (pick a vertex, create a
 * vertex under (S2+), create and pick a vertex under (S3+)) and memoises the states from which no
 * completion exists.  A state consists of
 *   - the set of vertices not yet created and the set of open vertices;
 *   - up[v]: the open upper neighbours of the open vertex v;
 *   - bef[v]: the open vertices that have to be picked before v;
 *   - for every vertex u, the live coupling (u, w, x), if there is one (kw[u], kx[u]).
 * The legality of a move and the state after it depend only on these data.  (Which of two open
 * upper neighbours of u was created first is read off from bef: the later one was created under
 * (S2+) while the earlier one was an open upper neighbour of its lower neighbour u, so the
 * earlier one has to be picked before it.)
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint16_t M;
#define B(v) ((M)(1u << (v)))
static int n, couplings_allowed = 1;
static M adj[16];
typedef struct { M unseen, open, up[16], bef[16]; uint8_t kw[16], kx[16]; } St;   /* kw, kx: index + 1, 0 = none */
static char word[40];

/* table of failed states: open addressing, full keys */
static St *tab; static uint8_t *used; static uint64_t cap, cnt;
static uint64_t hsh(const St *s) {
    const unsigned char *p = (const unsigned char *)s; uint64_t h = 0x9e3779b97f4a7c15ULL;
    for (size_t i = 0; i < sizeof(St); i++) { h ^= p[i]; h *= 0x100000001b3ULL; }
    return h ^ (h >> 29);
}
static int seen(const St *s) {
    uint64_t i = hsh(s) & (cap - 1);
    while (used[i]) { if (!memcmp(&tab[i], s, sizeof(St))) return 1; i = (i + 1) & (cap - 1); }
    return 0;
}
static void grow(void);
static void put(const St *s) {
    if (cnt * 2 >= cap) grow();
    uint64_t i = hsh(s) & (cap - 1);
    while (used[i]) { if (!memcmp(&tab[i], s, sizeof(St))) return; i = (i + 1) & (cap - 1); }
    used[i] = 1; tab[i] = *s; cnt++;
}
static void grow(void) {
    St *ot = tab; uint8_t *ou = used; uint64_t oc = cap;
    cap = cap ? cap * 2 : (1u << 16);
    tab = malloc(cap * sizeof(St)); used = calloc(cap, 1);
    if (!tab || !used) { fprintf(stderr, "out of memory (%llu states)\n", (unsigned long long)cnt); exit(3); }
    cnt = 0;
    for (uint64_t i = 0; i < oc; i++) if (ou[i]) put(&ot[i]);
    free(ot); free(ou);
}

static int rec(St s, int t) {
    if (!s.unseen && !s.open) { word[t] = 0; return 1; }
    if (seen(&s)) return 0;
    M bound = 0;                                   /* the vertices x of the live couplings */
    for (int u = 0; u < n; u++) if (s.kw[u]) bound |= B(s.kx[u] - 1);

    /* pick v: all neighbours created, no open upper neighbour, nothing has to be picked before
       v, and (C): no neighbour of v is bound */
    for (int v = 0; v < n; v++) {
        if (!(s.open & B(v)) || (adj[v] & s.unseen) || s.up[v] || s.bef[v] || (adj[v] & bound)) continue;
        St c = s;
        c.open &= ~B(v);
        for (int x = 0; x < n; x++) {
            c.up[x] &= ~B(v); c.bef[x] &= ~B(v);
            if (c.kw[x] == v + 1) c.kw[x] = c.kx[x] = 0;        /* the couplings (x, v, .) end */
        }
        word[t] = "0123456789abcdef"[v];
        if (rec(c, t + 1)) return 1;
    }

    for (int y = 0; y < n; y++) {
        if (!(s.unseen & B(y))) continue;
        if (adj[y] & ~s.unseen & ~s.open) continue;             /* a picked neighbour: (S1) would fail */
        M low = adj[y] & s.open;                                /* the lower neighbours of y */

        /* (S2+) */
        {
            int ok = 1; M before = 0; uint8_t nw[16] = {0}, nx[16] = {0};
            for (int u = 0; u < n && ok; u++) {
                if (!(low & B(u)) || !s.up[u]) continue;
                M ws = s.up[u];
                int k = __builtin_popcount(ws);
                if (k > 2 || (k == 2 && !couplings_allowed) || (bound & B(u))) { ok = 0; break; }
                before |= ws;
                if (k == 1) {
                    int v = __builtin_ctz(ws);
                    if (s.up[v] || (bound & B(v))) ok = 0;
                } else {
                    int a = __builtin_ctz(ws), b = __builtin_ctz(ws & (ws - 1)), w, x;
                    if (s.bef[b] & B(a)) { w = a; x = b; }
                    else if (s.bef[a] & B(b)) { w = b; x = a; }
                    else { fprintf(stderr, "internal error: order of two open upper neighbours unknown\n"); exit(4); }
                    if (s.up[w] || s.up[x] || (bound & B(w))) ok = 0;
                    /* x may be bound already, but only with the partner w */
                    for (int u2 = 0; u2 < n; u2++) if (s.kx[u2] == x + 1 && s.kw[u2] != w + 1) ok = 0;
                    nw[u] = (uint8_t)(w + 1); nx[u] = (uint8_t)(x + 1);
                }
            }
            /* the last clause of (S2+) */
            for (int u = 0; u < n && ok; u++) {
                if (!nw[u]) continue;
                for (int u2 = 0; u2 < n; u2++)
                    if (nw[u2] && (nx[u] == nw[u2] || (nx[u] == nx[u2] && nw[u] != nw[u2]))) ok = 0;
            }
            if (ok) {
                St c = s;
                c.unseen &= ~B(y); c.open |= B(y);
                for (int u = 0; u < n; u++) if (low & B(u)) {
                    c.up[u] |= B(y);
                    if (nw[u]) { c.kw[u] = nw[u]; c.kx[u] = nx[u]; }
                }
                c.up[y] = 0; c.bef[y] = before;
                word[t] = "0123456789abcdef"[y];
                if (rec(c, t + 1)) return 1;
            }
        }

        /* (S3+) */
        if (!(adj[y] & s.unseen) && !(low & bound)) {
            int ok = 1; M seen_w = 0;
            for (int u = 0; u < n && ok; u++) {
                if (!(low & B(u)) || !s.up[u]) continue;
                M w = s.up[u];
                if (w & (w - 1)) { ok = 0; break; }             /* two open upper neighbours */
                int wi = __builtin_ctz(w);
                if (s.up[wi] || (adj[y] & w) || (bound & w) || (seen_w & w)) ok = 0;
                seen_w |= w;
            }
            if (ok) {
                St c = s;
                c.unseen &= ~B(y);
                word[t] = word[t + 1] = "0123456789abcdef"[y];
                if (rec(c, t + 2)) return 1;
            }
        }
    }
    put(&s);
    return 0;
}

int main(int argc, char **argv) {
    char line[256];
    unsigned long long total = 0, found = 0;
    if (argc > 1 && !strcmp(argv[1], "-s")) couplings_allowed = 0;
    while (fgets(line, sizeof line, stdin)) {
        char *g = strtok(line, " \t\r\n");
        if (!g || *g == '#') continue;
        n = (unsigned char)g[0] - 63;
        if (n < 1 || n > 16 || strlen(g) != 1u + (size_t)(n * (n - 1) + 11) / 12) {
            fprintf(stderr, "not a graph6 string of a graph with at most 16 vertices: %s\n", g); return 1;
        }
        memset(adj, 0, sizeof adj);
        int k = 0;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, k++)
            if (((unsigned char)g[1 + k / 6] - 63) & (1 << (5 - k % 6))) { adj[i] |= B(j); adj[j] |= B(i); }
        free(tab); free(used); tab = NULL; used = NULL; cap = 0; cnt = 0; grow();
        St s; memset(&s, 0, sizeof s); s.unseen = (M)((1u << n) - 1);
        total++;
        if (rec(s, 0)) { found++; printf("%s %s\n", g, word); } else printf("%s NONE\n", g);
        fflush(stdout);
    }
    fprintf(stderr, "# graphs: %llu   with a schedule: %llu   without: %llu\n", total, found, total - found);
    return 0;
}
