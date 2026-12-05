# Speed Edit TEXT STYLE GUIDE (exact, from the a7 edit)

Give this file and the 4 sheet images (sheet_vipfx / sheet_se / sheet_poori / sheet_fonts) to Claude.
The images show what every preset must look like. This file has the exact numbers. Copy them; never "improve", re-tune or swap fonts.

Fonts needed: LEMON MILK (vipfx pack Drive folder: lemon_milk.zip), Montserrat + Poppins (free on Google Fonts).

## Global caption rules
- Frame 1080x1920, 60 fps, final crop 3:4 (rows 240-1680). Captions centred, baseline y = 850 (centre of the 3:4 frame).
- Caption size 76 px (Montserrat ExtraBold base), max ~18 chars per line, max 6 words per caption, 1-2 lines.
- Words appear one by one ON the spoken frame (per-word timing), each word fades in ~0.10 s with a 93%→100% scale, then the
  preset's own entrance curve (below) runs on the whole caption. Small organic float (±2 px, ±0.28°). Fade out at the end.
- EVERY caption uses a DIFFERENT preset (cycle through the list). a7 order:
  vipfx_text, vipfx_text_popup, se_text4, vipfx_text_scale, poori_text_shine, vipfx_text_money, se_text1, vipfx_text_colorchange,
  se_text3, vipfx_text_fade, poori_text, se_text3, vipfx_text_popup, se_text1, vipfx_text_fade, poori_text_green_stroke, vipfx_text,
  vipfx_text_realization, vipfx_text_scale, vipfx_text_texture, poori_text_blue_pop, vipfx_text_stroke, se_text2
- Fonts in the a7 edit: caption base font = MONTSERRAT ExtraBold (font='montserrat' overrides the preset's own Lemon Milk;
  everything else from the preset — colour, glow, bevel, shadow, stroke, tracking, animation — still applies).
  3 whole lines switch to LEMON MILK Bold (the preset's native font) for variety (a7: 3.35-4.40 s, 12.40-13.05 s, 19.80-22.00 s).
  Per-word font switches on key words: Poppins ExtraBold Italic (":italic:poppins"), Poppins Black Italic (":italic:poppinsblack"),
  Montserrat Black (":montblack"), Lemon Milk Bold (":lemon").
  a7 key words: BARKING red_outline:lemon | SINCE I WAS A KID green:italic:poppins | THE SAME yellow:italic:poppins | VIDEOS yellow:montblack |
  11 12 YEARS OLD yellow:italic:poppins | WHO I WAS green:italic:poppins | EXPRESSIVE KID green:lemon | DANCING yellow:italic:poppins |
  LAUGHING yellow:lemon | SPEED yellow:italic:poppinsblack | PERSONALITY red_outline:lemon | IT'S JUST ME green:italic:poppins
  NEVER use Baloo / rounded fonts.
- White words stay white under every preset. Untagged words take the preset colour. Key words get a colour:
  yellow #fdf418, green #16f014, red #ff1f14, red_outline = red fill + white stroke, cyan #24eeff, pink #ff48ec, orange #ff7816.
- Layer stack per word (back→front): drop shadow (dsX,dsY,dsBlur,dsAlpha) + big soft layer shadow (layerShadowSize, rgba 0,0,0,0.85)
  + glow (edgeglow2 = double edge glow / deepglow2 = Deep Glow / se_deepglow = 6x Deep Glow) in the word's colour
  → fill (solid or gradient) → bevel highlight (bevelColor, bevelStrength, bevelAngle) → optional white stroke → optional moving 135° white stripe shine.
- *ACTION TEXT* popups (e.g. *FLASHBACK*, *EMMA LAUGHS*, *NEVER CHANGED*): Poppins ExtraBold Italic, size 60-70, typed on letter by letter, at the top (y≈TOPY) or under the emoji at the end.

## Presets (summary — exact values in the appendix)
| preset | font | colour | tracking | glow | extras | source in pack |
|---|---|---|---|---|---|---|
| poori_text | BoldItalic | '#fdf418' | 0.03→0.09em | 'edgeglow2' |  bevel '#ffffff' | L41 (18.033-20.048s): LEMONMILK-BoldItalic + 2x smoothbevel + stripes(135°, w=0.04, smooth=0.015, phase 1.19-> |
| poori_text_shine | BoldItalic | '#fdf418' | 0.03→0.09em | 'edgeglow2' |  bevel '#ffffff' | same as poori_text, bevel 0.58 (stronger shine) |
| poori_text_gold_aura | BoldItalic | '#fae965' | 0.04→0.04em | 'deepglow2' |  bevel '#ffffff' | Group 1 L7 ("+999 AURA"): LEMONMILK-BoldItalic + gradient(#fae965->#dc7d00) + smoothbevelnew(r=6,45°) + dropsh |
| poori_text_green_stroke | BoldItalic | '#00ff00' | 0.04→0.04em | 'deepglow2' | stroke 3.4px  | Group 2 L10 (“W SPEED”): LEMONMILK-BoldItalic + #00ff00 + 3px white stroke + dropshadow(2,5) + deepglow2(0.76, |
| poori_text_orange | BoldItalic | '#ff5200' | 0.09→0.09em | 'deepglow2' |  bevel '#ffffff' | L39 (13.850-15.865s): LEMONMILK-BoldItalic + gradient(#c79d74->#ff5200) + smoothbevelnew(r=5,21°) + dropshadow |
| poori_text_wave_pink | Bold | '#b60064' | 0.01→0.08em | 'edgeglow2' |  bevel '#ffffff' | L40 (15.950-17.965s): LEMONMILK-Medium + gradient(#ffffff->#b60064) + smoothbevel(r=2,125°) + 2x edgeglow(0.19 |
| poori_text_rainbow | Bold skew -10° | '#ff8f00' | 0.00→0.08em | 'edgeglow2' |  bevel '#ffe400' | L42 (20.200-22.416s): LEMONMILK-Medium + skew -10° + 14-stop solidcolor rainbow + smoothbevel(r=6,#ffe400) + 2 |
| poori_text_pink | Bold | '#ff3ce0' | 0.00→0.09em | 'deepglow2' |  bevel '#ffffff' | L43 (22.600-24.615s): LEMONMILK-Bold + gradient(#ecb0d4->#ff3ce0) + smoothbevelnew(r=4,45°) + dropshadow(2,1)  |
| poori_text_fire | Bold skew -10° | '#ea1900' | 0.01→0.10em | 'edgeglow2' |   | L44 (24.683-26.849s): LEMONMILK-Medium + skew -10° + turbulence2(#ea1900<->#ffffff, sc=2.42, evo 1.17->4.49) + |
| poori_text_blue_pop | BoldItalic | '#0084ff' | 0.04→0.04em | 'deepglow2' |   | L45 (27.016-29.031s): LEMONMILK-BoldItalic + #0084ff + dropshadow(2,1) + deepglow2(0.26,1.32) + elastic spring |
| poori_text_red_stroke | Bold | '#ff0000' | -0.01→0.10em | 'deepglow2' | stroke 3.4px  | L46 (29.200-31.215s): LEMONMILK-Bold + #ff0000 + 3px white stroke + dropshadow(2,1) + deepglow2(0.26,1.32) + e |
| vipfx_text | Bold | '#fdf418' | 0.06→0.06em | 'edgeglow2' |  bevel '#ffffff' | Texts L1 / CC+SHAKE #1 L19 (house caption): 2x smoothbevel + 135° stripes shine + 2x edgeglow(0.19,0.81) + dropshadow(5,2) + layerShadow(61) |
| vipfx_text_popup | Bold | '#0092c7' | 0.05→0.05em | 'edgeglow2' |  bevel '#ffffff' | Texts L0 ("Pop Up Text Effect"): LEMONMILK-Medium + #0092c7 cyan-blue + smoothbevel(r=6, white) + 2x edgeglow( |
| vipfx_text_fade | BoldItalic | '#cd2d00' | 0.01→0.06em | 'edgeglow2' |  bevel '#ff9400' | Texts L2 ("FADE IN/OUT TEXT"): LEMONMILK-MediumItalic + #cd2d00 + smoothbevel(r=4,#ff9400) + 2x edgeglow(0.19, |
| vipfx_text_colorchange | BoldItalic skew -10° | '#ff8f00' | 0.05→0.05em | 'edgeglow2' |  bevel '#ffe400' | Texts L3 ("COLOR CHANGE TEXT"): LEMONMILK-LightItalic + skew -10° + 9-stop solidcolor cycle + smoothbevel(r=6, |
| vipfx_text_money | BoldItalic | '#ff00ff' | 0.05→0.05em | 'edgeglow2' |  bevel '#ffffff' | Texts L4 ("MONEY POP-UP TEXT"): LEMONMILK-MediumItalic + #ff00ff (overrideable e.g. green) + double smoothbeve |
| vipfx_text_realization | Bold skew -10° | '#3d4cf5' | 0.05→0.05em | 'edgeglow2' |  bevel '#ffffff' | Texts L5 ("*MOMENT OF RELEASTION*"): LEMONMILK-Medium + skew -10° + gradient(#ffffff->#3d4cf5) + smoothbevel(r |
| vipfx_text_texture | BoldItalic skew -10° | '#ea1900' | 0.05→0.05em | 'edgeglow2' |   | Texts L6 ("TEXTURE TEXT"): LEMONMILK-RegularItalic + skew -10° + turbulence2(#ea1900<->#fff, evo 1.17->3.01) + |
| vipfx_text_stroke | Bold skew -10° | '#ff0000' | 0.04→0.04em | 'edgeglow2' | stroke 2.9px  | Texts L7 Group 1 ("STROKE TEXT"): LEMONMILK-Medium + skew -10° + #ff0000 fill + 2.5px centered white stroke +  |
| se_text1 | Bold | '#ffffff' | 0.03→0.03em | 'se_deepglow' |  bevel '#ffffff' | Speed Edits Group 1: default captions, smoothbevel(r=6) + 6x deepglow2 + soft dropshadow, no stripes |
| se_text2 | BoldItalic | '#be000a' | 0.03→0.03em | 'se_deepglow' |  bevel '#ffffff' | se_text2 (Group & Mask 1 2.38-5.48s): intense crimson #be000a + wavewarp2(m1=20, m2=0.6) + 6x deepglow2 |
| se_text3 | BoldItalic | '#ffd300' | 0.03→0.03em | 'se_deepglow' |  bevel '#df9041' | se_text3 (Group 2 5.48-10.55s): ridges2 metallic gold (#fff <-> #ffd300) / cyan (#fff <-> #00a5e3) shimmer + 6 |
| se_text4 | BoldItalic | '#be000a' | 0.03→0.03em | 'se_deepglow' | stroke 3.5px bevel '#ffffff' | se_text4 (Group 1 10.55-12.97s): vivid crimson #be000a + 3.5px white stroke + boosted deepglow2(strength=2.0) |
| se_text5 | BoldItalic | '#fdf418' | 0.03→0.03em | 'se_deepglow' |  bevel '#ffffff' | se_text5 (Layer 6 12.97-15.68s): *ASTERISK ACTION* left-to-right feathered wipe2(feather=9.1) + smoothbevel +  |

Effect flags: stripes = 135° white moving shine (width 0.04, smooth 0.015); rainbow14/rainbow9 = solid-colour cycle; fireTurb = red↔white turbulence
texture; ridges = metallic shimmer; waveWarp = wave warp; wipeReveal = feathered left→right wipe; displace = random displace + motion blur.

## Appendix A — exact preset values + glow/bevel/shine code (textStyle.tsx)
```tsx
// deagzzzshorts Pass 2 caption look (LEMON MILK Bold / Bold Italic + Rubik Bold/ExtraBold/Black + Luckiest Guy),
// reverse-engineered at 60 fps from tutorial.mp4 + 7 top @deagzzzshorts videos (short1-7):
//   1 back   : AE 2-tier black drop shadow (tight 135° dist 10 soft 8 + wide ambient dist 0 soft 200) + Deep Glow 3
//   2 fill   : AE S_Gradient vertical (180deg) + Bevel Alpha 2 top specular rim (Edge 4, Angle 0°), OR red+4px white stroke, OR hollow 4px white stroke
//   3 shine  : Dual-layer slanted moving white light streaks/glints INSIDE colored letters (measured 60fps on short1, short5, short7)
import React from 'react';
import {measureText} from '@remotion/layout-utils';
import {
  buildDeepGlowShadows,
  buildEdgeGlowShadows,
  buildSeDeepGlowShadows,
  EASE_DISPLACE,
  EASE_STRIPES,
  lerp,
  PooriTextPresetId,
  samplePooriRainbow,
  sampleVipfxRainbow,
  SeTextPresetId,
  TextPresetId,
  VipfxTextPresetId,
} from './pooriMath';

export type {PooriTextPresetId, VipfxTextPresetId, SeTextPresetId, TextPresetId};
export type XSFontPreset = 'lemonmilk' | 'lemonmilk_medium' | 'lemonmilk_regular' | 'lemonmilk_light' | 'rubik' | 'rubik_black' | 'luckiest';

export type PooriSpec = {
  id: TextPresetId;
  family: string;
  weight: number;
  italic: boolean;
  skewDeg?: number;
  tracking0: number;
  tracking1: number;
  defaultColor: string;
  grad?: [string, string, number]; // [topHex, botHex, angleDeg]
  strokePx?: number;
  strokeColor?: string;
  bevelColor?: string;
  bevelStrength?: number;
  bevelAngle?: number;
  glowMode: 'deepglow2' | 'edgeglow2' | 'se_deepglow';
  dgStrength?: number;
  dgOAlpha?: number;
  dg2?: {strength: number; rrr: number};
  eg1?: number;
  eg2?: number;
  seGlowBoost?: number;
  dsX: number;
  dsY: number;
  dsBlur: number;
  dsAlpha: number;
  layerShadowSize: number;
  layerShadowOff?: [number, number];
  stripes?: boolean;     // L41 / vipfx L1 exact 135° white moving shine
  rainbow14?: boolean;   // poori L42 exact 14-stop solidcolor cycle
  rainbow9?: boolean;    // vipfx L3 exact 9-stop solidcolor cycle
  fireTurb?: boolean;    // poori L44 / vipfx L6 turbulence2 #ea1900 <-> #ffffff magma
  ridges?: [string, string]; // speededits text_anim.xml Group 2 ridges2 metallic shimmer
  wipeReveal?: boolean;  // speededits text_anim.xml L6 wipe2 feathered L->R reveal
  waveWarp?: boolean;    // poori L40 / vipfx L5 / se_text2 wavewarp2
  displace?: boolean;    // poori L39 randomdisplace + motionblur4
};

export const POORI_TEXT_PRESETS: Record<TextPresetId, PooriSpec> = {
  // L41 (18.033-20.048s): LEMONMILK-BoldItalic + 2x smoothbevel + stripes(135°, w=0.04, smooth=0.015, phase 1.19->0.84) + 2x edgeglow(0.33,0.81) + dropshadow(5,2)
  // Default shine color calibrated to deagzzz bright yellow (#fdf418, short1 "RKO ON THE TABLE!"); pass color='orange' or '#ff8e00' for pack orange option
  poori_text: {
    id: 'poori_text', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.03, tracking1: 0.09, defaultColor: '#fdf418',
    bevelColor: '#ffffff', bevelStrength: 0.56, bevelAngle: 135,
    glowMode: 'edgeglow2', eg1: 0.33, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.78, layerShadowSize: 33,
    stripes: true,
  },
  poori_text_shine: {
    id: 'poori_text_shine', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.03, tracking1: 0.09, defaultColor: '#fdf418',
    bevelColor: '#ffffff', bevelStrength: 0.58, bevelAngle: 135,
    glowMode: 'edgeglow2', eg1: 0.33, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.78, layerShadowSize: 33,
    stripes: true,
  },
  // Group 1 L7 ("+999 AURA"): LEMONMILK-BoldItalic + gradient(#fae965->#dc7d00) + smoothbevelnew(r=6,45°) + dropshadow(2.6,4.5) + layerShadow(70) + deepglow2(0.675,1.84) + deepglow(0.24,1.11)
  poori_text_gold_aura: {
    id: 'poori_text_gold_aura', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.04, tracking1: 0.04, defaultColor: '#fae965',
    grad: ['#fae965', '#dc7d00', 180],
    bevelColor: '#ffffff', bevelStrength: 0.48, bevelAngle: 145,
    glowMode: 'deepglow2', dgStrength: 0.675, dgOAlpha: 1.84, dg2: {strength: 0.24, rrr: 1.11},
    dsX: 3, dsY: 5, dsBlur: 6, dsAlpha: 0.96, layerShadowSize: 70,
    stripes: true,
  },
  // Group 2 L10 (“W SPEED”): LEMONMILK-BoldItalic + #00ff00 + 3px white stroke + dropshadow(2,5) + deepglow2(0.76,1.60) + deepglow(0.415,1.11)
  poori_text_green_stroke: {
    id: 'poori_text_green_stroke', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.04, tracking1: 0.04, defaultColor: '#00ff00',
    strokePx: 3.4, strokeColor: '#ffffff',
    glowMode: 'deepglow2', dgStrength: 0.76, dgOAlpha: 1.60, dg2: {strength: 0.415, rrr: 1.11},
    dsX: 2, dsY: 5, dsBlur: 5, dsAlpha: 0.95, layerShadowSize: 38,
    stripes: true,
  },
  // L39 (13.850-15.865s): LEMONMILK-BoldItalic + gradient(#c79d74->#ff5200) + smoothbevelnew(r=5,21°) + dropshadow(2,1) + deepglow2(0.26,1.32) + randomdisplace(50->0) + motionblur4(1.9->0)
  poori_text_orange: {
    id: 'poori_text_orange', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.09, tracking1: 0.09, defaultColor: '#ff5200',
    grad: ['#e8c199', '#ff5200', 180],
    bevelColor: '#ffffff', bevelStrength: 0.45, bevelAngle: 155,
    glowMode: 'deepglow2', dgStrength: 0.26, dgOAlpha: 1.32,
    dsX: 2, dsY: 2, dsBlur: 4, dsAlpha: 0.95, layerShadowSize: 33,
    displace: true,
  },
  // L40 (15.950-17.965s): LEMONMILK-Medium + gradient(#ffffff->#b60064) + smoothbevel(r=2,125°) + 2x edgeglow(0.19,0.81) + dropshadow(5,2) + wavewarp2 + fractalwarp4
  poori_text_wave_pink: {
    id: 'poori_text_wave_pink', family: 'LemonMilkBold', weight: 700, italic: false,
    tracking0: 0.01, tracking1: 0.08, defaultColor: '#b60064',
    grad: ['#ffffff', '#b60064', 180],
    bevelColor: '#ffffff', bevelStrength: 0.42, bevelAngle: 125,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.65, layerShadowSize: 33,
    waveWarp: true,
  },
  // L42 (20.200-22.416s): LEMONMILK-Medium + skew -10° + 14-stop solidcolor rainbow + smoothbevel(r=6,#ffe400) + 2x edgeglow(0.19,0.81) + dropshadow(5,2) + layerShadow(43, off=9.6,12)
  poori_text_rainbow: {
    id: 'poori_text_rainbow', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: -10,
    tracking0: 0.00, tracking1: 0.08, defaultColor: '#ff8f00',
    bevelColor: '#ffe400', bevelStrength: 0.50, bevelAngle: 125,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.65, layerShadowSize: 43, layerShadowOff: [9.6, 12],
    rainbow14: true,
  },
  // L43 (22.600-24.615s): LEMONMILK-Bold + gradient(#ecb0d4->#ff3ce0) + smoothbevelnew(r=4,45°) + dropshadow(2,1) + deepglow2(0.26,1.32)
  poori_text_pink: {
    id: 'poori_text_pink', family: 'LemonMilkBold', weight: 700, italic: false,
    tracking0: 0.00, tracking1: 0.09, defaultColor: '#ff3ce0',
    grad: ['#ecb0d4', '#ff3ce0', 180],
    bevelColor: '#ffffff', bevelStrength: 0.44, bevelAngle: 145,
    glowMode: 'deepglow2', dgStrength: 0.26, dgOAlpha: 1.32,
    dsX: 2, dsY: 2, dsBlur: 4, dsAlpha: 0.95, layerShadowSize: 33,
    stripes: true,
  },
  // L44 (24.683-26.849s): LEMONMILK-Medium + skew -10° + turbulence2(#ea1900<->#ffffff, sc=2.42, evo 1.17->4.49) + 2x edgeglow(0.19,0.81) + dropshadow(5,2,a=0.72) + layerShadow(39)
  poori_text_fire: {
    id: 'poori_text_fire', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: -10,
    tracking0: 0.01, tracking1: 0.10, defaultColor: '#ea1900',
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.72, layerShadowSize: 39, layerShadowOff: [9.6, 12],
    fireTurb: true,
  },
  // L45 (27.016-29.031s): LEMONMILK-BoldItalic + #0084ff + dropshadow(2,1) + deepglow2(0.26,1.32) + elastic spring pop
  poori_text_blue_pop: {
    id: 'poori_text_blue_pop', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.04, tracking1: 0.04, defaultColor: '#0084ff',
    glowMode: 'deepglow2', dgStrength: 0.26, dgOAlpha: 1.32,
    dsX: 2, dsY: 2, dsBlur: 4, dsAlpha: 0.95, layerShadowSize: 33,
    stripes: true,
  },
  // L46 (29.200-31.215s): LEMONMILK-Bold + #ff0000 + 3px white stroke + dropshadow(2,1) + deepglow2(0.26,1.32) + expanding tracking(-0.01->0.10)
  poori_text_red_stroke: {
    id: 'poori_text_red_stroke', family: 'LemonMilkBold', weight: 700, italic: false,
    tracking0: -0.01, tracking1: 0.10, defaultColor: '#ff0000',
    strokePx: 3.4, strokeColor: '#ffffff',
    glowMode: 'deepglow2', dgStrength: 0.26, dgOAlpha: 1.32,
    dsX: 2, dsY: 2, dsBlur: 4, dsAlpha: 0.95, layerShadowSize: 33,
    stripes: true,
  },

  // =========================================================================
  // vipfx IshowSpeed Editing Pack Text Presets (Texts like deadzzzshorts XML)
  // =========================================================================
  // Texts L1 ("Scale Up/Down Text") & CC+SHAKE #1 L19 ("AURA"):
  // LEMONMILK-MediumItalic + skew -6° + 2x smoothbevel(r=4,6) + 135° stripes moving shine + 2x edgeglow(0.19,0.81) + dropshadow(5,2) + layerShadow(61)
  vipfx_text: {
    // Team task 8 QA vs out/team/A/text/*_4x.png: deagzzz captions are UPRIGHT LEMON MILK Bold (white words) with only the
    // colored ':italic' words in BoldItalic (the font's own ~11° slant, no extra skew) and wide ~0.06em tracking.
    id: 'vipfx_text', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: 0,
    tracking0: 0.06, tracking1: 0.06, defaultColor: '#fdf418',
    bevelColor: '#ffffff', bevelStrength: 0.54, bevelAngle: 135,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.72, layerShadowSize: 61, layerShadowOff: [9.6, 12],
    stripes: true,
  },
  vipfx_text_scale: {
    // Action callouts (*CHEF WALKS UP*, *KAI CENAT FIRST*): BoldItalic only, no extra skew (Team task 8 QA)
    id: 'vipfx_text_scale', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: 0,
    tracking0: 0.06, tracking1: 0.06, defaultColor: '#fdf418',
    bevelColor: '#ffff00', bevelStrength: 0.58, bevelAngle: 135,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.72, layerShadowSize: 61, layerShadowOff: [9.6, 12],
    stripes: true,
  },
  // Texts L0 ("Pop Up Text Effect"): LEMONMILK-Medium + #0092c7 cyan-blue + smoothbevel(r=6, white) + 2x edgeglow(0.19,0.81) + elastic(0.358, 1, 0, 0.564)
  vipfx_text_popup: {
    id: 'vipfx_text_popup', family: 'LemonMilkBold', weight: 700, italic: false,
    tracking0: 0.05, tracking1: 0.05, defaultColor: '#0092c7',
    bevelColor: '#ffffff', bevelStrength: 0.52, bevelAngle: 135,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.68, layerShadowSize: 36,
    stripes: true,
  },
  // Texts L2 ("FADE IN/OUT TEXT"): LEMONMILK-MediumItalic + #cd2d00 + smoothbevel(r=4,#ff9400) + 2x edgeglow(0.19,0.81) + tracking 0.01->0.06
  vipfx_text_fade: {
    id: 'vipfx_text_fade', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.01, tracking1: 0.06, defaultColor: '#cd2d00',
    bevelColor: '#ff9400', bevelStrength: 0.52, bevelAngle: 125,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.68, layerShadowSize: 40, layerShadowOff: [9.6, 12],
    stripes: true,
  },
  // Texts L3 ("COLOR CHANGE TEXT"): LEMONMILK-LightItalic + skew -10° + 9-stop solidcolor cycle + smoothbevel(r=6,#ffe400) + 2x edgeglow(0.19,0.81)
  vipfx_text_colorchange: {
    id: 'vipfx_text_colorchange', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: -10,
    tracking0: 0.05, tracking1: 0.05, defaultColor: '#ff8f00',
    bevelColor: '#ffe400', bevelStrength: 0.50, bevelAngle: 125,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.68, layerShadowSize: 43, layerShadowOff: [9.6, 12],
    rainbow9: true,
  },
  // Texts L4 ("MONEY POP-UP TEXT"): LEMONMILK-MediumItalic + #ff00ff (overrideable e.g. green) + double smoothbevel(white/#ffe400) + edgeglow(0.41,0.81) + dropshadow(7,2,a=0.84)
  vipfx_text_money: {
    id: 'vipfx_text_money', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.05, tracking1: 0.05, defaultColor: '#ff00ff',
    bevelColor: '#ffffff', bevelStrength: 0.56, bevelAngle: 130,
    glowMode: 'edgeglow2', eg1: 0.41, eg2: 0.81,
    dsX: 7, dsY: 2, dsBlur: 5, dsAlpha: 0.84, layerShadowSize: 38, layerShadowOff: [9.6, 12],
    stripes: true,
  },
  // Texts L5 ("*MOMENT OF RELEASTION*"): LEMONMILK-Medium + skew -10° + gradient(#ffffff->#3d4cf5) + smoothbevel(r=2) + 2x edgeglow + wavewarp2 + fractalwarp4
  vipfx_text_realization: {
    id: 'vipfx_text_realization', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: -10,
    tracking0: 0.05, tracking1: 0.05, defaultColor: '#3d4cf5',
    grad: ['#ffffff', '#3d4cf5', 180],
    bevelColor: '#ffffff', bevelStrength: 0.44, bevelAngle: 125,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.68, layerShadowSize: 36, layerShadowOff: [9.6, 12],
    waveWarp: true,
  },
  // Texts L6 ("TEXTURE TEXT"): LEMONMILK-RegularItalic + skew -10° + turbulence2(#ea1900<->#fff, evo 1.17->3.01) + 2x edgeglow(0.19,0.81) + dropshadow(5,2,a=0.72)
  vipfx_text_texture: {
    id: 'vipfx_text_texture', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: -10,
    tracking0: 0.05, tracking1: 0.05, defaultColor: '#ea1900',
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.72, layerShadowSize: 39, layerShadowOff: [9.6, 12],
    fireTurb: true,
  },
  // Texts L7 Group 1 ("STROKE TEXT"): LEMONMILK-Medium + skew -10° + #ff0000 fill + 2.5px centered white stroke + edgeglow(0.42,0.81) + dropshadow(5,2)
  vipfx_text_stroke: {
    id: 'vipfx_text_stroke', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: -10,
    tracking0: 0.04, tracking1: 0.04, defaultColor: '#ff0000',
    strokePx: 2.9, strokeColor: '#ffffff',
    glowMode: 'edgeglow2', eg1: 0.42, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.70, layerShadowSize: 36, layerShadowOff: [9.6, 12],
    stripes: true,
  },

  // =========================================================================
  // Speed Edits Pack Text Presets (footage/packs/speededits/text_anim.xml)
  // SmoothBevel(r=6) + 6x deepglow2 (NO diagonal stripes) + soft dropshadow
  // =========================================================================
  // se_text1 (Group 1 0.00-2.42s): default Limes/Speed Edits captions, crisp 0.03em tracking, 6x deepglow2
  se_text1: {
    id: 'se_text1', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: 0,
    tracking0: 0.03, tracking1: 0.03, defaultColor: '#ffffff',
    bevelColor: '#ffffff', bevelStrength: 0.44, bevelAngle: 180,
    glowMode: 'se_deepglow', seGlowBoost: 1.0,
    dsX: 3, dsY: 4, dsBlur: 7, dsAlpha: 0.72, layerShadowSize: 28,
  },
  // se_text2 (Group & Mask 1 2.38-5.48s): intense crimson #be000a + wavewarp2(m1=20, m2=0.6) + 6x deepglow2
  se_text2: {
    id: 'se_text2', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: 0,
    tracking0: 0.03, tracking1: 0.03, defaultColor: '#be000a',
    bevelColor: '#ffffff', bevelStrength: 0.42, bevelAngle: 180,
    glowMode: 'se_deepglow', seGlowBoost: 1.15,
    dsX: 3, dsY: 4, dsBlur: 8, dsAlpha: 0.76, layerShadowSize: 32,
    waveWarp: true,
  },
  // se_text3 (Group 2 5.48-10.55s): ridges2 metallic gold (#fff <-> #ffd300) / cyan (#fff <-> #00a5e3) shimmer + 6x deepglow2
  se_text3: {
    id: 'se_text3', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: 0,
    tracking0: 0.03, tracking1: 0.03, defaultColor: '#ffd300',
    bevelColor: '#df9041', bevelStrength: 0.50, bevelAngle: 180,
    glowMode: 'se_deepglow', seGlowBoost: 1.10,
    dsX: 3, dsY: 4, dsBlur: 7, dsAlpha: 0.74, layerShadowSize: 30,
    ridges: ['#ffffff', '#ffd300'],
  },
  // se_text4 (Group 1 10.55-12.97s): vivid crimson #be000a + 3.5px white stroke + boosted deepglow2(strength=2.0)
  se_text4: {
    id: 'se_text4', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: 0,
    tracking0: 0.03, tracking1: 0.03, defaultColor: '#be000a',
    strokePx: 3.5, strokeColor: '#ffffff',
    bevelColor: '#ffffff', bevelStrength: 0.46, bevelAngle: 180,
    glowMode: 'se_deepglow', seGlowBoost: 1.32,
    dsX: 3, dsY: 4, dsBlur: 8, dsAlpha: 0.80, layerShadowSize: 34,
  },
  // se_text5 (Layer 6 12.97-15.68s): *ASTERISK ACTION* left-to-right feathered wipe2(feather=9.1) + smoothbevel + 6x deepglow2
  se_text5: {
    id: 'se_text5', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: 0,
    tracking0: 0.03, tracking1: 0.03, defaultColor: '#fdf418',
    bevelColor: '#ffffff', bevelStrength: 0.48, bevelAngle: 180,
    glowMode: 'se_deepglow', seGlowBoost: 1.08,
    dsX: 3, dsY: 4, dsBlur: 7, dsAlpha: 0.74, layerShadowSize: 30,
    wipeReveal: true,
  },
};

export const isPooriTextPreset = (p?: string): p is TextPresetId =>
  Boolean(p && Object.prototype.hasOwnProperty.call(POORI_TEXT_PRESETS, p));

export type XSStyle = {
  family: string; size: number; weight: number; tracking: number; gap: number;
  edge: number; edgeDark: number;                      // legacy fields kept for backward compat (0 = no dark outline)
  dx: number; dy: number; blur: number; shadowAlpha: number;
  ambientBlur: number; ambientAlpha: number;           // AE Drop Shadow wide dark backing halo (Softness 200, Opacity 85%)
  glow: number; glowAlpha: number; glow2: number; glow2Alpha: number;
  shade: number;                                       // optional subtle bottom darkening
  bevel: number;                                       // AE Bevel Alpha 2 top-edge specular rim (0..1)
  shine: number; shinePeriod: number; shineWidth: number; shineSpeed: number; shineAngle?: number;
  letterLight: number; letterAngle: number;            // vertical S_Gradient: top lightness mix & angle (180 = top-to-bottom)
  strokeWidth: number;                                 // signature white-stroked emphasis width (AE Stroke Over Fill = 4 px)
  colors: Record<string, string>;
};

export const XS_DEFAULT: XSStyle = {
  family: 'LemonMilkBold', size: 70, weight: 700, tracking: 0.06, gap: 0.30,
  edge: 0, edgeDark: 0.2, dx: 6, dy: 6, blur: 9, shadowAlpha: 0.96,
  ambientBlur: 48, ambientAlpha: 0.90,
  glow: 14, glowAlpha: 0.98, glow2: 34, glow2Alpha: 0.78, shade: 0.0,
  bevel: 0.34,
  // Pass 3 replica-calibrated (60fps short1/short5/short7): fast glossy slanted white glints moving strictly inside colored letters
  shine: 0.95, shinePeriod: 340, shineWidth: 0.30, shineSpeed: 215, shineAngle: 106,
  letterLight: 0.14, letterAngle: 180,
  strokeWidth: 3.6,
  colors: {
    white: '#ffffff',
    red: '#ff1f14',
    green: '#16f014',
    yellow: '#f6e00e',
    cyan: '#24eeff',
    pink: '#ff48ec',
    orange: '#ff7816',
    outline: '#e62c34',
    hollow: '#141418',
  },
};

export const resolveFont = (preset?: string, baseStyle: XSStyle = XS_DEFAULT): XSStyle => {
  if (!preset || preset === 'lemonmilk') return baseStyle;
  // Task 8: deagzzz text is LEMON MILK Bold / BoldItalic only. The thin weights are aliased to Bold so a preset can never go skinny again.
  if (preset === 'lemonmilk_medium' || preset === 'lemonmilk_regular' || preset === 'lemonmilk_light') return baseStyle;
  if (preset === 'rubik') return {...baseStyle, family: 'Rubik', weight: 700, tracking: 0.06};
  if (preset === 'rubik_black') return {...baseStyle, family: 'Rubik', weight: 900, tracking: 0.03};
  if (preset === 'luckiest') return {...baseStyle, family: 'LuckiestGuy', weight: 400, tracking: 0.05};
  // deagzzz multi-font: Montserrat ExtraBold ('I NEED A GREEN APPLE', '*SCAMMED HIMSELF*'), Fredoka for reaction marks ('???')
  if (preset === 'montserrat') return {...baseStyle, family: 'Montserrat', weight: 800, tracking: 0.04};
  if (preset === 'fredoka') return {...baseStyle, family: 'Fredoka', weight: 700, tracking: 0.04};
  if (preset === 'poppins') return {...baseStyle, family: 'Poppins', weight: 800, tracking: 0.02};
  if (preset === 'baloo') return {...baseStyle, family: 'Baloo2', weight: 800, tracking: 0.03};
  return {...baseStyle, family: preset};
};

// Resolve XSStyle overrides for any Poori, Vipfx, or Speed Edits text preset (preserves explicit custom font like Montserrat/Fredoka)
export const resolvePooriStyle = (presetId: TextPresetId, baseStyle: XSStyle = XS_DEFAULT, t = 0, dur = 2.015): XSStyle => {
  const sp = POORI_TEXT_PRESETS[presetId];
  const p = Math.max(0, Math.min(1, t / Math.max(0.2, dur)));
  const tracking = lerp(sp.tracking0, sp.tracking1, p);
  const customFont = baseStyle.family !== XS_DEFAULT.family;
  return {
    ...baseStyle,
    family: customFont ? baseStyle.family : sp.family,
    weight: customFont ? baseStyle.weight : sp.weight,
    tracking,
    dx: sp.dsX,
    dy: sp.dsY,
    blur: sp.dsBlur,
    shadowAlpha: sp.dsAlpha,
    ambientBlur: sp.layerShadowSize,
    strokeWidth: sp.strokePx ?? baseStyle.strokeWidth,
  };
};

const rgb = (hex: string): [number, number, number] => [
  parseInt(hex.slice(1, 3), 16),
  parseInt(hex.slice(3, 5), 16),
  parseInt(hex.slice(5, 7), 16),
];
const mix = (c: number[], w: number[], k: number) => c.map((v, i) => Math.round(v + (w[i] - v) * k));
const css = (c: number[], a = 1) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;

// Exact Alight Motion Layer 41 `stripes` effect:
// angle=135°, amount=0.50 (period ~2x tile = 440px), width=0.04 (4% core), smoothing=0.015 (soft feather),
// color=#ffffff, phase animated 1.19 -> 0.84 with cubicBezier(0.0, 0.0, 0.49479166, 1.0)
export const pooriStripesMask = (t: number, dur = 2.015, seed = 0): React.CSSProperties => {
  const period = 420;
  const cycleT = ((t % Math.max(0.6, dur)) + Math.max(0.6, dur)) % Math.max(0.6, dur);
  const p = cycleT / Math.max(0.6, dur);
  const phase = lerp(1.19, 0.84, EASE_STRIPES(p));
  // width=0.04 -> ~5.5% bright core + smoothing=0.015 -> ~11% smooth feather shoulder on each side
  const core = 5.5;
  const feather = 13.5;
  const m = `linear-gradient(135deg, transparent ${50 - core - feather}%, rgba(0,0,0,0.32) ${50 - core - feather * 0.45}%, rgba(0,0,0,0.96) ${50 - core}%, rgba(0,0,0,1.0) 50%, rgba(0,0,0,0.96) ${50 + core}%, rgba(0,0,0,0.32) ${50 + core + feather * 0.45}%, transparent ${50 + core + feather}%)`;
  const x = (phase * period + seed * 97) % period;
  const sz = `${period}px 100%`;
  return {
    WebkitMaskImage: m,
    maskImage: m,
    WebkitMaskSize: sz,
    maskSize: sz,
    WebkitMaskRepeat: 'repeat-x',
    maskRepeat: 'repeat-x',
    WebkitMaskPosition: `${x.toFixed(1)}px 0`,
    maskPosition: `${x.toFixed(1)}px 0`,
  };
};

const pooriColorHex = (raw: string, st: XSStyle, sp: PooriSpec): {hex: string; tok: ReturnType<typeof parseToken>} => {
  const tok = parseToken(raw, st);
  const base0 = raw.split(':')[0];
  if (base0 === 'yellow') return {hex: '#fdf418', tok: {...tok, col: '#fdf418'}};
  // explicit 'white' words (speech captions) stay white under every preset, like the refs; untagged words take the preset colour
  const keepWhite = base0 === 'white' || sp.id === 'poori_text' || sp.id === 'vipfx_text' || sp.id === 'se_text1' || sp.id === 'se_text5';
  const hex = isWhite(tok.col) && !keepWhite ? sp.defaultColor : tok.col;
  return {hex, tok};
};

// Back layer for Poori, Vipfx & Speed Edits presets: exact dropshadow + layerShadow + Deep Glow / SE 6x Deep Glow / Double Edge Glow
const pooriBackStyle = (
  c: string,
  sp: PooriSpec,
  st: XSStyle,
  t: number,
  forceItalic: boolean,
  forceOutline: boolean,
  glowOverride?: string,
): React.CSSProperties => {
  const {hex: resolvedHex, tok} = pooriColorHex(c, st, sp);
  const effectiveHex = sp.rainbow14
    ? samplePooriRainbow(t)
    : sp.rainbow9
      ? sampleVipfxRainbow(t)
      : sp.fireTurb
        ? '#ea1900'
        : resolvedHex;
  const rgbc = rgb(effectiveHex);
  const white = isWhite(effectiveHex);
  const italic = forceItalic || tok.italic || sp.italic;
  const outline = forceOutline || tok.outline || Boolean(sp.strokePx);
  const hollow = tok.hollow;
  const glowRgb: [number, number, number] = glowOverride
    ? rgb(parseToken(glowOverride, st).col)
    : (white || hollow)
      ? [255, 255, 255]
      : rgbc;

  const offX = sp.layerShadowOff ? sp.layerShadowOff[0] : 0;
  const offY = sp.layerShadowOff ? sp.layerShadowOff[1] : 2;
  const shadows: string[] = [
    `${sp.dsX}px ${sp.dsY}px ${sp.dsBlur}px rgba(0,0,0,${Math.min(1, sp.dsAlpha).toFixed(2)})`,
    `${offX}px ${offY}px ${sp.layerShadowSize}px rgba(0,0,0,0.85)`,
  ];

  if (sp.glowMode === 'se_deepglow') {
    shadows.push(
      ...buildSeDeepGlowShadows(glowRgb, {
        boost: sp.seGlowBoost ?? 1.0,
        isWhite: !glowOverride && (white || hollow),
      }),
    );
  } else if (sp.glowMode === 'deepglow2') {
    const sc = !glowOverride && (white || hollow) ? 0.55 : 1.0;
    shadows.push(
      ...buildDeepGlowShadows(glowRgb, {
        strength: (sp.dgStrength ?? 0.26) * sc,
        oalpha: !glowOverride && (white || hollow) ? 0.55 : (sp.dgOAlpha ?? 1.32),
        deepglow2nd: !glowOverride && (white || hollow) ? undefined : sp.dg2,
      }),
    );
  } else {
    const cleanOutline = tok.outline && !hollow && !sp.strokePx; // deagzzz red_outline: clean white border, no colored halo
    const mult = !glowOverride && (white || hollow) ? 0.42 : cleanOutline ? 0.18 : 1.0;
    shadows.push(...buildEdgeGlowShadows(glowRgb, (sp.eg1 ?? 0.19) * mult, (sp.eg2 ?? 0.81) * mult, 1.5));
  }

  const sw = sp.strokePx ?? st.strokeWidth;
  // red_outline / white_outline / se_text4: crisp WHITE outer border around solid fill
  const stroke = outline
    ? `${hollow ? sw : sw * 2}px ${hollow || sp.strokeColor || (tok.outline && !sp.strokePx) ? (sp.strokeColor ?? 'rgba(255,255,255,0.95)') : css(glowRgb, 0.92)}`
    : undefined;

  return {
    ...base(st, effectiveHex, italic),
    color: hollow ? 'rgba(0,0,0,0.34)' : effectiveHex,
    WebkitTextStroke: stroke,
    paintOrder: 'stroke fill',
    textShadow: shadows.join(', '),
    filter: !glowOverride && (white || hollow)
      ? 'drop-shadow(0 0 10px rgba(255,255,255,0.34))'
      : (tok.outline && !sp.strokePx && !glowOverride && sp.glowMode !== 'se_deepglow')
      ? 'drop-shadow(0 4px 8px rgba(0,0,0,0.6))'
      : `drop-shadow(0 0 ${sp.glowMode === 'se_deepglow' ? 18 : sp.glowMode === 'deepglow2' ? Math.round(24 * (sp.dgStrength ?? 0.3) + 10) : 16}px ${css(glowRgb, 0.62)})`,
  };
};

// Fill layer for Poori presets: exact gradientoverlay2 + smoothbevel specular rim, 14-stop rainbow, or turbulence2 magma
const pooriFillStyle = (
  c: string,
  sp: PooriSpec,
  st: XSStyle,
  t: number,
  forceItalic: boolean,
  forceOutline: boolean,
): React.CSSProperties => {
  const tok = parseToken(c, st);
  const italic = forceItalic || tok.italic || sp.italic;
  const outline = forceOutline || tok.outline || Boolean(sp.strokePx);
  if (tok.hollow) {
    return {...base(st, 'rgba(0,0,0,0.34)', italic), color: 'rgba(0,0,0,0.34)'};
  }
  if (sp.fireTurb) {
    // Layer 44 turbulence2 (#ea1900 <-> #ffffff, scale=2.42, evolution: 1.17 -> 4.49)
    const evo = 1.17 + (t * 1.53) % 3.32;
    const p1 = 18 + 14 * Math.sin(evo * 2.1);
    const p2 = 52 + 16 * Math.cos(evo * 1.7 + 1.1);
    const p3 = 82 + 10 * Math.sin(evo * 2.7 + 2.3);
    return {
      ...base(st, '#ea1900', italic),
      color: 'transparent',
      WebkitBackgroundClip: 'text',
      backgroundClip: 'text',
      backgroundImage: `linear-gradient(${148 + 14 * Math.sin(evo)}deg, #ea1900 0%, #ff4e1a ${Math.max(5, p1 - 12)}%, #ffffff ${p1}%, #ff2a00 ${p2 - 14}%, #fff5eb ${p2}%, #ea1900 ${Math.min(95, p3)}%, #ffffff 100%)`,
      backgroundSize: '180% 180%',
      backgroundPosition: `${((evo * 38) % 100).toFixed(1)}% ${((evo * 24) % 100).toFixed(1)}%`,
    };
  }
  if (sp.rainbow14 || sp.rainbow9) {
    const col = sp.rainbow9 ? sampleVipfxRainbow(t) : samplePooriRainbow(t);
    const rgbc = rgb(col);
    const bev = sp.bevelColor ? rgb(sp.bevelColor) : [255, 255, 255];
    const rim = mix(rgbc, bev, sp.bevelStrength ?? 0.50);
    const deep = mix(rgbc, [0, 0, 0], 0.14);
    return {
      ...base(st, col, italic),
      color: 'transparent',
      WebkitBackgroundClip: 'text',
      backgroundClip: 'text',
      backgroundImage: `linear-gradient(${sp.bevelAngle ?? 125}deg, ${css(rim)} 0%, ${css(rgbc)} 26%, ${css(rgbc)} 72%, ${css(deep)} 100%)`,
    };
  }
  if (sp.ridges) {
    // Speed Edits text_anim.xml Group 2 ridges2: metallic specular shimmer between white & gold/cyan (or word's color)
    const {hex: wHex} = pooriColorHex(c, st, sp);
    const c2 = isWhite(wHex) ? sp.ridges[1] : wHex;
    const c2rgb = rgb(c2);
    const c1rgb = rgb(sp.ridges[0]);
    const mid = mix(c2rgb, c1rgb, 0.45);
    const shift = (t * 28) % 100;
    return {
      ...base(st, c2, italic),
      color: 'transparent',
      WebkitBackgroundClip: 'text',
      backgroundClip: 'text',
      backgroundImage: `linear-gradient(125deg, ${css(c2rgb)} 0%, ${css(c1rgb)} 24%, ${css(mid)} 42%, ${css(c2rgb)} 60%, ${css(c1rgb)} 82%, ${css(c2rgb)} 100%)`,
      backgroundSize: '190% 190%',
      backgroundPosition: `${shift.toFixed(1)}% 50%`,
    };
  }
  // If the preset has a signature 2-stop gradientoverlay2 and the word isn't overridden to white/another color
  const usePresetGrad = Boolean(sp.grad) && (sp.id !== 'poori_text' && sp.id !== 'vipfx_text' && (isWhite(tok.col) || tok.col.toLowerCase() === sp.defaultColor.toLowerCase()));
  if (usePresetGrad && sp.grad) {
    const [topHex, botHex, ang] = sp.grad;
    const topC = rgb(topHex);
    const botC = rgb(botHex);
    const bev = sp.bevelColor ? rgb(sp.bevelColor) : [255, 255, 255];
    const rim = mix(topC, bev, sp.bevelStrength ?? 0.45);
    return {
      ...base(st, topHex, italic),
      color: 'transparent',
      WebkitBackgroundClip: 'text',
      backgroundClip: 'text',
      backgroundImage: `linear-gradient(${ang}deg, ${css(rim)} 0%, ${css(topC)} 16%, ${css(botC)} 100%)`,
    };
  }
  const {hex: col} = pooriColorHex(c, st, sp);
  const rgbc = rgb(col);
  const white = isWhite(col);
  if (outline && (!sp.bevelColor || (tok.outline && !sp.strokePx))) {
    const topC = mix(rgbc, [255, 225, 225], 0.14);
    const botC = mix(rgbc, [0, 0, 0], 0.12);
    return {
      ...base(st, col, italic),
      color: 'transparent',
      WebkitBackgroundClip: 'text',
      backgroundClip: 'text',
      backgroundImage: `linear-gradient(180deg, ${css(topC)} 0%, ${css(rgbc)} 45%, ${css(botC)} 100%)`,
    };
  }
  const bevRgb = sp.bevelColor && !white ? rgb(sp.bevelColor) : [255, 255, 255];
  const rim = white ? [255, 255, 255] : mix(rgbc, bevRgb, sp.bevelStrength ?? 0.48);
  const lite = white ? [255, 255, 255] : mix(rgbc, [255, 255, 255], 0.16);
  const deep = white ? [232, 236, 242] : mix(rgbc, [0, 0, 0], 0.14);
  return {
    ...base(st, col, italic),
    color: 'transparent',
    WebkitBackgroundClip: 'text',
    backgroundClip: 'text',
    backgroundImage: `linear-gradient(${sp.bevelAngle ?? 135}deg, ${css(rim)} 0%, ${css(lite)} 14%, ${css(rgbc)} 48%, ${css(deep)} 100%)`,
  };
};

// Parse token modifiers: e.g. 'red_outline', 'white_outline', 'hollow', 'red_outline:italic', 'yellow:italic', 'green:rainbow:italic'
export const parseToken = (raw: string, st: XSStyle = XS_DEFAULT) => {
  const parts = raw.split(':');
  let baseName = parts[0] || 'white';
  let outline = parts.includes('outline');
  let hollow = parts.includes('hollow');
  const italic = parts.includes('italic');
  const rainbow = parts.includes('rainbow');
  if (baseName === 'hollow' || baseName === 'white_outline') {
    outline = true;
    hollow = true;
    baseName = 'hollow';
  } else if (baseName === 'outline') {
    outline = true;
    baseName = 'outline';
  } else if (baseName.endsWith('_outline')) {
    outline = true;
    baseName = baseName.slice(0, -'_outline'.length) || 'outline';
  }
  const col = st.colors[baseName] ?? (baseName.startsWith('#') ? baseName : '#ffffff');
  return {col, outline, hollow, italic, rainbow};
};

const isWhite = (col: string) => col.toLowerCase() === '#ffffff';

const base = (st: XSStyle, col: string, italic: boolean): React.CSSProperties => ({
  fontFamily: st.family, fontWeight: st.weight, fontSize: '1em', letterSpacing: `${st.tracking}em`, lineHeight: 1.12,
  fontStyle: italic ? 'italic' : 'normal', whiteSpace: 'pre', color: col,
});

// Back layer: AE two-tier black drop shadow (tight down-right + wide ambient halo) + Deep Glow 3 own-colour bloom
export const backStyle = (c: string, st: XSStyle = XS_DEFAULT, forceItalic = false, forceOutline = false, glowOverride?: string): React.CSSProperties => {
  const tok = parseToken(c, st);
  const col = tok.col; const rgbc = rgb(col); const white = isWhite(col);
  const italic = forceItalic || tok.italic;
  const outline = forceOutline || tok.outline;
  const hollow = tok.hollow;
  const glowRgb = glowOverride ? rgb(parseToken(glowOverride, st).col) : (white || hollow) ? [255, 255, 255] : rgbc;
  const glowBoost = glowOverride || col.toLowerCase() === st.colors.red.toLowerCase() || (outline && !hollow) ? 1.25 : 1.0;
  const g1 = !glowOverride && (white || hollow) ? 0.50 : st.glowAlpha;
  const g2 = !glowOverride && (white || hollow) ? 0.25 : st.glow2Alpha;
  const g3 = !glowOverride && (white || hollow) ? 0.12 : 0.36;

  const shadows = [
    `${st.dx}px ${st.dy}px ${st.blur}px rgba(0,0,0,${st.shadowAlpha})`,
    `0px 0px ${st.ambientBlur}px rgba(0,0,0,${st.ambientAlpha})`,
    `0px 2px ${Math.round(st.ambientBlur * 1.7)}px rgba(0,0,0,${(st.ambientAlpha * 0.65).toFixed(2)})`,
    `0 0 ${Math.round(st.glow * glowBoost)}px ${css(glowRgb, g1)}`,
    `0 0 ${Math.round(st.glow2 * glowBoost)}px ${css(glowRgb, g2)}`,
    `0 0 ${Math.round(st.glow2 * 1.9 * glowBoost)}px ${css(glowRgb, g3)}`,
  ];

  // For white-stroked emphasis words, give the back layer a matching outer stroke width so shadow/glow hugs the full outer silhouette
  const stroke = outline
    ? `${hollow ? st.strokeWidth : st.strokeWidth * 2}px ${hollow ? 'rgba(255,255,255,0.88)' : css(glowRgb, 0.92)}`
    : (st.edge > 0 ? `${st.edge * 2}px rgba(0,0,0,0.85)` : undefined);
  return {
    ...base(st, col, italic),
    color: hollow ? 'rgba(0,0,0,0.35)' : (outline ? col : (white ? '#ffffff' : col)),
    WebkitTextStroke: stroke,
    paintOrder: 'stroke fill',
    textShadow: shadows.join(', '),
    filter: (white || hollow)
      ? `drop-shadow(0 0 12px rgba(255,255,255,0.38))`
      : `drop-shadow(0 0 ${Math.round(18 * glowBoost)}px ${css(glowRgb, 0.58)})`,
  };
};

// Fill layer: AE S_Gradient vertical top-to-bottom + Bevel Alpha 2 crisp top specular rim,
// OR rich vivid red/accent fill for white-stroked emphasis words, OR translucent dark fill for hollow white-stroke words
export const fillStyle = (c: string, st: XSStyle = XS_DEFAULT, forceItalic = false, forceOutline = false): React.CSSProperties => {
  const tok = parseToken(c, st);
  const col = tok.col; const rgbc = rgb(col); const white = isWhite(col);
  const italic = forceItalic || tok.italic;
  const outline = forceOutline || tok.outline;
  if (tok.hollow) {
    return {
      ...base(st, 'rgba(0,0,0,0.34)', italic),
      color: 'rgba(0,0,0,0.34)',
    };
  }
  if (outline) {
    // Rich vivid red/accent interior (matches deagzzzshorts "NO WAY" / "WOULD'VE CAME" / "IS THAT SUPPOSED")
    const topC = mix(rgbc, [255, 215, 215], 0.16);
    const botC = mix(rgbc, [0, 0, 0], 0.14);
    return {
      ...base(st, col, italic),
      color: 'transparent', WebkitBackgroundClip: 'text', backgroundClip: 'text',
      backgroundImage: `linear-gradient(180deg, ${css(topC)} 0%, ${css(rgbc)} 45%, ${css(botC)} 100%)`,
    };
  }
  const rim = white ? [255, 255, 255] : mix(rgbc, [255, 255, 255], Math.min(0.72, st.bevel ?? 0.34));
  const lite = white ? [255, 255, 255] : mix(rgbc, [255, 255, 255], st.letterLight);
  const deep = white ? [234, 236, 242] : mix(rgbc, [0, 0, 0], 0.10);
  return {
    ...base(st, col, italic),
    color: 'transparent', WebkitBackgroundClip: 'text', backgroundClip: 'text',
    backgroundImage: `linear-gradient(${st.letterAngle}deg, ${css(rim)} 0%, ${css(lite)} 10%, ${css(rgbc)} 46%, ${css(deep)} 100%)`,
  };
};

// Outer-only white border behind solid fill for red_outline (so thin stems like 1/I/L keep 100% vivid red interior!)
const strokeUnderStyle = (c: string, st: XSStyle = XS_DEFAULT, forceItalic = false, forceOutline = false): React.CSSProperties => {
  const tok = parseToken(c, st);
  const italic = forceItalic || tok.italic;
  const outline = (forceOutline || tok.outline) && !tok.hollow;
  if (!outline) {
    return {...base(st, 'transparent', italic), color: 'transparent'};
  }
  return {
    ...base(st, '#ffffff', italic),
    color: '#ffffff',
    WebkitTextStroke: `${(st.strokeWidth * 2.0).toFixed(1)}px #ffffff`,
    WebkitTextFillColor: '#ffffff',
    paintOrder: 'stroke fill',
    filter: 'drop-shadow(0 0 3px rgba(255,255,255,0.72))',
  };
};

// Crisp white stroke-over-fill layer for hollow white_outline words (short7 "PROFESSIONALS")
const strokeOverStyle = (c: string, st: XSStyle = XS_DEFAULT, forceItalic = false, forceOutline = false): React.CSSProperties => {
  const tok = parseToken(c, st);
  const italic = forceItalic || tok.italic;
  const isHollow = tok.hollow && (forceOutline || tok.outline);
  if (!isHollow) {
    return {...base(st, 'transparent', italic), color: 'transparent'};
  }
  return {
    ...base(st, 'transparent', italic),
    color: 'transparent',
    WebkitTextStroke: `${st.strokeWidth}px #ffffff`,
    filter: 'drop-shadow(0 0 4px rgba(255,255,255,0.78))',
  };
};

// Moving white shine strictly INSIDE colored letters (Pass 3 calibrated against 60fps short1/short5/short7):
// Fast slanted soft-feathered Gaussian-like white light bands gliding across the glyphs (angle ~106deg matching italic slant)
export const shineMask = (t: number, st: XSStyle = XS_DEFAULT, seed = 0, secondary = false): React.CSSProperties => {
  const ang = (st.shineAngle ?? 106) + (secondary ? -5 : 0);
  const period = secondary ? Math.round(st.shinePeriod * 1.43) : st.shinePeriod;
  const speed = secondary ? -st.shineSpeed * 0.45 : st.shineSpeed;
  const alpha = secondary ? st.shine * 0.52 : st.shine;
  const w = Math.min(46, st.shineWidth * 54 * (secondary ? 1.18 : 1.0));
  const m = `linear-gradient(${ang}deg, transparent ${50 - w}%, rgba(0,0,0,${(alpha * 0.28).toFixed(3)}) ${50 - w * 0.56}%, rgba(0,0,0,${alpha.toFixed(3)}) 50%, rgba(0,0,0,${(alpha * 0.28).toFixed(3)}) ${50 + w * 0.56}%, transparent ${50 + w}%)`;
  const x = ((t * speed + seed * (secondary ? 89 : 137)) % period + period) % period;
  const sz = `${period}px 100%`;
  return {
    WebkitMaskImage: m, maskImage: m, WebkitMaskSize: sz, maskSize: sz, WebkitMaskRepeat: 'repeat-x', maskRepeat: 'repeat-x',
    WebkitMaskPosition: `${x.toFixed(1)}px 0`, maskPosition: `${x.toFixed(1)}px 0`,
  };
};

export type Glyph = {t: string; c: string; o: number; b?: number; italic?: boolean; outline?: boolean};

const wordSpan = (g: Glyph, i: number, styleFn: (c: string, it: boolean, out: boolean) => React.CSSProperties, lineItalic: boolean, t = 0) => {
  const blurFilter = g.b && g.b > 0.1 ? `blur(${g.b.toFixed(1)}px)` : undefined;
  const tok = parseToken(g.c);
  const rainbowFilter = tok.rainbow ? `hue-rotate(${((t * 260 + i * 35) % 360).toFixed(1)}deg)` : undefined;
  const s = styleFn(g.c, lineItalic || Boolean(g.italic), Boolean(g.outline));
  const combinedFilter = [s.filter, rainbowFilter, blurFilter].filter(Boolean).join(' ') || undefined;
  return (
    <span key={i} style={{...s, opacity: g.o, filter: combinedFilter, display: 'inline-block'}}>
      {g.t}
    </span>
  );
};

// Measured raw line width in px at st.size
export const measureLineWidth = (words: string[], st: XSStyle = XS_DEFAULT, g: number = st.gap) =>
  words.reduce((a, t) => a + measureText({text: t, fontFamily: st.family, fontWeight: String(st.weight), fontSize: st.size, letterSpacing: `${st.tracking}em`}).width, 0)
  + Math.max(0, words.length - 1) * g * st.size + st.strokeWidth * 2 + st.dx + 12;

// Fit: scale a line down if it would come within 64 px of frame edges (with room for subtle float/scale)
export const lineFit = (words: string[], st: XSStyle = XS_DEFAULT, g: number = st.gap, safety = 1.07) => {
  const wid = measureLineWidth(words, st, g);
  return Math.min(1, (1080 - 128) / safety / Math.max(1, wid));
};

export const XSLine: React.FC<{
  gs: Glyph[]; t: number; st?: XSStyle; gap?: number; seed?: number;
  fitOverride?: number; italic?: boolean; hueDeg?: number;
  preset?: TextPresetId; dur?: number; glowColor?: string;
}> = ({gs, t, st = XS_DEFAULT, gap, seed = 0, fitOverride, italic = false, hueDeg = 0, preset, dur = 2.015, glowColor}) => {
  const sp = preset ? POORI_TEXT_PRESETS[preset] : undefined;
  const effSt = sp ? resolvePooriStyle(preset!, st, t, dur) : st;
  const effItalic = sp ? (italic || sp.italic) : italic;
  const g = gap ?? effSt.gap;
  const fit = fitOverride ?? lineFit(gs.map((x) => x.t), effSt, g);
  const row: React.CSSProperties = {
    display: 'flex', justifyContent: 'center', alignItems: 'baseline',
    gap: `${g}em`, fontSize: effSt.size * fit,
  };
  const over: React.CSSProperties = {...row, position: 'absolute', left: 0, top: 0, width: '100%'};

  const hasSolidOutline = Boolean(sp?.strokePx) || gs.some((x) => {
    const tok = parseToken(x.c, effSt);
    return (x.outline || tok.outline) && !tok.hollow;
  });
  const hasHollowOutline = gs.some((x) => {
    const tok = parseToken(x.c, effSt);
    return (x.outline || tok.outline) && tok.hollow;
  });
  const isMultiColorCaptionPreset = sp && (sp.id === 'poori_text' || sp.id === 'vipfx_text');
  const hasColored = Boolean(sp && !isMultiColorCaptionPreset) || gs.some((x) => {
    const tok = parseToken(x.c, effSt);
    return !isWhite(tok.col) && !tok.hollow;
  });
  const shade = effSt.shade > 0 ? `linear-gradient(180deg, transparent 50%, rgba(0,0,0,${effSt.shade}) 100%)` : undefined;

  // White shine applies strictly inside solid colored letters (never over pure white or hollow stroked words)
  const shineW = (c: string, it: boolean, out: boolean): React.CSSProperties => {
    const tok = parseToken(c, effSt);
    const forceColored = Boolean(sp && !isMultiColorCaptionPreset);
    const skip = (!forceColored && isWhite(tok.col)) || tok.hollow || (out && !tok.col);
    return {
      ...base(effSt, '#ffffff', it),
      color: skip ? 'rgba(255,255,255,0)' : '#ffffff',
    };
  };

  // Layer 39 randomdisplace (mag: 50->0, evo: 22.41->0, ease=EASE_DISPLACE) + motionblur4 (tune: 1.9->0)
  const dispP = sp?.displace ? Math.min(1, t / Math.max(0.2, dur * 0.4923)) : 1;
  const dispMag = sp?.displace ? 50 * (1 - EASE_DISPLACE(dispP)) : 0;
  const dispEvo = sp?.displace ? 22.41 * (1 - EASE_DISPLACE(dispP)) : 0;
  const dispBlur = sp?.displace ? 1.9 * Math.max(0, 1 - t / Math.max(0.2, dur * 0.5166)) * 3.8 : 0;

  const renderSpan = (
    x: Glyph,
    i: number,
    styleFn: (c: string, it: boolean, out: boolean) => React.CSSProperties,
  ) => {
    const dx = dispMag > 0.2 ? dispMag * 0.42 * Math.sin(dispEvo * 1.9 + i * 2.3 + seed) : 0;
    const dy = dispMag > 0.2 ? dispMag * 0.42 * Math.cos(dispEvo * 1.7 + i * 3.1 + seed) : 0;
    const extraBlur = (x.b ?? 0) + dispBlur;
    const blurFilter = extraBlur > 0.15 ? `blur(${extraBlur.toFixed(1)}px)` : undefined;
    const tok = parseToken(x.c, effSt);
    const rainbowFilter = tok.rainbow && !sp?.rainbow14 ? `hue-rotate(${((t * 260 + i * 35) % 360).toFixed(1)}deg)` : undefined;
    const wf = wordFontOf(x.c);
    const s0 = styleFn(x.c, effItalic || Boolean(x.italic) || Boolean(wf?.italic), Boolean(x.outline) || Boolean(sp?.strokePx));
    const s = wf ? {...s0, fontFamily: wf.family, fontWeight: wf.weight, letterSpacing: `${wf.tracking ?? 0.04}em`} : s0;
    const combinedFilter = [s.filter, rainbowFilter, blurFilter].filter(Boolean).join(' ') || undefined;
    return (
      <span
        key={i}
        style={{
          ...s,
          opacity: x.o,
          filter: combinedFilter,
          display: 'inline-block',
          transform: (Math.abs(dx) > 0.1 || Math.abs(dy) > 0.1) ? `translate(${dx.toFixed(1)}px, ${dy.toFixed(1)}px)` : undefined,
        }}>
        {x.t}
      </span>
    );
  };

  // Layer 40 wavewarp2 + fractalwarp4 SVG displacement filter
  const waveId = sp?.waveWarp ? `pw-${seed}-${Math.round(t * 60)}` : undefined;
  const waveFreqY = 0.018 + 0.004 * Math.sin(t * 3.1);
  const waveScale = sp?.waveWarp ? 7.5 : 0;

  const backFn = sp
    ? (c: string, it: boolean, out: boolean) => pooriBackStyle(c, sp, effSt, t, it, out, glowColor)
    : (c: string, it: boolean, out: boolean) => backStyle(c, effSt, it, out, glowColor);
  const fillFn = sp
    ? (c: string, it: boolean, out: boolean) => pooriFillStyle(c, sp, effSt, t, it, out)
    : (c: string, it: boolean, out: boolean) => fillStyle(c, effSt, it, out);

  const outerFilters = [
    Math.abs(hueDeg) > 0.5 ? `hue-rotate(${hueDeg.toFixed(1)}deg)` : '',
    waveId ? `url(#${waveId})` : '',
  ].filter(Boolean).join(' ') || undefined;

  // se_text5 wipe2 feathered left-to-right reveal (end: 0.004 -> 1.000 over first 55% of dur, feather=9.1%)
  const wipePct = sp?.wipeReveal ? Math.min(115, (t / Math.max(0.28, dur * 0.55)) * 115) : 115;
  const wipeMask = sp?.wipeReveal && wipePct < 112
    ? `linear-gradient(90deg, #000 0%, #000 ${Math.max(0, wipePct - 9.1).toFixed(1)}%, transparent ${Math.min(100, wipePct).toFixed(1)}%, transparent 100%)`
    : undefined;

  const usePooriStripes = Boolean(sp?.stripes);
  const useDefaultShine = !sp && effSt.shine > 0 && hasColored;

  return (
    <div
      style={{
        position: 'relative',
        filter: outerFilters,
        transform: sp?.skewDeg ? `skewX(${sp.skewDeg}deg)` : undefined,
        WebkitMaskImage: wipeMask,
        maskImage: wipeMask,
      }}>
      {waveId && (
        <svg width={0} height={0} style={{position: 'absolute', pointerEvents: 'none'}}>
          <defs>
            <filter id={waveId} x="-10%" y="-20%" width="120%" height="140%">
              <feTurbulence type="fractalNoise" baseFrequency={`0.008 ${waveFreqY.toFixed(4)}`} numOctaves={2} seed={Math.round(t * 14) % 97} result="turb" />
              <feDisplacementMap in="SourceGraphic" in2="turb" scale={waveScale} xChannelSelector="R" yChannelSelector="G" />
            </filter>
          </defs>
        </svg>
      )}
      <div style={row}>{gs.map((x, i) => renderSpan(x, i, backFn))}</div>
      {hasSolidOutline && (
        <div style={over}>
          {gs.map((x, i) => renderSpan(x, i, (c, it, out) => strokeUnderStyle(c, effSt, it, out)))}
        </div>
      )}
      <div style={over}>{gs.map((x, i) => renderSpan(x, i, fillFn))}</div>
      {usePooriStripes && hasColored && (
        <div style={{...over, ...pooriStripesMask(t, dur, seed)}}>
          {gs.map((x, i) => renderSpan(x, i, (c, it, out) => shineW(c, it, out)))}
        </div>
      )}
      {useDefaultShine && (
        <>
          <div style={{...over, ...shineMask(t, effSt, seed, false)}}>
            {gs.map((x, i) => wordSpan(x, i, (c, it, out) => shineW(c, it, out), effItalic, t))}
          </div>
          <div style={{...over, ...shineMask(t, effSt, seed, true)}}>
            {gs.map((x, i) => wordSpan(x, i, (c, it, out) => shineW(c, it, out), effItalic, t))}
          </div>
        </>
      )}
      {hasHollowOutline && (
        <div style={over}>
          {gs.map((x, i) => renderSpan(x, i, (c, it, out) => strokeOverStyle(c, effSt, it, out)))}
        </div>
      )}
      {shade && (
        <div style={{...over, WebkitMaskImage: shade, maskImage: shade}}>
          {gs.map((x, i) => renderSpan(x, i, (_c, it) => base(effSt, '#000', it)))}
        </div>
      )}
    </div>
  );
};

// All verified deagzzzshorts fonts:
//   1. LEMON MILK (MARSNEV, free personal / commercial license) - primary captions, speech, outlined emphasis
//   2. Rubik (Google Fonts, SIL OFL 1.1) - short1 titles/actions, short3/short7 outros, @DEAGZZZSHORTS watermark
//   3. Luckiest Guy (Google Fonts, Apache 2.0) - short4 *FLASHBACK* callout badge
//   4. Montserrat (Google Fonts, SIL OFL 1.1) - legacy fallback
export const xsFontFaces = [
  ['LemonMilkBold', 'fonts/lemonmilk/LEMONMILK-Bold.otf', '100 900', 'normal'], ['LemonMilkBold', 'fonts/lemonmilk/LEMONMILK-BoldItalic.otf', '100 900', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Bold.otf', '700', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-BoldItalic.otf', '700', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Medium.otf', '500', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-MediumItalic.otf', '500', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Regular.otf', '400', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-RegularItalic.otf', '400', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Light.otf', '300', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-LightItalic.otf', '300', 'italic'],
  ['Rubik', 'fonts/rubik/Rubik-Normal.ttf', '100 900', 'normal'], ['Rubik', 'fonts/rubik/Rubik-Italic.ttf', '100 900', 'italic'],
  ['LuckiestGuy', 'fonts/luckiestguy/LuckiestGuy-Regular.ttf', '400', 'normal'],
  ['Fredoka', 'fonts/fredoka-700-normal.woff2', '700', 'normal'],
  ['Montserrat', 'fonts/montserrat-var-normal.woff2', '100 900', 'normal'], ['Montserrat', 'fonts/montserrat-var-italic.woff2', '100 900', 'italic'],
  ['Poppins', 'fonts/Poppins-ExtraBoldItalic.ttf', '800', 'italic'], ['Poppins', 'fonts/Poppins-BlackItalic.ttf', '900', 'italic'],
  ['Baloo2', 'fonts/Baloo2.ttf', '400 800', 'normal'],
] as const;

// deagzzz per-word font switch (refs mix 3-5 faces inside one caption): colour token part, e.g. 'green:italic:poppins'
export const WORD_FONTS: Record<string, {family: string; weight: number; italic?: boolean; tracking?: number}> = {
  poppins: {family: 'Poppins', weight: 800, italic: true, tracking: 0.02},
  poppinsblack: {family: 'Poppins', weight: 900, italic: true, tracking: 0.01},
  mont: {family: 'Montserrat', weight: 800, tracking: 0.04},
  montblack: {family: 'Montserrat', weight: 900, tracking: 0.03},
  lemon: {family: 'LemonMilkBold', weight: 700, tracking: 0.06},
  baloo: {family: 'Baloo2', weight: 800, tracking: 0.03},
  fredoka: {family: 'Fredoka', weight: 700, tracking: 0.04},
  luckiest: {family: 'LuckiestGuy', weight: 400, tracking: 0.05},
};
export const wordFontOf = (c: string) => {
  const k = c.split(':').find((x) => x in WORD_FONTS);
  return k ? WORD_FONTS[k] : undefined;
};

```

## Appendix B — exact entrance animation curves per preset (presetEnter)
```tsx
const presetEnter = (preset: TextPresetId, t: number, dur: number, maxPopPeak: number): {sc: number; op: number} => {
  let sc = 1; let op = 1;
  // Exact vipfx XML & preset_poori.xml scale & opacity curves per text layer!
  if (preset === 'vipfx_text_popup') {
    // Texts L0: scale 1.055->1.391 (0.76->1.0) over 0.325s via elastic(0.3580729, 1.0, 0.0, 0.56369483)
    const p = clamp01(t / Math.min(0.325, Math.max(0.18, dur * 0.30)));
    sc = lerp(0.76, 1.0, elasticEase(p, 0.3580729, 0.135));
    op = clamp01(t / 0.11);
  } else if (preset === 'vipfx_text_scale' || preset === 'vipfx_text') {
    // Texts L1: scale 0.65->1.00 over 37% (EASE_VIPFX_SCALE_UP), hold to 75%, then 1.00->0.68 (EASE_VIPFX_SCALE_DOWN)
    const pUp = clamp01(t / Math.max(0.20, dur * 0.3708));
    const pDn = clamp01((t - dur * 0.7546) / Math.max(0.14, dur * 0.2454));
    sc = t < dur * 0.7546 ? lerp(0.65, 1.0, EASE_VIPFX_SCALE_UP(pUp)) : lerp(1.0, 0.68, EASE_VIPFX_SCALE_DOWN(pDn));
    op = clamp01(t / Math.max(0.08, dur * 0.11));
  } else if (preset === 'vipfx_text_money') {
    // Texts L4: giant slam-down elastic 2.224->1.404 (1.55->1.00) over 0.458s via elastic(0.35416666, 1.0, 0.0, 1.0)
    const p = clamp01(t / Math.min(0.458, Math.max(0.22, dur * 0.28)));
    const peakStart = Math.min(1.52, maxPopPeak);
    sc = lerp(peakStart, 1.0, elasticEase(p, 0.35416666, 0.14));
    op = Math.min(1, t / 0.04 + 0.6);
  } else if (preset === 'vipfx_text_colorchange') {
    // Texts L3: scale 0.87->1.00 over 58% via cubicBezier(0, 0, 0.44641986, 1)
    sc = lerp(0.87, 1.0, EASE_VIPFX_COLOR_SCALE(clamp01(t / Math.max(0.22, dur * 0.5828))));
    op = 1;
  } else if (preset === 'vipfx_text_texture') {
    // Texts L6: scale 0.87->1.00 over 75% via cubicBezier(0, 0, 0.7448, 1)
    sc = lerp(0.87, 1.0, EASE_TEXT_ZOOM_74(clamp01(t / Math.max(0.22, dur * 0.7475))));
    op = 1;
  } else if (preset === 'vipfx_text_fade' || preset === 'vipfx_text_realization' || preset === 'vipfx_text_stroke') {
    sc = 1.0;
    op = 1;
  } else if (preset === 'poori_text_blue_pop') {
    // L45: scale 0.379->0.923 (0.41->1.0) over 0.492s via elastic(0.31705728, 1.0, 0.12849265, 1.0)
    const p = clamp01(t / Math.min(0.492, Math.max(0.24, dur * 0.35)));
    sc = lerp(0.41, 1.0, elasticEase(p, 0.31705728, 0.12849265));
    op = Math.min(1, t / 0.05 + 0.5);
  } else if (preset === 'poori_text_orange') {
    // L39: scale 0.643->0.999 over 0.492*dur via cubicBezier(0,0,0.15583333,1)
    const p = clamp01(t / Math.max(0.22, dur * 0.4923));
    sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_16(p));
    op = 1;
  } else if (preset === 'poori_text_red_stroke') {
    // L46: scale 0.643->0.999 over 0.459*dur via cubicBezier(0,0,0.51,1), fade-in 0.12*dur
    const p = clamp01(t / Math.max(0.22, dur * 0.4591));
    sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_51(p));
    op = clamp01(t / Math.max(0.10, dur * 0.12));
  } else if (preset === 'poori_text_pink') {
    // L43: scale 0.529->1.000 over 0.417*dur via cubicBezier(0,0,0.74,1), fade-in 0.10*dur
    const p = clamp01(t / Math.max(0.22, dur * 0.4174));
    sc = lerp(0.529, 1.0, EASE_TEXT_ZOOM_74(p));
    op = clamp01(t / Math.max(0.09, dur * 0.10));
  } else if (preset === 'poori_text_gold_aura' || preset === 'poori_text_green_stroke') {
    // Group 1/2 callout titles: snappy pop-settle
    sc = popScale(t, Math.min(1.22, maxPopPeak));
    op = Math.min(1, t / 0.06 + 0.45);
  } else {
    // L40, L41, L42, L44: scale 0.643->0.999 over 0.459*dur via cubicBezier(0,0,0.74,1)
    const p = clamp01(t / Math.max(0.24, dur * 0.4591));
    sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_74(p));
    op = clamp01(t / Math.max(0.10, dur * 0.12));
  }
  return {sc, op};
};

// Speech captions: soft per-word fade-in (~0.10 s), smooth Easy Ease scale-in (93% -> 100%), subtle organic float, clean exit fade-out

```

## Appendix C — caption layout / per-word timing (Captions component)
```tsx
const Captions: React.FC<{d: FData}> = ({d}) => {
  const f = useCurrentFrame();
  const c = d.caps.find((x) => f >= x.f0 && f < x.f1);
  if (!c || d.ev.some((e) => e.kind === 'action' && e.y === undefined && f >= e.f0 && f < e.f1)) return null;
  const preset = c.preset ?? d.capStyle?.preset;
  const baseSt = resolveFont(c.font ?? d.capStyle?.font, XS_DEFAULT);
  const st0: XSStyle = {
    ...baseSt,
    size: d.capStyle?.size ?? baseSt.size,
    shine: d.capStyle?.shine ?? baseSt.shine,
  };
  const t = (f - c.f0) / d.fps;
  const rem = (c.f1 - f) / d.fps;
  const dur = (c.f1 - c.f0) / d.fps;
  const st = preset ? resolvePooriStyle(preset, st0, t, dur) : st0;
  const lineItalic = Boolean(d.capStyle?.italic);
  const isSePreset = Boolean(preset && preset.startsWith('se_text'));
  // Scale-in: Speed Edits text_anim.xml uses clean steady scale (1.0) with soft 0.175s per-word opacity fade-in;
  // legacy poori/vipfx presets keep subtle 0.91->1.00 push.
  // vipfx / poori presets: each caption plays its preset's own pack-XML entrance (pop-up elastic, scale up/down, money slam, ...)
  const pe = preset && !isSePreset && c.f0 >= d.fps ? presetEnter(preset, t, dur, 1.4) : {sc: 1, op: 1};
  const scIn = (c.f0 < d.fps || isSePreset)
    ? 1.0
    : preset
      ? pe.sc
      : 0.93 + 0.07 * smoothstep(t / 0.26);
  const scDrift = isSePreset ? 1.0 : 1 + Math.min(0.03, 0.02 * t);
  // Exit fade-out: text_anim.xml fades out cleanly over final ~0.17s (no blur smear for se_text)
  const exitDur = isSePreset ? 0.15 : 0.12;
  const exitO = dur > 0.36 ? Math.min(1, rem / exitDur) : 1;
  const exitBlur = !isSePreset && exitO < 0.99 ? (1 - exitO) * 3.5 : 0;
  // Subtle organic float (Limes captions track head cleanly with minimal jitter)
  const fl = f >= d.fps ? floatXYR(t, c.f0, isSePreset ? 0.9 : 1.8, isSePreset ? 0.10 : 0.22) : {x: 0, y: 0, r: 0};
  const wordFadeFrames = Math.max(2, Math.round((isSePreset ? 0.14 : 0.10) * d.fps));
  const fit = Math.min(...c.lines.map((x) => lineFit(x.map((w) => w.t), st)));

  return (
    <div
      style={{
        position: 'absolute', left: 0, width: W, top: capTop(c, f, d.capY), opacity: exitO * pe.op,
        filter: exitBlur > 0.15 ? `blur(${exitBlur.toFixed(1)}px)` : undefined,
        transform: `translate(${fl.x.toFixed(1)}px, ${fl.y.toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg) scale(${(scIn * scDrift).toFixed(4)})`,
        transformOrigin: '50% 45%',
      }}>
      {c.lines.map((l, i) => (
        <XSLine
          key={i} t={t} dur={dur} st={st0} seed={c.f0 + i} fitOverride={fit} italic={lineItalic} preset={preset}
          gs={l.map((w) => {
            const wp = f < w.f ? 0 : Math.min(1, (f - w.f + 1) / wordFadeFrames);
            return {t: w.t, c: w.c, o: wp, b: wp > 0 && wp < 1 ? 2.2 * (1 - wp) : 0};
          })}
        />
      ))}
    </div>
  );
};

// Action / emphasis caption: supports anim: 'type' | 'pop' | 'fade' | 'poori' and exact poori text presets (`e.preset`)

```

## Appendix D — easing curves used above (pooriMath.ts)
```ts
// Exact mathematical implementations of Alight Motion easing curves, effects, and presets
// decoded from footage/deagzzz/preset_poori.xml ("IshowSpeed Edits Full Pack - By poori am").

export type PooriTextPresetId =
  | 'poori_text'
  | 'poori_text_shine'
  | 'poori_text_gold_aura'
  | 'poori_text_green_stroke'
  | 'poori_text_orange'
  | 'poori_text_wave_pink'
  | 'poori_text_rainbow'
  | 'poori_text_pink'
  | 'poori_text_fire'
  | 'poori_text_blue_pop'
  | 'poori_text_red_stroke';

export type VipfxTextPresetId =
  | 'vipfx_text'
  | 'vipfx_text_scale'
  | 'vipfx_text_popup'
  | 'vipfx_text_fade'
  | 'vipfx_text_colorchange'
  | 'vipfx_text_money'
  | 'vipfx_text_realization'
  | 'vipfx_text_texture'
  | 'vipfx_text_stroke';

export type SeTextPresetId =
  | 'se_text1'
  | 'se_text2'
  | 'se_text3'
  | 'se_text4'
  | 'se_text5';

export type TextPresetId = PooriTextPresetId | VipfxTextPresetId | SeTextPresetId;

export const clamp01 = (x: number) => (x <= 0 ? 0 : x >= 1 ? 1 : x);

// Exact cubic-bezier(x1, y1, x2, y2) solver via Newton-Raphson + bisection fallback
export const cubicBezier = (x1: number, y1: number, x2: number, y2: number) => (tRaw: number): number => {
  const t = clamp01(tRaw);
  if (t <= 0) return 0;
  if (t >= 1) return 1;
  if (x1 === 0 && y1 === 0 && x2 === 1 && y2 === 1) return t;
  const cx = 3 * x1;
  const bx = 3 * (x2 - x1) - cx;
  const ax = 1 - cx - bx;
  const cy = 3 * y1;
  const by = 3 * (y2 - y1) - cy;
  const ay = 1 - cy - by;
  const sampleX = (u: number) => ((ax * u + bx) * u + cx) * u;
  const sampleDX = (u: number) => (3 * ax * u + 2 * bx) * u + cx;
  const sampleY = (u: number) => ((ay * u + by) * u + cy) * u;

  let u = t;
  for (let i = 0; i < 8; i++) {
    const err = sampleX(u) - t;
    if (Math.abs(err) < 1e-6) return sampleY(u);
    const dx = sampleDX(u);
    if (Math.abs(dx) < 1e-6) break;
    u = clamp01(u - err / dx);
  }
  let lo = 0;
  let hi = 1;
  u = t;
  for (let i = 0; i < 16; i++) {
    const x = sampleX(u);
    if (Math.abs(x - t) < 1e-6) break;
    if (x < t) lo = u;
    else hi = u;
    u = 0.5 * (lo + hi);
  }
  return sampleY(u);
};

// Exact Alight Motion XML easing curves from preset_poori.xml:
export const EASE_SNAP_OUT = cubicBezier(0.0, 1.0, 1.0, 1.0); // slide_blur loc, oscillate3 mag, shake2 mag/angle
export const EASE_EXPOSURE_DECAY = cubicBezier(0.0, 1.0, 0.828125, 1.0); // Rectangle 2 exposure +1.01 -> 0.00
export const EASE_SHAKE_FREQ = cubicBezier(0.0, 0.8566406, 1.0, 1.0); // shake2 freq 12.39 -> 5.93
export const EASE_TEXT_ZOOM_74 = cubicBezier(0.0, 0.0, 0.74, 1.0); // L40, L41, L42, L43, L44 scale-in
export const EASE_TEXT_ZOOM_51 = cubicBezier(0.0, 0.0, 0.51, 1.0); // L46 scale-in
export const EASE_TEXT_ZOOM_16 = cubicBezier(0.0, 0.0, 0.15583333, 1.0); // L39 scale-in
export const EASE_DISPLACE = cubicBezier(0.0026518505, 0.36253676, 0.32473963, 1.0); // L39 randomdisplace
export const EASE_STRIPES = cubicBezier(0.0, 0.0, 0.49479166, 1.0); // L41 moving white shine phase
export const EASE_ECHO = cubicBezier(0.0, 0.0, 0.37270832, 1.0); // Group 1 & 2 ghost echo scale

// Alight Motion elastic(period, amp, damping, ...) — Layer 45: elastic 0.31705728 1.0 0.12849265 1.0
export const elasticEase = (tRaw: number, period = 0.31705728, damping = 0.12849265): number => {
  const t = clamp01(tRaw);
  if (t <= 0) return 0;
  if (t >= 1) return 1;
  const decay = Math.exp(-t / Math.max(0.05, damping * 1.45));
  const s = period / 4;
  return 1 - decay * Math.cos(((t - s) * 2 * Math.PI) / Math.max(0.08, period));
};

// Alight Motion cyclic(period, phase, duty) — Layers 9, 12, 24, 38 exposure flicker
export const cyclicEase = (tNorm: number, period = 0.06696429, phase = 1.0): number => {
  const p = Math.max(1e-4, period);
  const cycles = tNorm / p + phase * 0.5;
  return 0.5 * (1 - Math.cos(cycles * 2 * Math.PI));
};

export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

// Layer 42 exact 14-keyframe solidcolor rainbow cycle (t_norm, [r,g,b])
export const POORI_RAINBOW_STOPS: ReadonlyArray<[number, [number, number, number]]> = [
  [0.0000, [255, 143, 0]],
  [0.0958, [255, 74, 0]],
  [0.1494, [255, 227, 0]],
  [0.2273, [243, 0, 25]],
  [0.2841, [145, 255, 0]],
  [0.3385, [18, 0, 255]],
  [0.4205, [0, 255, 0]],
  [0.5053, [255, 0, 255]],
  [0.5828, [0, 255, 110]],
  [0.6899, [0, 255, 255]],
  [0.7987, [0, 176, 255]],
  [0.8571, [0, 255, 0]],
  [0.9334, [0, 59, 255]],
  [1.0000, [255, 0, 255]],
];

export const samplePooriRainbow = (tSec: number, cycleDur = 2.216): string => {
  const p = (((tSec / Math.max(0.2, cycleDur)) % 1) + 1) % 1;
  for (let i = 0; i < POORI_RAINBOW_STOPS.length - 1; i++) {
    const [t0, c0] = POORI_RAINBOW_STOPS[i];
    const [t1, c1] = POORI_RAINBOW_STOPS[i + 1];
    if (p >= t0 && p <= t1) {
      const k = (p - t0) / Math.max(1e-5, t1 - t0);
      const r = Math.round(lerp(c0[0], c1[0], k));
      const g = Math.round(lerp(c0[1], c1[1], k));
      const b = Math.round(lerp(c0[2], c1[2], k));
      return `#${[r, g, b].map((v) => v.toString(16).padStart(2, '0')).join('')}`;
    }
  }
  return '#ff00ff';
};

// Deep Glow (com.alightcreative.effects.deepglow2 + deepglow):
// Multi-octave stacked blurs r_k = base * 2^k * strength with exponential intensity falloff oalpha * falloff^k
export const buildDeepGlowShadows = (
  rgb: [number, number, number],
  opts: {
    strength: number;
    oalpha: number;
    deepglow2nd?: {strength: number; rrr: number};
    scale?: number;
  },
): string[] => {
  const [r, g, b] = rgb;
  const sc = opts.scale ?? 1.0;
  const str = opts.strength;
  const oa = opts.oalpha;
  const octaves = 5;
  const out: string[] = [];
  const baseRadius = Math.max(2.5, 11.5 * str * sc);
  for (let k = 0; k < octaves; k++) {
    const rad = Math.round(baseRadius * Math.pow(1.88, k));
    const a = Math.min(0.98, Math.max(0.04, 0.58 * oa * Math.pow(0.62, k)));
    out.push(`0 0 ${rad}px rgba(${r},${g},${b},${a.toFixed(3)})`);
  }
  if (opts.deepglow2nd) {
    const s2 = opts.deepglow2nd.strength;
    const rrr = opts.deepglow2nd.rrr;
    for (let k = 0; k < 3; k++) {
      const rad = Math.round(Math.max(4, 16 * s2 * sc * Math.pow(1.95 * rrr, k)));
      const a = Math.min(0.95, 0.52 * Math.pow(0.58, k));
      out.push(`0 0 ${rad}px rgba(${r},${g},${b},${a.toFixed(3)})`);
    }
  }
  return out;
};

// Double-stacked Edge Glow (com.alightcreative.effects.edgeglow x2: tight strength 0.19/0.33 + wide 0.81, spread 1.5)
export const buildEdgeGlowShadows = (
  rgb: [number, number, number],
  s1 = 0.19,
  s2 = 0.81,
  spread = 1.5,
): string[] => {
  const [r, g, b] = rgb;
  const r1 = Math.max(2, Math.round(14 * s1 * spread));
  const r2 = Math.max(6, Math.round(28 * s2 * spread));
  const r3 = Math.max(12, Math.round(52 * s2 * spread));
  return [
    `0 0 ${r1}px rgba(${r},${g},${b},${Math.min(0.98, 0.55 + s1).toFixed(3)})`,
    `0 0 ${r2}px rgba(${r},${g},${b},${Math.min(0.92, 0.35 + 0.55 * s2).toFixed(3)})`,
    `0 0 ${r3}px rgba(${r},${g},${b},${Math.min(0.68, 0.25 + 0.35 * s2).toFixed(3)})`,
  ];
};

// Exact Group 1 & Group 2 shake transform evaluation at relative time tSec (durSec = clip duration, default 1.75 s)
// Combines: oscillate3 (90°, 3.65 Hz, mag 500->0 over 0..0.2435) + shake2 (mag 70->0, freq 12.39->5.93, angle 45->1382 over 0..0.4277)
// + randomdisplace (mag 22, evo 2.27->10.75) + swing2 (3.5 Hz, ±0.5° after 0.2435)
export const evalPooriShake = (
  tSec: number,
  durSec = 1.75,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; blurTune: number} => {
  const tn = clamp01(tSec / Math.max(0.25, durSec));
  // 1. oscillate3 (vertical bounce: angle=90°, freq=3.65 Hz, phase=1.0, mag: 500 -> 0 from t=0.0063..0.2435)
  const oscP = clamp01((tn - 0.006324) / (0.243478 - 0.006324));
  const oscMag = 500 * (1 - EASE_SNAP_OUT(oscP)) * intensity * 0.28; // normalized to 1080p vertical travel (~140 px peak)
  const oscY = oscMag * Math.sin(2 * Math.PI * 3.65 * tSec + 1.0 * Math.PI);

  // 2. shake2 (t=0..0.4277): mag 70->0 (SNAP_OUT), freq 12.39->5.93 (SHAKE_FREQ), angle 45°->1382° (SNAP_OUT)
  const shP = clamp01(tn / 0.427668);
  const shMag = 70 * (1 - EASE_SNAP_OUT(shP)) * intensity;
  const shFreq = lerp(12.389999, 5.93, EASE_SHAKE_FREQ(shP));
  const shAngDeg = lerp(45, 1382, EASE_SNAP_OUT(shP));
  const shAng = (shAngDeg * Math.PI) / 180;
  const shWave = Math.sin(2 * Math.PI * shFreq * tSec + seed * 1.7) * 0.72 + Math.cos(2 * Math.PI * shFreq * 1.37 * tSec + seed) * 0.28;
  const shX = shMag * Math.cos(shAng) * shWave;
  const shY = shMag * Math.sin(shAng) * shWave;

  // 3. randomdisplace (mag=22, evolution 2.27->10.75 over t=0.1115..0.9945, scatter=2.0)
  const rdP = clamp01((tn - 0.111462) / (0.994466 - 0.111462));
  const evo = lerp(2.27, 10.75, rdP);
  const rdAmp = 10.0 * intensity; // subtle organic jitter matching 22/2.2 scatter
  const rdX = rdAmp * (0.6 * Math.sin(evo * 3.1 + seed) + 0.4 * Math.cos(evo * 5.7 + seed * 2.1));
  const rdY = rdAmp * (0.6 * Math.cos(evo * 2.9 + seed * 1.3) + 0.4 * Math.sin(evo * 6.3 + seed));

  // 4. swing2 (freq=3.5 Hz, amplitude ramps 0 -> ±0.50° over t=0.2435..0.4277)
  const swP = clamp01((tn - 0.243478) / (0.427668 - 0.243478));
  const rot = 0.5 * swP * intensity * Math.sin(2 * Math.PI * 3.5 * tSec);

  // 5. motionblur4 tune: 1.30 -> 0.00 over 0.2435..0.4277 (and peak during initial bounce)
  const mbP = clamp01((tn - 0.243478) / (0.427668 - 0.243478));
  const blurTune = tn < 0.243478 ? 1.3 * intensity : lerp(1.3, 0, mbP) * intensity;

  // Subtle impact zoom punch synced with bounce
  const scale = 1 + 0.06 * (1 - EASE_SNAP_OUT(shP)) * intensity;

  return {x: shX + rdX, y: oscY + shY + rdY, rot, scale, blurTune};
};

// Exact Rectangle 2 slide-in + 6x motionblur4 + exposure (+1.01 -> 0.00) evaluation
// XML: dur=0.432s, loc: (533.5, -101.51) -> (540, 650) [dy=+751.5px, dx=+6.5px] ease cubicBezier(0,1,1,1)
// exposure: t=0.0254 (+1.01) -> t=1.0000 (0.00) ease cubicBezier(0,1,0.828125,1)
// motionblur4: 2x static tune=1.0 + 2x animated tune=4.0->0.0
export const evalPooriSlideBlur = (
  tSec: number,
  durSec = 0.432,
  dir: 'down' | 'up' | 'left' | 'right' = 'down',
  intensity = 1.0,
): {dx: number; dy: number; exposureEv: number; shutterTune: number} => {
  const p = clamp01(tSec / Math.max(0.08, durSec));
  const k = EASE_SNAP_OUT(p);
  const travel = 751.5 * (1 - k) * intensity;
  let dx = 0;
  let dy = 0;
  if (dir === 'down') {
    dx = -6.5 * (1 - k) * intensity;
    dy = -travel; // starts above (-101.5) and slams down to 650
  } else if (dir === 'up') {
    dx = 6.5 * (1 - k) * intensity;
    dy = travel;
  } else if (dir === 'left') {
    dx = travel;
  } else {
    dx = -travel;
  }
  const expP = clamp01((p - 0.0254) / (1.0 - 0.0254));
  const exposureEv = 1.01 * (1 - EASE_EXPOSURE_DECAY(expP)) * intensity;
  const shutterTune = (1.0 + 3.0 * (1 - p)) * intensity;
  return {dx, dy, exposureEv, shutterTune};
};

// =============================================================================
// vipfx IshowSpeed Editing Pack exact curves & shake evaluators
// (Texts, CC + SHAKE #1, CC + SHAKE #2 by @vipfxofficial)
// =============================================================================
export const EASE_VIPFX_SCALE_UP = cubicBezier(0.0, 0.0, 0.24218747, 1.0); // Texts L1 scale-up
export const EASE_VIPFX_SCALE_DOWN = cubicBezier(0.7760417, 0.0, 1.0, 1.0); // Texts L1 scale-down
export const EASE_VIPFX_FADE_TT = cubicBezier(0.0, 0.0, 0.796875, 1.0); // Texts L2 texttransform
export const EASE_VIPFX_COLOR_SCALE = cubicBezier(0.0, 0.0, 0.44641986, 1.0); // Texts L3 scale
export const EASE_VIPFX_SHAKE_DECAY = cubicBezier(0.0, 0.0, 0.0, 1.0); // CC+SHAKE #1 & #2 fast snap-out
export const EASE_VIPFX_DBLUR = cubicBezier(0.0, 1.0, 0.58489096, 1.0); // CC+SHAKE #1 13x horiz dblur
export const EASE_VIPFX_EXP2 = cubicBezier(0.0, 0.49329162, 0.47041, 1.0); // CC+SHAKE #2 exposure
export const EASE_VIPFX_DBLUR2 = cubicBezier(0.0, 0.49880213, 0.4831371, 1.0); // CC+SHAKE #2 vert dblur
export const EASE_VIPFX_CIRCLE = cubicBezier(0.42, 0.0, 0.58, 1.0); // Texts L8 Circle Effect rotation

// Texts L3 exact 9-keyframe solidcolor neon spectrum cycle
export const VIPFX_RAINBOW_STOPS: ReadonlyArray<[number, [number, number, number]]> = [
  [0.0000, [255, 143, 0]],
  [0.0958, [255, 74, 0]],
  [0.1494, [255, 227, 0]],
  [0.2841, [145, 255, 0]],
  [0.4205, [0, 255, 0]],
  [0.5828, [0, 255, 110]],
  [0.6899, [0, 255, 255]],
  [0.7987, [0, 176, 255]],
  [0.9334, [0, 59, 255]],
  [1.0000, [255, 143, 0]],
];

export const sampleVipfxRainbow = (tSec: number, cycleDur = 1.349): string => {
  const p = (((tSec / Math.max(0.2, cycleDur)) % 1) + 1) % 1;
  for (let i = 0; i < VIPFX_RAINBOW_STOPS.length - 1; i++) {
    const [t0, c0] = VIPFX_RAINBOW_STOPS[i];
    const [t1, c1] = VIPFX_RAINBOW_STOPS[i + 1];
    if (p >= t0 && p <= t1) {
      const k = (p - t0) / Math.max(1e-5, t1 - t0);
      const r = Math.round(lerp(c0[0], c1[0], k));
      const g = Math.round(lerp(c0[1], c1[1], k));
      const b = Math.round(lerp(c0[2], c1[2], k));
      return `#${[r, g, b].map((v) => v.toString(16).padStart(2, '0')).join('')}`;
    }
  }
  return '#ff8f00';
};

// Exact CC + SHAKE #1 evaluator (Group 1 + L15-L18, 2.016s):
//   oscillate3(0° horiz, 2.94 Hz, phase=0.28, mag 455->0 over 0.317s)
//   + oscillate3(45° diag, 9.32 Hz, mag 25->0 over 0.387s)
//   + transform.scale(1.38->1.00 over 0.629s)
//   + exposure(+2.0->0 over 0.238s & L15 4x +0.64->0 over 0.266s)
//   + 13x dblur(180° horiz, 0.30->0 over 0.333s) + gaussianblur(0.54->0)
//   + randomdisplace(mag=8, evo 0->10.26) + swing2(6.58 Hz, ±0.30°)
export const evalVipfxShake1 = (
  tSec: number,
  durSec = 2.016,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; exposureEv: number; blurPx: number; shutterTune: number} => {
  const pOsc1 = clamp01(tSec / 0.317);
  const mag1 = 455 * (1 - EASE_VIPFX_SHAKE_DECAY(pOsc1)) * 0.26 * intensity;
  const x1 = mag1 * Math.sin(2 * Math.PI * 2.94 * tSec + 0.28 * Math.PI);

  const pOsc2 = clamp01(tSec / 0.387);
  const mag2 = 25 * (1 - EASE_VIPFX_SHAKE_DECAY(pOsc2)) * intensity;
  const diag = mag2 * Math.sin(2 * Math.PI * 9.32 * tSec + 0.28 * Math.PI + seed);
  const x2 = diag * Math.SQRT1_2;
  const y2 = diag * Math.SQRT1_2;

  const pSc = clamp01(tSec / 0.629);
  const scale = 1 + 0.38 * (1 - EASE_VIPFX_SHAKE_DECAY(pSc)) * intensity;

  const pExp = clamp01(tSec / 0.266);
  const exposureEv = 1.15 * (1 - EASE_SNAP_OUT(pExp)) * intensity;

  const pBlur = clamp01(tSec / 0.333);
  const blurPx = (14.0 * (1 - EASE_VIPFX_DBLUR(pBlur)) + 6.0 * (1 - EASE_VIPFX_SHAKE_DECAY(clamp01(tSec / 0.238)))) * intensity;

  // Continuous subtle randomdisplace(8) + swing2(6.58 Hz, ±0.30°)
  const evo = lerp(0, 10.26, clamp01(tSec / Math.max(0.3, durSec)));
  const rdx = 4.0 * intensity * Math.sin(evo * 3.7 + seed);
  const rdy = 4.0 * intensity * Math.cos(evo * 4.3 + seed * 1.3);
  const rot = 0.30 * intensity * Math.sin(2 * Math.PI * 6.58 * tSec);
  const shutterTune = Math.max(0.15, (1 - pBlur) * 1.6) * intensity;

  return {x: x1 + x2 + rdx, y: y2 + rdy, rot, scale, exposureEv, blurPx, shutterTune};
};

// Exact CC + SHAKE #2 evaluator (Group 1 + Null 1, 2.016s):
//   randomdisplace(mag 280->0 over 0.428s, evo 10.44->0)
//   + exposure(+1.0->0 via EASE_VIPFX_EXP2)
//   + dblur(90° vert, 0.16->0 over 0.428s via EASE_VIPFX_DBLUR2) + gaussianblur(0.05->0)
//   + Null 1 parent: randomdisplace(15, scatter=0.5) + swing2(1.70 Hz, ±0.50°)
export const evalVipfxShake2 = (
  tSec: number,
  durSec = 2.016,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; exposureEv: number; blurPx: number; shutterTune: number} => {
  const pDisp = clamp01(tSec / 0.428);
  const mag = 280 * (1 - EASE_VIPFX_SHAKE_DECAY(pDisp)) * 0.24 * intensity;
  const evo = 10.44 * (1 - pDisp);
  const dx = mag * Math.sin(evo * 2.9 + seed * 1.7);
  const dy = mag * Math.cos(evo * 3.3 + seed * 2.3);

  const pExp = clamp01(tSec / Math.max(0.35, durSec * 0.55));
  const exposureEv = 0.90 * (1 - EASE_VIPFX_EXP2(pExp)) * intensity;

  const pBlur = clamp01(tSec / 0.428);
  const blurPx = 10.5 * (1 - EASE_VIPFX_DBLUR2(pBlur)) * intensity;

  // Null 1 parent smooth handheld drift (mag=15, swing 1.70 Hz ±0.50°)
  const nEvo = tSec * 2.6;
  const nx = 6.5 * intensity * Math.sin(nEvo * 1.7 + seed);
  const ny = 6.5 * intensity * Math.cos(nEvo * 1.3 + seed * 1.9);
  const rot = 0.50 * intensity * Math.sin(2 * Math.PI * 1.70 * tSec);
  const scale = 1 + 0.10 * (1 - EASE_VIPFX_SHAKE_DECAY(pDisp)) * intensity;
  const shutterTune = Math.max(0.15, (1 - pDisp) * 1.2) * intensity;

  return {x: dx + nx, y: dy + ny, rot, scale, exposureEv, blurPx, shutterTune};
};

// =============================================================================
// Speed Edits Pack (footage/packs/speededits/{cc,shakes,text_anim}.xml)
// Exact flicker2 (black flashing), 6-layer deepglow2, and Shakes 1/2/3
// =============================================================================
export const EASE_SE_SHAKE1_SWING = cubicBezier(0.0, 1.0, 0.008571404, 1.0);
export const EASE_SE_SHAKE1_OSC = cubicBezier(0.0, 1.0, 0.0042016828, 1.0);
export const EASE_SE_SHAKE2_EXP = cubicBezier(0.0, 1.0, 0.58, 1.0);
export const EASE_SE_SHAKE2_DBLUR = cubicBezier(0.0, 1.0, 0.28475708, 1.0);
export const EASE_SE_SHAKE3_DISP = cubicBezier(0.0, 0.86151624, 0.10406609, 1.0);
export const EASE_SE_SHAKE3_EXP = cubicBezier(0.0, 0.51459885, 0.61901027, 1.0);
export const EASE_SE_SHAKE3_MB = cubicBezier(0.0, 0.7292172, 0.13057351, 1.0);

// Alight Motion `flicker2` (cc.xml CC1 Rectangle 5: #000000, freq=4.37 Hz, mag=0.75, basis=0):
// Returns [0..1] instantaneous black-flash dip envelope matching Limes's ~4.4-5 Hz 2-3 frame dark pulses.
export const evalSeFlicker = (
  tSec: number,
  freq = 4.37,
  mag = 0.75,
  seed = 0,
): number => {
  const w = 2 * Math.PI * freq * tSec + seed * 3.17;
  // Asymmetric pulse-like smooth noise (basis=0) so frame stays bright most of the cycle then dips briskly for 2-3 frames
  const raw =
    0.58 * Math.sin(w) +
    0.27 * Math.sin(w * 1.63 + 1.1 + seed) +
    0.15 * Math.cos(w * 2.41 + 2.3);
  const norm = clamp01(0.5 - 0.5 * raw); // 0 = bright, 1 = dark dip
  // Sharpen dips slightly so troughs match measured Limes 2-3 frame dark flashes
  const shaped = Math.pow(norm, 1.75);
  return clamp01(shaped * mag);
};

// Exact 6-layer deepglow2 stack from text_anim.xml (strength: 0.06, 0.425, 0.53, 1.00, 1.49, 1.55)
export const buildSeDeepGlowShadows = (
  rgb: [number, number, number],
  opts: {boost?: number; isWhite?: boolean} = {},
): string[] => {
  const [r, g, b] = rgb;
  const sc = opts.isWhite ? 0.52 : 1.0;
  const boost = opts.boost ?? 1.0;
  const layers: ReadonlyArray<[number, number]> = [
    [3, 0.36],
    [10, 0.40],
    [16, 0.44],
    [28, 0.48],
    [44, 0.24],
    [60, 0.32],
  ];
  return layers.map(([rad, a]) => {
    const rr = Math.max(2, Math.round(rad * (0.85 + 0.15 * boost)));
    const aa = Math.min(0.95, a * sc * boost);
    return `0 0 ${rr}px rgba(${r},${g},${b},${aa.toFixed(3)})`;
  });
};

// Speed Edits Shake 1 (shakes.xml L0, heavy slam impact: swing2 ±17°, oscillate3 0°/90°, exposure +0.90, pinchbulge2 zoom)
export const evalSeShake1 = (
  tSec: number,
  durSec = 0.65,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; exposureEv: number; blurPx: number; shutterTune: number; flicker: number} => {
  const p = clamp01(tSec / Math.max(0.25, durSec));
  const decSwing = 1 - EASE_SE_SHAKE1_SWING(clamp01(p * 1.15));
  const decOsc = 1 - EASE_SE_SHAKE1_OSC(clamp01(p * 1.35));
  const rotFreq = lerp(8.88, 1.8, p);
  const rot = 17.0 * decSwing * 0.42 * intensity * Math.sin(2 * Math.PI * rotFreq * tSec + seed);
  const x = (400 * decOsc * 0.18 * Math.sin(2 * Math.PI * lerp(8.0, 2.0, p) * tSec)
    + 50 * (1 - p) * 0.35 * Math.sin(tSec * 29 + seed * 1.7)) * intensity;
  const y = (230 * decOsc * 0.18 * Math.sin(2 * Math.PI * lerp(6.0, 2.0, p) * tSec + 0.8)
    + 100 * (1 - p) * 0.22 * Math.cos(tSec * 24 + seed)) * intensity;
  // pinchbulge2 (1.0 -> 0) + exposure (+0.90 EV -> 0)
  const scale = 1 + 0.16 * (1 - EASE_SE_SHAKE1_SWING(p)) * intensity;
  const exposureEv = 0.90 * (1 - EASE_SE_SHAKE1_SWING(p)) * intensity;
  const blurPx = 10.0 * (1 - EASE_SE_SHAKE1_OSC(p)) * intensity;
  const shutterTune = (0.30 + 1.0 * (1 - p)) * intensity;
  return {x, y, rot, scale, exposureEv, blurPx, shutterTune, flicker: 0};
};

// Speed Edits Shake 2 (shakes.xml L2, high-energy vertical bounce + 2x dblur 90° + exposure +2.0 EV + flicker2 7Hz)
export const evalSeShake2 = (
  tSec: number,
  durSec = 0.55,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; exposureEv: number; blurPx: number; shutterTune: number; flicker: number} => {
  const p = clamp01(tSec / Math.max(0.22, durSec));
  const decFast = 1 - EASE_SNAP_OUT(clamp01(p * 1.55));
  const decBlur = 1 - EASE_SE_SHAKE2_DBLUR(p);
  const y = (505 * decFast * 0.16 * Math.sin(2 * Math.PI * 2.67 * tSec + Math.PI)
    + 250 * (1 - p) * 0.14 * Math.sin(2 * Math.PI * 3.79 * tSec)) * intensity;
  const x = (499 * decFast * 0.10 * Math.sin(2 * Math.PI * 10.0 * tSec + seed)
    + 85 * (1 - p) * 0.20 * Math.cos(tSec * 31 + seed)) * intensity;
  const rot = 0.40 * intensity * Math.sin(2 * Math.PI * 1.0 * tSec);
  const scale = 1 + 0.12 * decFast * intensity;
  const exposureEv = 1.45 * (1 - EASE_SE_SHAKE2_EXP(clamp01(p * 1.35))) * intensity;
  const blurPx = 15.0 * decBlur * intensity;
  const shutterTune = 0.60 * (1 - p * 0.6) * intensity;
  const flicker = evalSeFlicker(tSec, 7.0, 0.15, seed) * intensity;
  return {x, y, rot, scale, exposureEv, blurPx, shutterTune, flicker};
};

// Speed Edits Shake 3 (shakes.xml L4, fast clean cut-in impact: 2x randomdisplace 350->0, shake2 90° 200->0, exposure +0.65)
export const evalSeShake3 = (
  tSec: number,
  durSec = 0.44,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; exposureEv: number; blurPx: number; shutterTune: number; flicker: number} => {
  const p = clamp01(tSec / Math.max(0.18, durSec));
  const decDisp = 1 - EASE_SE_SHAKE3_DISP(p);
  const evo = 10.0 * decDisp;
  const x = (350 * decDisp * 0.12 * Math.sin(evo * 2.7 + seed * 1.3)) * intensity;
  const y = (350 * decDisp * 0.14 * Math.cos(evo * 2.3 + seed)
    + 200 * decDisp * 0.14 * Math.sin(2 * Math.PI * lerp(10.0, 2.0, p) * tSec)) * intensity;
  const rot = 0.35 * decDisp * intensity * Math.sin(tSec * 22 + seed);
  const scale = 1 + 0.10 * decDisp * intensity;
  const exposureEv = 0.65 * (1 - EASE_SE_SHAKE3_EXP(p)) * intensity;
  const blurPx = 7.5 * (1 - EASE_SNAP_OUT(p)) * intensity;
  const shutterTune = 2.8 * (1 - EASE_SE_SHAKE3_MB(p)) * intensity;
  return {x, y, rot, scale, exposureEv, blurPx, shutterTune, flicker: 0};
};

```
