// sinkplain.c -- schedules with sinks (PROOF.md, Section 9, Theorem 9.7): a second, "plain"
// exhaustive search, written to confirm the NONE answers of sinkc.c independently.  It does NOT
// use the exchange arguments of sinkc.c (neither "pick as soon as possible" nor "try a sink
// first"): in every state it branches over all legal moves, which are: pick a vertex, create a
// vertex under (S2), or create and pick a sink under (S3).  The states from which no completion
// exists are memoised.
// State: the vertices not yet created, the open vertices, and for every open vertex v its open
// upper neighbours (up[v]) and the open vertices that have to be picked before v (bef[v]).  The
// legality of a move and the state after it depend only on these data; in particular the relative
// order of creation of two open vertices does not enter any rule.
//   cc -O2 -o sinkplain sinkplain.c ; ./sinkplain < graphs.g6
// Output, one line per graph: "<graph6> <word>" or "<graph6> NONE", as for sinkc.c; the words
// can be checked with checkc.c or with "python3 sinks.py check".  Graphs with at most 16 vertices.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint16_t M;
#define B(v) ((M)(1u << (v)))
static int n;
static M adj[16];
typedef struct { M unseen, open, up[16], bef[16]; } St;
static char word[40];

// table of failed states (open addressing, full keys)
static St *tab; static uint8_t *used; static uint64_t cap, cnt;
static uint64_t hsh(const St *s) {
    const uint64_t *p = (const uint64_t *)s; uint64_t h = 0x9e3779b97f4a7c15ULL;
    for (unsigned i = 0; i < sizeof(St) / 8; i++) { h ^= p[i]; h *= 0xff51afd7ed558ccdULL; h ^= h >> 32; }
    return h;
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
    // 1. pick v: all its neighbours created, no open upper neighbour, nothing that must precede it
    for (int v = 0; v < n; v++) {
        if (!(s.open & B(v)) || (adj[v] & s.unseen) || s.up[v] || s.bef[v]) continue;
        St c = s;
        c.open &= ~B(v);
        for (int x = 0; x < n; x++) { c.up[x] &= ~B(v); c.bef[x] &= ~B(v); }
        word[t] = "0123456789abcdef"[v];
        if (rec(c, t + 1)) return 1;
    }
    // 2. create y
    for (int y = 0; y < n; y++) {
        if (!(s.unseen & B(y))) continue;
        M low = adj[y] & s.open;                 // the lower neighbours (all open, by (S1))
        if (adj[y] & ~s.unseen & ~s.open) continue;   // a neighbour already picked: excluded by (S1)
        int ok = 1; M ws = 0; int repeated = 0, wadj = 0;
        for (int u = 0; u < n && ok; u++) {
            if (!(low & B(u))) continue;
            M w = s.up[u];
            if (w & (w - 1)) { ok = 0; break; }              // two open upper neighbours
            if (!w) continue;
            int wi = __builtin_ctz(w);
            if (s.up[wi]) { ok = 0; break; }                 // w has an open upper neighbour
            if (ws & w) repeated = 1;
            if (adj[y] & w) wadj = 1;
            ws |= w;
        }
        if (!ok) continue;
        // 2a. ordinary creation (S2): the vertices w are picked before y
        {
            St c = s;
            c.unseen &= ~B(y); c.open |= B(y);
            for (int u = 0; u < n; u++) if (low & B(u)) c.up[u] |= B(y);
            c.up[y] = 0; c.bef[y] = ws;
            word[t] = "0123456789abcdef"[y];
            if (rec(c, t + 1)) return 1;
        }
        // 2b. sink (S3): all neighbours created, the vertices w pairwise different and not adjacent to y
        if (!(adj[y] & s.unseen) && !repeated && !wadj) {
            St c = s;
            c.unseen &= ~B(y);
            word[t] = word[t + 1] = "0123456789abcdef"[y];
            if (rec(c, t + 2)) return 1;
        }
    }
    put(&s);
    return 0;
}

int main(void) {
    char line[256];
    while (fgets(line, sizeof line, stdin)) {
        char *g = strtok(line, " \t\r\n");
        if (!g || *g == '#') continue;
        n = g[0] - 63;
        if (n < 1 || n > 16) { fprintf(stderr, "graph not supported: %s\n", g); return 1; }
        memset(adj, 0, sizeof adj);
        int k = 0;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, k++)
            if ((g[1 + k / 6] - 63) & (1 << (5 - k % 6))) { adj[i] |= B(j); adj[j] |= B(i); }
        free(tab); free(used); tab = NULL; used = NULL; cap = 0; cnt = 0; grow();
        St s; memset(&s, 0, sizeof s); s.unseen = (M)((1u << n) - 1);
        if (rec(s, 0)) printf("%s %s\n", g, word); else printf("%s NONE\n", g);
        fprintf(stderr, "%s failed states %llu\n", g, (unsigned long long)cnt);
        fflush(stdout);
    }
    return 0;
}
