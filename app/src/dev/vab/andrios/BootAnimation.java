// SPDX-License-Identifier: GPL-3.0-or-later

package dev.vab.andrios;

import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.Typeface;

/**
 * What the panel shows while iOS is not there yet: the two halves of an "A" fly in, meet with a
 * pop and wobble like jelly, throwing a few drops, and the name appears under them.
 *
 * The picture is a function of the time alone and is drawn in its own units, those of the
 * 108 x 108 icon canvas (tools/gen_logo.py) with its middle at the origin, y growing downwards.
 */
final class BootAnimation {
    /** Seconds after which the story has been told; from then on the picture holds still. */
    static final float INTRO = 2.2f;
    /** When the halves meet. */
    static final float HIT = 1.05f;
    /** The picture's width and how far it reaches above and below the origin, the name included. */
    static final float WIDTH = 56, TOP = -26, BOTTOM = 50;

    private final Paint fill = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint round = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint name = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Path left = new Path(), right = new Path();

    BootAnimation() {
        half(left, -1);
        half(right, 1);
        round.setStyle(Paint.Style.STROKE);
        round.setStrokeWidth(4);
        round.setStrokeJoin(Paint.Join.ROUND);
        name.setTextAlign(Paint.Align.CENTER);
        name.setTypeface(Typeface.create(Typeface.DEFAULT, Typeface.BOLD));
        name.setTextSize(11);
    }

    /** One half: from its tip down the flank, along the foot, up the arch. side: -1 left, 1 right. */
    private static void half(Path p, int side) {
        p.moveTo(side * 2.5f, -23);
        p.lineTo(side * 25.5f, 23);
        p.lineTo(side * 17, 23);
        // a quarter circle of radius 14.5 about (side * 2.5, 23)
        p.arcTo(side * 2.5f - 14.5f, 8.5f, side * 2.5f + 14.5f, 37.5f, side < 0 ? 180 : 0, side < 0 ? 90 : -90, false);
        p.close();
    }

    /** Draws the picture at `t` seconds, its origin at (cx, cy), `unit` pixels to a unit. */
    void draw(Canvas c, float cx, float cy, float unit, float t, boolean dark) {
        int blue = dark ? 0xFF5C62FF : 0xFF2B2BD6, coral = dark ? 0xFFFF665B : 0xFFFF5A4F;
        float e = 1 - pow4(1 - seg(t, 0.3f, 0.9f));
        float snap = seg(t, 0.96f, HIT) * seg(t, 0.96f, HIT);
        float dt = t - HIT;
        float wobble = dt > 0 ? (float) (Math.exp(-4.6 * dt) * Math.sin(21 * dt)) : 0;
        float skew = dt > 0 ? (float) (5 * Math.exp(-4 * dt) * Math.sin(15 * dt)) : 0;
        float stretch = dt < 0 ? 0.16f * (1 - seg(t, 0.3f, 0.9f)) * (1 - seg(t, 0.3f, 0.9f)) : 0;
        float dy = (1 - e) * 125 + (1 - snap) * 7, dx = (1 - snap) * 9;

        c.save();
        c.translate(cx, cy);
        c.scale(unit, unit);
        c.save();
        c.translate(0, 25);
        c.skew((float) Math.tan(Math.toRadians(skew)), 0);
        c.scale(1 + 0.17f * wobble - stretch * 0.6f, 1 - 0.17f * wobble + stretch);
        c.translate(0, -25);
        if (t >= 0.3f) {
            piece(c, left, blue, -dx, dy);
            piece(c, right, coral, dx, -dy);
        }
        c.restore();
        if (dt > 0 && dt < 0.55f) drops(c, dt / 0.55f, blue, coral);
        float n = seg(t, 1.3f, 1.65f);
        n = n * n * (3 - 2 * n);
        if (n > 0) {
            name.setColor(dark ? 0xFFFFFFFF : 0xFF111111);
            name.setAlpha((int) (255 * n));
            c.drawText("AndriOS", 0, 47 + 4 * (1 - n), name);
        }
        c.restore();
    }

    private void piece(Canvas c, Path p, int color, float dx, float dy) {
        c.save();
        c.translate(dx, dy);
        fill.setColor(color);
        round.setColor(color);
        c.drawPath(p, fill);
        c.drawPath(p, round);
        c.restore();
    }

    private void drops(Canvas c, float u, int blue, int coral) {
        float out = 1 - pow4(1 - u), small = 1 - u * u;
        float[][] at = {{-20, -17, 2.6f, 0}, {0, -25, 2, 1}, {19, -15, 3, 1}, {-9, -23, 1.4f, 0}};
        for (float[] d : at) {
            fill.setColor(d[3] == 0 ? blue : coral);
            c.drawCircle(d[0] * out, -24 + d[1] * out + 14 * u * u, d[2] * small, fill);
        }
    }

    /** How far `t` is through [from, to], from 0 to 1. */
    private static float seg(float t, float from, float to) {
        return Math.max(0, Math.min(1, (t - from) / (to - from)));
    }

    private static float pow4(float v) {
        return v * v * v * v;
    }
}
