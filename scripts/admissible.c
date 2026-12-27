/* admissible.c -- admissible orders (PROOF.md, Section 10, Proposition 10.6).
 *
 * A linear order < of the vertices of a graph is ADMISSIBLE if, when every edge is oriented from
 * its smaller end to its larger end,
 *   (L1) no arc x -> y is accompanied by another directed path from x to y, and
 *   (L2) there are no five distinct vertices u, a, b, c, z with
 *        u -> a, u -> b, u -> c, a -> z, b -> z, a < c, b < c and c < z.
 * The orientation induced by an admissible order is a Hasse orientation without triple diamond.
 *
 * For every graph of the input (graph6, at most 16 vertices) the program enumerates ALL Hasse
 * orientations without triple diamond (backtracking over the edges) and decides for each of them
 * whether it has a linear extension satisfying (L2).  Whether a vertex c may be placed next
 * depends only on the SET P of the vertices placed so far: c may be placed if all its
 * in-neighbours are in P and there are no u -> c and a, b in P with u -> a, u -> b and a common
 * out-neighbour of a and b outside P and different from c.  So the linear extensions are searched
 * by a depth-first search over the subsets P, with a table of the subsets already visited.
 *
 * Output, one line per graph:
 *   <graph6> bad                                  no Hasse orientation without triple diamond
 *   <graph6> admissible <orientations> <order>    <orientations> = number of Hasse orientations
 *                                                 without triple diamond examined until an
 *                                                 admissible order was found; the order lists the
 *                                                 vertices (digits in base 36) from smallest to
 *                                                 largest
 *   <graph6> NONE <orientations>                  the graph has <orientations> Hasse orientations
 *                                                 without triple diamond, none of which has a
 *                                                 linear extension with (L2)
 * With the option -a the search does not stop at the first admissible order and the line is
 *   <graph6> count <orientations> <orientations that have an admissible linear extension>
 *
 *   cc -O2 -o admissible admissible.c ;  ./admissible < graphs.g6
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 16
static int n, m, count_all;
static unsigned adj[MAXN], out[MAXN], in_[MAXN];
static int ea[MAXN * MAXN], eb[MAXN * MAXN];
static unsigned long long orientations, with_order;
static char order[MAXN + 1];
static uint8_t *visited;            /* one byte per subset of the vertices */
static unsigned common[MAXN][MAXN]; /* common out-neighbours of two vertices */

/* Is the partial orientation acyclic, without shortcut and without triple diamond? */
static int partial_ok(void) {
    unsigned reach[MAXN];
    for (int v = 0; v < n; v++) reach[v] = out[v];
    for (int changed = 1; changed;) {
        changed = 0;
        for (int v = 0; v < n; v++) {
            unsigned r = reach[v];
            for (unsigned x = reach[v]; x; x &= x - 1) r |= reach[__builtin_ctz(x)];
            if (r != reach[v]) { reach[v] = r; changed = 1; }
        }
    }
    for (int v = 0; v < n; v++) {
        if ((reach[v] >> v) & 1) return 0;
        for (unsigned x = out[v]; x; x &= x - 1)
            if (reach[__builtin_ctz(x)] & out[v]) return 0;
    }
    for (int u = 0; u < n; u++)
        for (int z = 0; z < n; z++)
            if (u != z && __builtin_popcount(out[u] & in_[z]) >= 3) return 0;
    return 1;
}

/* May c be placed immediately after the set P? */
static int may_place(unsigned P, int c) {
    if (in_[c] & ~P) return 0;
    for (unsigned us = in_[c]; us; us &= us - 1) {
        int u = __builtin_ctz(us);
        unsigned A = out[u] & P;
        for (unsigned as = A; as; as &= as - 1) {
            int a = __builtin_ctz(as);
            for (unsigned bs = as & (as - 1); bs; bs &= bs - 1) {
                int b = __builtin_ctz(bs);
                if (common[a][b] & ~P & ~(1u << c)) return 0;
            }
        }
    }
    return 1;
}

static int extend(unsigned P, int k) {
    if (k == n) return 1;
    if (visited[P]) return 0;
    visited[P] = 1;
    for (int c = 0; c < n; c++) {
        if ((P >> c) & 1) continue;
        if (!may_place(P, c)) continue;
        order[k] = "0123456789abcdefghijklmnopqrstuvwxyz"[c];
        if (extend(P | (1u << c), k + 1)) return 1;
    }
    return 0;
}

static int has_admissible_extension(void) {
    for (int a = 0; a < n; a++)
        for (int b = 0; b < n; b++) common[a][b] = out[a] & out[b];
    memset(visited, 0, (size_t)1 << n);
    order[n] = 0;
    return extend(0, 0);
}

/* returns 1 to stop the enumeration */
static int search(int k) {
    if (k == m) {
        orientations++;
        if (has_admissible_extension()) { with_order++; return !count_all; }
        return 0;
    }
    for (int d = 0; d < 2; d++) {
        int x = d ? eb[k] : ea[k], y = d ? ea[k] : eb[k];
        out[x] |= 1u << y; in_[y] |= 1u << x;
        if (partial_ok() && search(k + 1)) return 1;
        out[x] &= ~(1u << y); in_[y] &= ~(1u << x);
    }
    return 0;
}

static int decode(const char *g) {
    int k = 0, nn = (unsigned char)g[0] - 63;
    if (nn < 1 || nn > MAXN || strlen(g) != 1u + (size_t)(nn * (nn - 1) + 11) / 12) return -1;
    memset(adj, 0, sizeof adj);
    for (int j = 1; j < nn; j++)
        for (int i = 0; i < j; i++, k++) {
            int x = (unsigned char)g[1 + k / 6] - 63;
            if (x < 0 || x > 63) return -1;
            if ((x >> (5 - k % 6)) & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
        }
    return nn;
}

int main(int argc, char **argv) {
    char g[200];
    unsigned long long total = 0, bad = 0, adm = 0, none = 0;
    count_all = argc > 1 && !strcmp(argv[1], "-a");
    visited = malloc((size_t)1 << MAXN);
    if (!visited) return 2;
    while (scanf("%199s", g) == 1) {
        if (g[0] == '#') { int ch; while ((ch = getchar()) != '\n' && ch != EOF) {} continue; }
        n = decode(g);
        if (n < 1) { fprintf(stderr, "bad graph6 code: %s\n", g); return 1; }
        total++;
        /* the edges in an order in which every vertex is preceded by many of its neighbours */
        int ord[MAXN], placed = 0; unsigned done = 0;
        while (placed < n) {
            int best = -1, bb = -1, bd = -1;
            for (int v = 0; v < n; v++) {
                if ((done >> v) & 1) continue;
                int b = __builtin_popcount(adj[v] & done), d = __builtin_popcount(adj[v]);
                if (b > bb || (b == bb && d > bd)) { best = v; bb = b; bd = d; }
            }
            ord[placed++] = best; done |= 1u << best;
        }
        m = 0;
        for (int k = 0; k < n; k++)
            for (int l = 0; l < k; l++)
                if ((adj[ord[k]] >> ord[l]) & 1) { ea[m] = ord[l]; eb[m] = ord[k]; m++; }
        memset(out, 0, sizeof out); memset(in_, 0, sizeof in_);
        orientations = with_order = 0;
        int found = search(0);
        if (count_all) {
            printf("%s count %llu %llu\n", g, orientations, with_order);
            if (!orientations) bad++; else if (with_order) adm++; else none++;
        } else if (found) { adm++; printf("%s admissible %llu %s\n", g, orientations, order); }
        else if (orientations) { none++; printf("%s NONE %llu\n", g, orientations); }
        else { bad++; printf("%s bad\n", g); }
        fflush(stdout);
    }
    fprintf(stderr, "# graphs: %llu   without Hasse orientation without triple diamond: %llu   "
                    "with an admissible order: %llu   with such an orientation but without admissible order: %llu\n",
            total, bad, adm, none);
    return 0;
}
