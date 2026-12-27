/* kbrute_adm.c -- referee K: brute force over the n! permutations; counts the admissible
 * orders ((L1) and (L2) checked directly on the induced orientation).
 * output: g6 <number of admissible orders> <number of permutations> */
#include <stdio.h>
#include <string.h>
typedef unsigned set;
static int n; static set adj[16];
static int perm[16], pos[16];
static long long good, tot;
static int admissible(void) {
    set out[16], desc[16];
    for (int v = 0; v < n; v++) { out[v] = 0; for (int z = 0; z < n; z++) if ((adj[v] >> z & 1) && pos[z] > pos[v]) out[v] |= 1u << z; }
    for (int i = n - 1; i >= 0; i--) { int v = perm[i]; desc[v] = 0; for (int z = 0; z < n; z++) if (out[v] >> z & 1) desc[v] |= (1u << z) | desc[z]; }
    /* L1 */
    for (int x = 0; x < n; x++) for (int y = 0; y < n; y++) if (out[x] >> y & 1)
        for (int z = 0; z < n; z++) if (z != y && (out[x] >> z & 1) && (desc[z] >> y & 1)) return 0;
    /* L2: cinco vertices distintos */
    for (int u = 0; u < n; u++) for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) for (int c = 0; c < n; c++) for (int z = 0; z < n; z++) {
        if (a == b || a == c || b == c || z == u || z == a || z == b || z == c || u == a || u == b || u == c) continue;
        if ((out[u] >> a & 1) && (out[u] >> b & 1) && (out[u] >> c & 1) && (out[a] >> z & 1) && (out[b] >> z & 1)
            && pos[a] < pos[c] && pos[b] < pos[c] && pos[c] < pos[z]) return 0;
    }
    return 1;
}
static void rec(int k, set usedm) {
    if (k == n) { for (int i = 0; i < n; i++) pos[perm[i]] = i; tot++; good += admissible(); return; }
    for (int v = 0; v < n; v++) if (!(usedm >> v & 1)) { perm[k] = v; rec(k + 1, usedm | 1u << v); }
}
int main(void) {
    char g[128];
    while (scanf("%127s", g) == 1) {
        n = g[0] - 63; memset(adj, 0, sizeof adj); int k = 0;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, k++)
            if ((g[1 + k / 6] - 63) >> (5 - k % 6) & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
        good = tot = 0; rec(0, 0);
        printf("%s %lld %lld\n", g, good, tot); fflush(stdout);
    }
    return 0;
}
