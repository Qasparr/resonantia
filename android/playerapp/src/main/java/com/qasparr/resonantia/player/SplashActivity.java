/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — SplashActivity.java — the boot splash:
 * the full cycle, animated (Phone Road, Stage C; the founder's
 * addition). A Scientific Illuminist component of the Phone
 * Road build.
 *
 * Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
 * (Greek, -ARR, All Rights Reserved, Without Prejudice)
 * Sol in 9° 27' Sagittarius (249° 27' ecliptical), Luna in 14° 17'
 * Virgo (164° 17' ecliptical), dies Martis, Moon 10 / Day 5 of 28,
 * Anno V:xii e.n. — 93
 *
 * All Rights Reserved without Prejudice.
 * Under the Authority of the Living Man, standing in his Reservation.
 * EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
 *
 * THE FOUNDER'S ADDITION (2026-12-01 10:43 EST, verbatim): "Also
 * the full cycle to be the splash screen that animates boot."
 *
 * MECHANISM: this activity is the launcher. Its whole face is
 * the SphereVisualizerView in splash driving: the full cycle of
 * the prime-collapse figure — the prime field at the floor,
 * the collapse inside the sphere, the Venus rose at the heart
 * — under SplashCycle's timing law (3.6 s: 0.5 s the field
 * stands, 2.4 s the collapse, 0.7 s the rose stands). At the
 * cycle's completion — or at a tap, which shortens the road,
 * never the destination — it opens PlayerMainActivity with the
 * hand-off extra set: the player's visualizer law is BORN AT
 * THE ROSE, so the figure the splash completed is the figure
 * the player opens on. Then this activity finishes; the back
 * button never returns to a splash.
 *
 * The splash is drawn by the same view and the same figure as
 * the live visualizer — one figure, two drivers — and it asks
 * for nothing: no permission, no data, no wait on any load.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.graphics.Typeface;

public final class SplashActivity extends Activity {

    /** The hand-off extra: the player's law is born at the rose. */
    public static final String EXTRA_FROM_ROSE = "fromRose";

    private boolean handedOff = false;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(0xFF0B0614);

        TextView title = new TextView(this);
        title.setText("RESONANTIA PLAYER");
        title.setTextSize(20);
        title.setTextColor(0xFFFFD700);
        title.setGravity(android.view.Gravity.CENTER);
        try {
            Typeface face = Typeface.createFromAsset(getAssets(),
                    "fonts/LexStellarrvm-Serif.ttf");
            title.setTypeface(face);
        } catch (Exception ignored) {
            // The platform face stands; the splash does not fail
            // for a face (the player's own load prints refusals).
        }
        root.addView(title, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.WRAP_CONTENT));

        SphereVisualizerView view = new SphereVisualizerView(this);
        root.addView(view, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f));
        setContentView(root);

        view.setOnClickListener(v -> handOff());
        view.runSplash(() -> handOff());
    }

    private synchronized void handOff() {
        if (handedOff) { return; }
        handedOff = true;
        Intent intent = new Intent(this, PlayerMainActivity.class);
        intent.putExtra(EXTRA_FROM_ROSE, true);
        startActivity(intent);
        finish();
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */
