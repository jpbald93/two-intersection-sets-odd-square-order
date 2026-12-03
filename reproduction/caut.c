/* caut.c - automorphism group order of a vertex-coloured graph, using nauty.
   Input format (see mkgraphs.py):
     line 1: n
     line 2: n colour codes (0/1/2 ...)
     line 3: number of edges, then one "u v" per line (0-indexed)
   Usage: ./caut graphfile
*/
#include <stdio.h>
#include <stdlib.h>
#include "nauty.h"

int main(int argc, char *argv[])
{
    if (argc < 2) { fprintf(stderr, "usage: %s graphfile\n", argv[1]); return 2; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror(argv[1]); return 2; }
    int n;
    if (fscanf(f, "%d", &n) != 1) { fprintf(stderr, "bad n\n"); return 2; }
    int *col = (int *) malloc((size_t) n * sizeof(int));
    int maxc = 0;
    for (int i = 0; i < n; i++) { if (fscanf(f, "%d", &col[i]) != 1) { fprintf(stderr, "bad colour\n"); return 2; } if (col[i] > maxc) maxc = col[i]; }
    int ne;
    if (fscanf(f, "%d", &ne) != 1) { fprintf(stderr, "bad ne\n"); return 2; }

    int m = SETWORDSNEEDED(n);
    nauty_check(WORDSIZE, m, n, NAUTYVERSIONID);

    DYNALLSTAT(graph, g, g_sz);
    DYNALLSTAT(int, lab, lab_sz);
    DYNALLSTAT(int, ptn, ptn_sz);
    DYNALLSTAT(int, orbits, orbits_sz);
    static DEFAULTOPTIONS_GRAPH(options);
    statsblk stats;

    DYNALLOC2(graph, g, g_sz, m, n, "malloc");
    DYNALLOC1(int, lab, lab_sz, n, "malloc");
    DYNALLOC1(int, ptn, ptn_sz, n, "malloc");
    DYNALLOC1(int, orbits, orbits_sz, n, "malloc");

    EMPTYGRAPH(g, m, n);
    for (int e = 0; e < ne; e++) {
        int u, v;
        if (fscanf(f, "%d %d", &u, &v) != 2) { fprintf(stderr, "bad edge %d\n", e); return 2; }
        ADDONEEDGE(g, u, v, m);
    }
    fclose(f);

    /* initial partition: cells by colour, in increasing colour order */
    int idx = 0;
    for (int c = 0; c <= maxc; c++) {
        int start = idx;
        for (int v = 0; v < n; v++) if (col[v] == c) lab[idx++] = v;
        for (int i = start; i < idx - 1; i++) ptn[i] = 1;
        if (idx > start) ptn[idx - 1] = 0;
    }
    if (idx != n) { fprintf(stderr, "partition incomplete\n"); return 2; }

    options.getcanon = FALSE;
    options.defaultptn = FALSE;
    options.writeautoms = FALSE;
    options.writemarkers = FALSE;

    densenauty(g, lab, ptn, orbits, &options, &stats, m, n, NULL);

    printf("%s n=%d cells=%d edges=%d order=", argv[1], n, maxc + 1, ne);
    writegroupsize(stdout, stats.grpsize1, stats.grpsize2);
    printf("\n");
    return 0;
}
