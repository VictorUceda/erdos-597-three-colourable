/* orientc.c -- Hasse orientations without triple diamond (PROOF.md, Section 10): exhaustive search.
 *
 * An acyclic orientation is a Hasse orientation if no arc x -> y is accompanied by another
 * directed path from x to y; a triple diamond is a pair u, z with three directed paths
 * u -> w -> z.  Call a graph "good" if it has a Hasse orientation without triple diamond.
 *
 *   cc -O2 -o orientc orientc.c
 *   orientc    < graphs.g6   one line per graph: "<graph6> good <word>" or "<graph6> bad".
 *                            The k-th symbol of the word gives the direction of the k-th edge
 *                            ij (i < j, edges in lexicographic order): '>' is i -> j, '<' is
 *                            j -> i.  "python3 orientations.py verify" re-checks these words.
 *   orientc -m < graphs.g6   for a graph that is not good: "<graph6> minimal" if it has no
 *                            isolated vertex and every graph obtained by deleting one edge is
 *                            good (then every proper subgraph is good), otherwise
 *                            "<graph6> not-minimal <a>-<b>" (an edge whose deletion leaves a
 *                            graph that is not good) or "<graph6> not-minimal isolated <v>".
 *                            For a good graph: "<graph6> good".
 *   orientc -f FILE < graphs.g6
 *                            filter: the graphs that are good are copied to stdout (graph6 only)
 *                            and the others are written to FILE.
 *   orientc -c < graphs.g6   "<graph6> good", "<graph6> cover" (the graph has a Hasse orientation,
 *                            but each one contains a triple diamond) or "<graph6> noncover" (it
 *                            has no Hasse orientation), as "python3 orientations.py classify".
 *
 * Graphs with at most 16 vertices, in graph6 format; text after the graph6 code is ignored.
 *
 * The search orients the edges one by one and abandons a partial orientation as soon as it
 * contains a directed cycle, an arc with a second directed path between its ends, or a triple
 * diamond.  These three defects persist when further arcs are added, so nothing is lost.  The
 * first edge is oriented in one way only: reversing all arcs of an orientation preserves the
 * three conditions.  The test admissible() is a direct transcription of the definitions (it is
 * recomputed from scratch at every step; there is no incremental bookkeeping).
 */
#include <stdio.h>
#include <string.h>

#define MAXN 16
static int n, m;
static unsigned adj[MAXN], out[MAXN], in_[MAXN];
static int ea[MAXN * MAXN], eb[MAXN * MAXN];
static unsigned long long nodes;
static int allow_triple_diamonds;       /* set in mode -c to decide whether the graph is a cover graph */

static int admissible(void) {
    unsigned reach[MAXN];               /* reach[v]: reachable from v by a directed path of length >= 1 */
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
        if ((reach[v] >> v) & 1) return 0;                          /* directed cycle */
        for (unsigned x = out[v]; x; x &= x - 1)
            if (reach[__builtin_ctz(x)] & out[v]) return 0;         /* v -> z ~> y and v -> y */
    }
    if (allow_triple_diamonds) return 1;
    for (int u = 0; u < n; u++)
        for (int z = 0; z < n; z++)
            if (u != z && __builtin_popcount(out[u] & in_[z]) >= 3) return 0;   /* triple diamond */
    return 1;
}

static int search(int k) {
    ++nodes;
    if (k == m) return 1;
    for (int d = 0; d < 2; d++) {
        int x = d ? eb[k] : ea[k], y = d ? ea[k] : eb[k];
        if (k == 0 && d == 1) break;
        out[x] |= 1u << y; in_[y] |= 1u << x;
        if (admissible() && search(k + 1)) return 1;
        out[x] &= ~(1u << y); in_[y] &= ~(1u << x);
    }
    return 0;
}

/* Is the graph given by adj[] good?  On success out[] holds the orientation found. */
static int good(void) {
    int order[MAXN], placed = 0;
    unsigned done = 0;
    /* vertex order: repeatedly a vertex with the largest number of neighbours already placed
       (ties: larger degree); the edges are taken in the order in which their later end is placed */
    while (placed < n) {
        int best = -1, bb = -1, bd = -1;
        for (int v = 0; v < n; v++) {
            if ((done >> v) & 1) continue;
            int b = __builtin_popcount(adj[v] & done), d = __builtin_popcount(adj[v]);
            if (b > bb || (b == bb && d > bd)) { best = v; bb = b; bd = d; }
        }
        order[placed++] = best; done |= 1u << best;
    }
    m = 0;
    for (int k = 0; k < n; k++)
        for (int l = 0; l < k; l++)
            if ((adj[order[k]] >> order[l]) & 1) { ea[m] = order[l]; eb[m] = order[k]; m++; }
    memset(out, 0, sizeof out);
    memset(in_, 0, sizeof in_);
    return search(0);
}

static int decode(const char *g) {
    int k = 0, nn = (unsigned char)g[0] - 63;
    if (nn < 0 || nn > MAXN || strlen(g) != 1u + (size_t)(nn * (nn - 1) + 11) / 12) return -1;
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
    char line[1024];
    int minimal_mode = argc > 1 && !strcmp(argv[1], "-m");
    int classify_mode = argc > 1 && !strcmp(argv[1], "-c");
    FILE *rejected = NULL;
    if (argc > 2 && !strcmp(argv[1], "-f") && !(rejected = fopen(argv[2], "w"))) { perror(argv[2]); return 2; }
    unsigned long long total = 0, ngood = 0, nmin = 0, ncover = 0;
    while (fgets(line, sizeof line, stdin)) {
        char *g = strtok(line, " \t\r\n");
        if (!g || *g == '#') continue;
        if ((n = decode(g)) < 0) { fprintf(stderr, "bad graph6: %s\n", g); return 1; }
        ++total;
        if (rejected) {
            if (good()) { ++ngood; puts(g); } else fprintf(rejected, "%s\n", g);
            continue;
        }
        if (good()) {
            ++ngood;
            if (minimal_mode || classify_mode) { printf("%s good\n", g); continue; }
            printf("%s good ", g);
            for (int i = 0; i < n; i++)
                for (int j = i + 1; j < n; j++)
                    if ((adj[i] >> j) & 1) putchar((out[i] >> j) & 1 ? '>' : '<');
            putchar('\n');
            continue;
        }
        if (classify_mode) {
            allow_triple_diamonds = 1;
            int cover = good();
            allow_triple_diamonds = 0;
            ncover += cover;
            printf("%s %s\n", g, cover ? "cover" : "noncover");
            continue;
        }
        if (!minimal_mode) { printf("%s bad\n", g); continue; }
        int iso = -1, wa = -1, wb = -1;
        for (int v = 0; v < n && iso < 0; v++) if (!adj[v]) iso = v;
        if (iso >= 0) { printf("%s not-minimal isolated %d\n", g, iso); continue; }
        for (int a = 0; a < n && wa < 0; a++)
            for (int b = a + 1; b < n && wa < 0; b++) {
                if (!((adj[a] >> b) & 1)) continue;
                adj[a] &= ~(1u << b); adj[b] &= ~(1u << a);
                if (!good()) { wa = a; wb = b; }
                adj[a] |= 1u << b; adj[b] |= 1u << a;
            }
        if (wa >= 0) printf("%s not-minimal %d-%d\n", g, wa, wb);
        else { ++nmin; printf("%s minimal\n", g); }
    }
    if (ferror(stdin) || fflush(stdout) || ferror(stdout)) return 1;
    if (rejected && (ferror(rejected) || fclose(rejected))) return 1;
    fprintf(stderr, "# graphs: %llu   good: %llu   not good: %llu", total, ngood, total - ngood);
    if (minimal_mode) fprintf(stderr, "   minimal: %llu", nmin);
    if (classify_mode) fprintf(stderr, "   cover: %llu   noncover: %llu", ncover, total - ngood - ncover);
    fprintf(stderr, "   search nodes: %llu\n", nodes);
    return 0;
}
