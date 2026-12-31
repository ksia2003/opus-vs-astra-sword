/* The gap between two songs of one game, read from the sound the game itself hands over (before any gain): the level falls
   under GAP_LOW for two tenths of a second after music. Measured 12-28 on doors and battle ends: under 100 (16 bit units,
   loudest channel) for 0.2 to 0.4 s; songs themselves stayed above 140 but for one tenth. No allocation, locks or IO:
   it runs on the game's audio thread. */
#define GAP_LOW 100
#define GAP_MUSIC 150
typedef struct { double sum[8]; int n, low, at; float ring[30]; } Gap;
/* one tenth of a second of level; 1 at the moment a gap is certain */
static int gap_window(Gap *g, double rms) {
    int loud = 0;
    g->ring[g->at] = (float)rms;
    g->at = (g->at + 1) % 30;
    if (rms >= GAP_LOW) { g->low = 0; return 0; }
    if (++g->low != 2) return 0;
    for (int i = 0; i < 30; i++) loud += g->ring[i] >= GAP_MUSIC;
    return loud >= 10;
}
static int gap_feed(Gap *g, const void *data, int bytes, int channels, int is_float, int rate) {
    if (channels < 1 || channels > 8 || rate < 10) return 0;
    const short *s = (const short *)data;
    const float *f = (const float *)data;
    int frames = bytes / (channels * (is_float ? 4 : 2)), found = 0;
    for (int i = 0; i < frames; i++) {
        for (int c = 0; c < channels; c++) {
            double v = is_float ? f[i * channels + c] * 32768.0 : s[i * channels + c];
            g->sum[c] += v * v;
        }
        if (++g->n < rate / 10) continue;
        double most = 0;
        for (int c = 0; c < channels; c++) { if (g->sum[c] > most) most = g->sum[c]; g->sum[c] = 0; }
        found |= gap_window(g, sqrt(most / g->n));
        g->n = 0;
    }
    return found;
}
