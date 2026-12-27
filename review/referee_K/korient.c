/* korient.c -- referee K: Hasse orientations without triple diamond (own implementation).
 *   korient [-c] [-m] < graphs.g6
 *   output: g6 m=<edges> notd=<number of Hasse orientations without triple diamond>
 *           cover=<0/1> [minimal=<...>]
 *   -c : existence only (stop at the first one) instead of counting
 *   -m : test of minimality: the graph is bad and every deletion of an edge gives a good graph;
 *        prints minimal=yes or minimal=no(edge a-b) with the first edge whose deletion leaves a bad graph.
 * Search edge by edge; the three forbidden properties (cycle, shortcut, triple diamond) are
 * monotone in the set of arcs, so the search is pruned as soon as one of them appears. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int set;
static int n, m;
static set adj[32];
static int ea[512], eb[512];
static set out[32], in_[32];
static long long cnt; static int stop_first, want_td, hasse_count, linkmode, vdel;

static set reach_from(int v) { /* descendientes estrictos */
    set seen = 0, fr = out[v];
    while (fr) { int z = __builtin_ctz(fr); fr &= fr - 1; if (seen >> z & 1) continue; seen |= 1u << z; fr |= out[z] & ~seen; }
    return seen;
}
static set reach_to(int v) {
    set seen = 0, fr = in_[v];
    while (fr) { int z = __builtin_ctz(fr); fr &= fr - 1; if (seen >> z & 1) continue; seen |= 1u << z; fr |= in_[z] & ~seen; }
    return seen;
}
static int ok_add(int x, int y) { /* se puede anadir x->y? (el arco aun no esta) */
    set dy = reach_from(y), ax = reach_to(x);
    if (dy >> x & 1 || x == y) return 0;                 /* ciclo */
    if (reach_from(x) >> y & 1) return 0;                /* x->y seria atajo */
    set A = ax | (1u << x), Bm = dy | (1u << y);
    set a = A;
    while (a) { int p = __builtin_ctz(a); a &= a - 1;
        set q = out[p] & Bm;
        if (p == x) q &= ~(1u << y);
        if (q) return 0;                                  /* arco p->q con camino p..x->y..q */
    }
    if (want_td) {
        set zz = out[y];
        while (zz) { int z = __builtin_ctz(zz); zz &= zz - 1;
            int c = __builtin_popcount(out[x] & in_[z]) + 1; if (c >= 3) return 0; }
        set uu = in_[x];
        while (uu) { int u = __builtin_ctz(uu); uu &= uu - 1;
            int c = __builtin_popcount(out[u] & in_[y]) + 1; if (c >= 3) return 0; }
    }
    return 1;
}
static long long nlinked;
static int linked(void) { /* hay u con tres out-vecinos dos a dos con descendiente comun? */
    set d[32];
    for (int v = 0; v < n; v++) d[v] = reach_from(v);
    for (int u = 0; u < n; u++) {
        int o[32], k = 0; set s = out[u];
        while (s) { o[k++] = __builtin_ctz(s); s &= s - 1; }
        for (int a = 0; a < k; a++) for (int b = a + 1; b < k; b++) if (d[o[a]] & d[o[b]])
            for (int c = b + 1; c < k; c++) if ((d[o[a]] & d[o[c]]) && (d[o[b]] & d[o[c]])) return 1;
    }
    return 0;
}
static int rec(int k) {
    if (k == m) { cnt++; if (want_td && linked()) nlinked++; return stop_first; }
    int e[2][2] = {{ea[k], eb[k]}, {eb[k], ea[k]}};
    for (int d = 0; d < 2; d++) {
        int x = e[d][0], y = e[d][1];
        if (!ok_add(x, y)) continue;
        out[x] |= 1u << y; in_[y] |= 1u << x;
        int r = rec(k + 1);
        out[x] &= ~(1u << y); in_[y] &= ~(1u << x);
        if (r) return 1;
    }
    return 0;
}
static void order_edges(void) { /* aristas en orden BFS para podar pronto */
    int ord[32], seen[32] = {0}, h = 0, t = 0, used[512] = {0}, k = 0;
    int A[512], Bv[512];
    for (int s = 0; s < n; s++) {
        if (seen[s]) continue;
        seen[s] = 1; ord[t++] = s;
        while (h < t) { int v = ord[h++];
            for (int i = 0; i < m; i++) if (!used[i] && (ea[i] == v || eb[i] == v)) {
                int o = ea[i] == v ? eb[i] : ea[i];
                /* aristas hacia vertices ya vistos primero */
                if (seen[o]) { used[i] = 1; A[k] = ea[i]; Bv[k] = eb[i]; k++; }
            }
            for (int i = 0; i < m; i++) if (!used[i] && (ea[i] == v || eb[i] == v)) {
                int o = ea[i] == v ? eb[i] : ea[i];
                if (!seen[o]) { seen[o] = 1; ord[t++] = o; }
                used[i] = 1; A[k] = ea[i]; Bv[k] = eb[i]; k++;
            }
        }
    }
    memcpy(ea, A, sizeof(int) * m); memcpy(eb, Bv, sizeof(int) * m);
}
static long long run(int first, int td) {
    memset(out, 0, sizeof out); memset(in_, 0, sizeof in_);
    cnt = 0; stop_first = first; want_td = td;
    order_edges();
    rec(0);
    return cnt;
}
static void load_edges(void) {
    m = 0;
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (adj[i] >> j & 1) { ea[m] = i; eb[m] = j; m++; }
}
int main(int argc, char **argv) {
    int onlyc = 0, mini = 0;
    for (int i = 1; i < argc; i++) { if (!strcmp(argv[i], "-h")) hasse_count = 1; if (!strcmp(argv[i], "-L")) linkmode = 1; if (!strcmp(argv[i], "-v")) vdel = 1; }
    for (int i = 1; i < argc; i++) { if (!strcmp(argv[i], "-c")) onlyc = 1; if (!strcmp(argv[i], "-m")) mini = 1; }
    char line[512];
    while (fgets(line, sizeof line, stdin)) {
        if (line[0] == '#' || line[0] == '\n') continue;
        char g[256]; sscanf(line, "%255s", g);
        n = g[0] - 63;
        memset(adj, 0, sizeof adj);
        int k = 0;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, k++)
            if ((g[1 + k / 6] - 63) >> (5 - k % 6) & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
        if (vdel) {
            set sv[32]; memcpy(sv, adj, sizeof sv); int bv = -1;
            for (int v = 0; v < n && bv < 0; v++) {
                for (int z = 0; z < n; z++) adj[z] = sv[z] & ~(1u << v);
                adj[v] = 0; load_edges();
                if (run(1, 1) == 0) bv = v;
            }
            memcpy(adj, sv, sizeof sv);
            printf("%s vdel=%d\n", g, bv); fflush(stdout); continue;
        }
        load_edges();
        int m0 = m;
        nlinked = 0; long long c = run(onlyc, 1); long long nlk = nlinked; nlinked = nlk;
        load_edges();
        long long cv = run(hasse_count ? 0 : 1, 0);
        long long nl = nlinked; printf("%s m=%d notd=%lld cover=%lld", g, m0, c, cv);
        if (linkmode) printf(" linked=%lld", nl);
        if (mini) {
            int res = (c == 0);
            int iso = 0; for (int v = 0; v < n; v++) if (!adj[v]) iso = 1;
            if (!res) printf(" minimal=no(good)");
            else if (iso) printf(" minimal=no(isolated)");
            else {
                int E1[512], E2[512];
                load_edges(); int mm = m; memcpy(E1, ea, sizeof(int) * mm); memcpy(E2, eb, sizeof(int) * mm);
                int bad = -1;
                for (int i = 0; i < mm && bad < 0; i++) {
                    adj[E1[i]] &= ~(1u << E2[i]); adj[E2[i]] &= ~(1u << E1[i]);
                    load_edges();
                    if (run(1, 1) == 0) bad = i;
                    adj[E1[i]] |= 1u << E2[i]; adj[E2[i]] |= 1u << E1[i];
                }
                if (bad < 0) printf(" minimal=yes"); else printf(" minimal=no(edge %d-%d)", E1[bad], E2[bad]);
            }
        }
        printf("\n"); fflush(stdout);
    }
    return 0;
}
