// Exhaustive search for schedules with sinks (PROOF.md, Section 9), for graph6 of order <= 16.
//   cc -O2 -o sinkc sinkc.c ;  geng -q -t 12 | ./sinkc
// Output, one line per graph: "<graph6> <word>" or "<graph6> NONE"; in the word every vertex (a
// digit in base 16) occurs twice, first for its creation, then for its pick.  The words are
// checked by checkc.c and by "sinks.py check", which do not share anything with this search.
// See sinkc_notes.md for the exchange arguments and the state invariant.
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <inttypes.h>

typedef unsigned Mask;
#define BIT(v) (1u << (v))
#define EACH(v, bits) for (Mask v##_m = (bits), v; v##_m && ((v = __builtin_ctz(v##_m)), 1); v##_m &= v##_m - 1)

static Mask adj[16];
static const char digits[] = "0123456789abcdef";
static char word[33];
static uint64_t calls, hits;

// need[v] lists the vertices that must be picked before v. Adjacent
// members are precisely v's open upper neighbours (triangles excluded).
typedef struct {
    uint16_t unseen, open;
    uint16_t need[16];
} State;
typedef struct { uint32_t generation; State state; } Entry;
#define SIZE (1u << 18)
static Entry failed[SIZE];
static uint32_t generation;

static inline unsigned slot(const State *s) {
    uint64_t h = s->unseen | ((uint64_t)s->open << 16);
    for (int i = 0; i < 16; i += 4) {
        uint64_t x;
        memcpy(&x, &s->need[i], 8);
        h = (h ^ x) * UINT64_C(0x9e3779b97f4a7c15);
    }
    return h >> (64-18);
}

static int search(State s, int t) {
    ++calls;
    // Take any legal pick immediately, repeating to exhaustion.
    for (;;) {
        Mask ready = 0;
        EACH(v, s.open)
            if (!s.need[v] && !(adj[v] & s.unseen)) ready |= BIT(v);
        if (!ready) break;
        EACH(v, ready) word[t++] = digits[v];
        s.open &= ~ready;
        EACH(v, s.open) s.need[v] &= ~ready;
    }
    if (!s.unseen) return !s.open; // left-over dependencies would form a cycle

    Entry *e = &failed[slot(&s)];
    if (e->generation == generation && !memcmp(&s, &e->state, sizeof s)) {
        ++hits;
        return 0;
    }

    // Compute the shared local test once per open vertex.
    Mask blocked = 0;
    EACH(u, s.open) {
        Mask w = s.need[u] & adj[u];
        if (w && ((w & (w-1)) || (s.need[__builtin_ctz(w)] & adj[__builtin_ctz(w)])))
            blocked |= adj[u];
    }
    Mask choices = s.unseen & ~blocked;
    // Try all eligible immediate sinks first. One suffices if available.
    EACH(y, choices) {
        if (adj[y] & s.unseen) continue;
        Mask seen = 0;
        int ok = 1;
        EACH(u, adj[y]) {
            Mask w = s.need[u] & adj[u];
            if (seen & w) { ok = 0; break; }
            seen |= w;
        }
        if (ok) {
            State child = s;
            child.unseen ^= BIT(y);
            word[t] = word[t+1] = digits[y];
            if (search(child, t+2)) return 1;
            goto dead;
        }
    }

    EACH(y, choices) {
        State child = s;
        child.unseen ^= BIT(y);
        child.open |= BIT(y);
        EACH(u, adj[y] & s.open) {
            child.need[y] |= s.need[u] & adj[u]; // S2
            child.need[u] |= BIT(y);             // S1
        }
        word[t] = digits[y];
        if (search(child, t+1)) return 1;
    }
dead:
    e->generation = generation;
    e->state = s;
    return 0;
}

static int solve(int n) {
    // At the last creation of a triangle S2 and S1 contradict each
    // other, and S3 forbids the adjacent upper neighbour.
    for (int v = 0; v < n; ++v)
        EACH(u, adj[v] & (BIT(v)-1))
            if (adj[v] & adj[u]) return 0;
    if (!++generation) { memset(failed, 0, sizeof failed); ++generation; }
    word[2*n] = 0;
    return search((State){.unseen = BIT(n)-1}, 0);
}

static int decode(const char *g) {
    int n = (unsigned char)g[0]-63;
    if (n < 0 || n > 16 || strlen(g) != 1u+(n*(n-1)+11)/12) return -1;
    memset(adj, 0, sizeof adj);
    int k = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, k++) {
        unsigned x = g[1+k/6]-63;
        if (x > 63) return -1;
        if (x & BIT(5-k%6)) {
            adj[i] |= BIT(j);
            adj[j] |= BIT(i);
        }
    }
    return n;
}

int main(void) {
    char line[1024];
    uint64_t total = 0, found = 0;
    while (fgets(line, sizeof line, stdin)) {
        char *g = strtok(line, " \t\r\n");
        if (!g || *g == '#') continue;
        int n = decode(g);
        if (n < 0) { fprintf(stderr, "Bad graph6: %s\n", g); return 1; }
        int ok = solve(n);
        ++total;
        found += ok;
        printf("%s %s\n", g, ok ? word : "NONE");
    }
    if (ferror(stdin) || fflush(stdout) || ferror(stdout)) return 1;
    fprintf(stderr, "# graphs: %"PRIu64"   with a schedule with sinks: %"PRIu64
            "   without: %"PRIu64"   calls: %"PRIu64"   hits: %"PRIu64"\n",
            total, found, total-found, calls, hits);
    return 0;
}
