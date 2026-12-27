/* ksearch.c -- independent exhaustive search (referee K) for "schedules with sinks and
 * couplings" (PROOF.md, the definition in Section 9), written without reading couplec.c.
 *   ksearch [-s] < graphs.g6      ->  "<g6> <word>"  or  "<g6> NONE"
 *   -s : schedules with sinks only (no lower neighbour with two open upper neighbours).
 * DFS over prefixes.  At the creation of y it branches: branch (S2+) (the constraints "v is
 * picked before y" of (S2+)(b) are recorded) and branch (S3+) (y must be picked at the next event).
 * Memo of failed states: key = (created, picked, open vertices in order of creation,
 * constraints among open vertices, live couplings, forced vertex).  See REPORT_K.md. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXN 16
typedef unsigned int set;
static int n;
static set adj[MAXN];
static int pos[MAXN];           /* indice de creacion (orden), -1 si no creado */
static int ncreated;
static set created, picked;
static set need[MAXN];          /* need[y]: deben recogerse antes que y */
static int forced = -1;
static int cu[64], cw[64], cx[64], ncoup; /* acoplamientos vivos */
static int seq[2 * MAXN], seqlen;
static int maxou = 2;
static long long nodes;

/* ---- memo: huella de 128 bits de la clave completa (dos hashes independientes) ---- */
#define KEYW 20
typedef struct { uint64_t k[KEYW]; } key_t2;
typedef struct { uint64_t h1; uint32_t h2; uint32_t gen; } ent;
static ent *tab; static uint32_t curgen;
static size_t tabsize = (size_t)1 << 25, tabfill; static int memo_full;
static int popc(set s) { return __builtin_popcount(s); }
static set open_set(void) { return created & ~picked; }
static set ou(int v) { /* vecinos superiores abiertos de v */
    set s = adj[v] & open_set(), r = 0;
    while (s) { int z = __builtin_ctz(s); s &= s - 1; if (pos[z] > pos[v]) r |= 1u << z; }
    return r;
}

static void makekey(key_t2 *K) {
    /* clave: creados, recogidos, forzado; para cada abierto v: superiores abiertos, need entre
       abiertos, y los abiertos creados antes que v con un vecino inferior abierto comun;
       acoplamientos vivos ordenados */
    unsigned char b[KEYW * 8]; memset(b, 0, sizeof b);
    int p = 0; set op = open_set();
    b[p++] = created & 255; b[p++] = created >> 8; b[p++] = picked & 255; b[p++] = picked >> 8;
    b[p++] = (unsigned char)(forced + 1);
    for (int v = 0; v < n; v++) if (op >> v & 1) {
        set u = ou(v), r = need[v] & op, e = 0;
        for (int a = 0; a < n; a++) if ((op >> a & 1) && a != v && pos[a] < pos[v]) {
            set common = adj[a] & adj[v] & op, cl = 0;
            while (common) { int c = __builtin_ctz(common); common &= common - 1; if (pos[c] < pos[a] && pos[c] < pos[v]) cl = 1; }
            if (cl) e |= 1u << a;
        }
        b[p++] = u & 255; b[p++] = u >> 8; b[p++] = r & 255; b[p++] = r >> 8; b[p++] = e & 255; b[p++] = e >> 8;
    }
    int c[64]; for (int i = 0; i < ncoup; i++) c[i] = cu[i] * 256 + cw[i] * 16 + cx[i];
    for (int i = 0; i < ncoup; i++) for (int j = i + 1; j < ncoup; j++) if (c[j] < c[i]) { int t = c[i]; c[i] = c[j]; c[j] = t; }
    for (int i = 0; i < ncoup; i++) { b[p++] = 0xfe; b[p++] = c[i] >> 8; b[p++] = c[i] & 255; }
    if (p > KEYW * 8) { fprintf(stderr, "clave demasiado larga\n"); exit(2); }
    memcpy(K->k, b, sizeof b);
}
static uint64_t hk(const key_t2 *K, uint64_t seed) { uint64_t h = seed; for (int i = 0; i < KEYW; i++) { h ^= K->k[i]; h *= 0x100000001b3ULL; h ^= h >> 31; h *= 0x9e3779b97f4a7c15ULL; } return h ^ (h >> 33); }
static int memo_has(const key_t2 *K) {
    uint64_t a = hk(K, 1469598103934665603ULL); uint32_t b = (uint32_t)hk(K, 0x51ed270b27dd1e3fULL);
    size_t i = a & (tabsize - 1);
    while (tab[i].gen == curgen) { if (tab[i].h1 == a && tab[i].h2 == b) return 1; i = (i + 1) & (tabsize - 1); }
    return 0;
}
static void memo_add(const key_t2 *K) {
    if (tabfill * 10 > tabsize * 7) { memo_full = 1; return; }
    uint64_t a = hk(K, 1469598103934665603ULL); uint32_t b = (uint32_t)hk(K, 0x51ed270b27dd1e3fULL);
    size_t i = a & (tabsize - 1);
    while (tab[i].gen == curgen) i = (i + 1) & (tabsize - 1);
    tab[i].h1 = a; tab[i].h2 = b; tab[i].gen = curgen; tabfill++;
}

static int bound(int v, int *partner) { /* ligado ahora? */
    int b = 0;
    for (int i = 0; i < ncoup; i++) if (cx[i] == v) { if (partner) partner[b] = cw[i]; b++; }
    return b;
}

static int dfs(void) {
    nodes++;
    if (seqlen == 2 * n) return 1;
    key_t2 K; makekey(&K);
    if (memo_has(&K)) return 0;
    set op = open_set();
    /* picks */
    for (int v = 0; v < n; v++) {
        if (!(op >> v & 1)) continue;
        if (forced >= 0 && v != forced) continue;
        if ((adj[v] & created) != adj[v]) continue;              /* S1: todos los vecinos creados */
        int okp = 1;
        set s = adj[v];
        while (s) { int z = __builtin_ctz(s); s &= s - 1; if (pos[z] > pos[v] && !(picked >> z & 1)) okp = 0; }
        if (!okp) continue;                                       /* S1: superiores recogidos */
        if ((need[v] & picked) != need[v]) continue;              /* (S2+)(b) */
        s = adj[v];                                               /* (C) */
        while (s) { int z = __builtin_ctz(s); s &= s - 1; if (bound(z, NULL)) okp = 0; }
        if (!okp) continue;
        /* aplicar */
        int sv[64][3], ns = 0, savedforced = forced;
        for (int i = 0; i < ncoup; ) {
            if (cw[i] == v) { sv[ns][0] = cu[i]; sv[ns][1] = cw[i]; sv[ns][2] = cx[i]; ns++;
                cu[i] = cu[ncoup - 1]; cw[i] = cw[ncoup - 1]; cx[i] = cx[ncoup - 1]; ncoup--; }
            else i++;
        }
        picked |= 1u << v; forced = -1; seq[seqlen++] = v;
        if (dfs()) return 1;
        seqlen--; picked &= ~(1u << v); forced = savedforced;
        for (int i = 0; i < ns; i++) { cu[ncoup] = sv[i][0]; cw[ncoup] = sv[i][1]; cx[ncoup] = sv[i][2]; ncoup++; }
    }
    if (forced >= 0) { memo_add(&K); return 0; }
    /* creaciones */
    for (int y = 0; y < n; y++) {
        if (created >> y & 1) continue;
        if (adj[y] & picked) continue;                            /* S1 */
        set lower = adj[y] & created;
        /* (S2+) estatico */
        int s2 = 1; set needy = 0; int su[MAXN], sw[MAXN], sx[MAXN], nst = 0;
        set l = lower;
        while (l && s2) {
            int u = __builtin_ctz(l); l &= l - 1;
            set o = ou(u);
            int k = popc(o);
            if (k > maxou) { s2 = 0; break; }
            set oo = o;
            while (oo) { int z = __builtin_ctz(oo); oo &= oo - 1; if (ou(z)) s2 = 0; needy |= 1u << z; }
            if (!s2) break;
            if (k == 1) { int z = __builtin_ctz(o); if (bound(z, NULL)) { s2 = 0; break; } }
            if (k == 2) {
                int a = __builtin_ctz(o), b = 31 - __builtin_clz(o);
                int w = pos[a] < pos[b] ? a : b, x = pos[a] < pos[b] ? b : a;
                if (bound(w, NULL)) { s2 = 0; break; }
                int part[64], nb = bound(x, part);
                for (int i = 0; i < nb; i++) if (part[i] != w) s2 = 0;
                if (!s2) break;
                su[nst] = u; sw[nst] = w; sx[nst] = x; nst++;
            }
            if (bound(u, NULL) && o) { s2 = 0; break; }
        }
        if (s2) for (int i = 0; i < nst; i++) for (int j = 0; j < nst; j++) {
            if (sx[i] == sw[j]) s2 = 0;
            if (sx[i] == sx[j] && sw[i] != sw[j]) s2 = 0;
        }
        /* (S3+) estatico */
        int s3 = (lower == adj[y]);
        if (s3) {
            set ws = 0; set l2 = adj[y];
            while (l2 && s3) {
                int u = __builtin_ctz(l2); l2 &= l2 - 1;
                set o = ou(u);
                if (popc(o) > 1 || bound(u, NULL)) { s3 = 0; break; }
                if (o) { int w = __builtin_ctz(o);
                    if (ou(w) || (adj[y] >> w & 1) || bound(w, NULL) || (ws >> w & 1)) { s3 = 0; break; }
                    ws |= 1u << w; }
            }
        }
        if (!s2 && !s3) continue;
        pos[y] = ncreated++; created |= 1u << y; seq[seqlen++] = y;
        if (s2) {
            need[y] = needy; int oc = ncoup;
            for (int i = 0; i < nst; i++) { cu[ncoup] = su[i]; cw[ncoup] = sw[i]; cx[ncoup] = sx[i]; ncoup++; }
            if (dfs()) return 1;
            ncoup = oc; need[y] = 0;
        }
        if (s3) {
            forced = y;
            if (dfs()) return 1;
            forced = -1;
        }
        seqlen--; created &= ~(1u << y); ncreated--; pos[y] = -1;
    }
    memo_add(&K);
    return 0;
}

static int g6(const char *s) {
    int m = s[0] - 63; if (m < 1 || m > MAXN) return -1;
    for (int i = 0; i < m; i++) adj[i] = 0;
    int k = 0; const char *p = s + 1; int bit = 6, cur = 0;
    for (int j = 1; j < m; j++) for (int i = 0; i < j; i++) {
        if (bit == 6) { cur = *p++ - 63; bit = 0; }
        if (cur >> (5 - bit) & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
        bit++; k++;
    }
    return m;
}

int main(int argc, char **argv) {
    for (int i = 1; i < argc; i++) if (!strcmp(argv[i], "-s")) maxou = 1;
    tab = calloc(tabsize, sizeof *tab);
    char line[256];
    const char *B = "0123456789abcdefghijklmnopqrstuvwxyz";
    while (fgets(line, sizeof line, stdin)) {
        if (line[0] == '#' || line[0] == '\n') continue;
        char g[128]; sscanf(line, "%127s", g);
        n = g6(g);
        if (n < 0) { printf("%s BADN\n", g); continue; }
        curgen++; tabfill = 0; memo_full = 0;
        for (int v = 0; v < n; v++) { pos[v] = -1; need[v] = 0; }
        created = picked = 0; ncreated = 0; forced = -1; ncoup = 0; seqlen = 0; nodes = 0;
        if (dfs()) { printf("%s ", g); for (int i = 0; i < seqlen; i++) putchar(B[seq[i]]); printf("\n"); }
        else printf("%s NONE\n", g);
        fflush(stdout);
        fprintf(stderr, "%s nodes %lld memo %zu%s\n", g, nodes, tabfill, memo_full ? " MEMOFULL" : "");
    }
    return 0;
}
