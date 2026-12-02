\version "2.24.0"

% ==================================================================
% KAGAMI KETTOU -- the mirrored duel that ends in a draw
% Full score, engraved from the package's event data
% (build_kagami_ketto.py: build_instrument_events,
% vocal_events, kit_steps) -- the same data sheet.abc
% was written from and the renders strike.
% Flagpole of Claim and Coinage: Johnathan 'Qasparr'
% Monroe, ARR, All Rights Reserved, Without Prejudice.
% All Rights Reserved without Prejudice.
% Under the Authority of the Living Man, standing in
% his Reservation.
% Font seat (founder's instruction 2026-12-01 18:49
% EST): all TEXT on this sheet is set in Lex
% Stellarrvm ABC. The MUSIC glyphs remain LilyPond's
% Emmentaler: a music font cannot be swapped for a
% text face, and that limitation is printed here and
% in the tagline rather than silently defaulting.
% ==================================================================

\header {
  title = "KAGAMI KETTOU"
  subtitle = "The mirrored duel that ends in a draw -- Mugetsu-Gumi"
  composer = "Johnathan 'Qasparr' Monroe"
  tagline = "Engraved from the package's event data (the ABC of record's own source) - sheet music ships with all tracks - Text set in Lex Stellarrvm ABC; notation glyphs remain LilyPond Emmentaler (music font not swappable for a text face)"
}

#(set-global-staff-size 13)
\paper {
  #(set-paper-size "letter")
  #(define fonts (set-global-fonts
    #:roman "Lex Stellarrvm ABC"
    #:sans "Lex Stellarrvm ABC"
    #:typewriter "Lex Stellarrvm ABC"
    #:factor (/ staff-height pt 20)))
}

vlnMusic = { \clef treble \time 13/8 \tempo 4 = 144
    \mark \markup { \bold "Capriccio I -- the arena opens" } f8 ges''8 ges''8 ees''8 f8 ges''8 ges''8 ees''8 f8 ges''8 ges''8 ees''8 f8 |
    ges''8 ges''8 ees''8 b''8*4 ees''8 ges''8 ges''8 f8 ees''8 ges''8 |
    ges''8 f8*2 ees''8 ges''8 ges''8 f8 ees''8 ges''8 ges''8 f8*2 ees''8 |
    ges''8 ges''8 f8 ees''8 ges''8 ges''8 f8*2 ees''8 ges''8 ges''8 f8 ees''8 |
    ges''8 ges''8 f8*2 ees''8 ges''8 ges''8 f8 ees''8 ges''8 ges''8 f8*2 |
    ees'''8 ges'''8 ges'''8 f8 ees'''8 ges'''8 ges'''8 f8*2 ees'''8 ges'''8 ges'''8 f8 |
    ees'''8 ges'''8 ges'''8 f8*2 ees'''8 ges'''8 ges'''8 f8 ees'''8 ges'''8 ges'''8 f8~ |
    f8 ees'''8 ges'''8 ges'''8 f8 ees'''8 ges'''8 ges'''8 f8 ees'''8 ges'''8 ges'''8 f8 |
    \mark \markup { \bold "KUROGANE -- Verse A, bars 9-24" } r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    \mark \markup { \bold "THE MIRROR -- Verse B, bars 25-40" } r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    \mark \markup { \bold "SHION -- capriccio seat, bars 41-48" } r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    \mark \markup { \bold "Capriccio II -- retrograde, bars 49-56" } f8 ges'''8 ges'''8 ees'''8 f8 ges'''8 ges'''8 ees'''8 f8 ges'''8 ges'''8 ees'''8 f8~ |
    f8 ges'''8 ges'''8 ees'''8 f8 ges'''8 ges'''8 ees'''8 f8*2 ges'''8 ges'''8 ees'''8 |
    f8 ges'''8 ges'''8 ees'''8 f8*2 ges'''8 ges'''8 ees'''8 f8 ges'''8 ges'''8 ees'''8 |
    f8*2 ges''8 ges''8 ees''8 f8 ges''8 ges''8 ees''8 f8*2 ges''8 ges''8 |
    ees''8 f8 ges''8 ges''8 ees''8 f8*2 ges''8 ges''8 ees''8 f8 ges''8 ges''8 |
    ees''8 f8*2 ges''8 ges''8 ees''8 f8 ges''8 ges''8 ees''8 f8*2 ges''8 |
    ges''8 ees''8 f8 ges''8 ges''8 ees''8 b''8*4 ees''8 ges''8 ges''8 |
    f8 ees''8 ges''8 ges''8 f8 ees''8 ges''8 ges''8 f8 ees''8 ges''8 ges''8 f8 |
    \mark \markup { \bold "Instrumental duel, bars 57-72" } f'8*3 aes'8*3 c''8*3 aes'8*4 |
    r8*13 |
    f'8*3 aes'8*3 c''8*3 aes'8*4 |
    r8*13 |
    f'8*3 aes'8*3 c''8*3 aes'8*4 |
    r8*13 |
    f'8*3 aes'8*3 c''8*3 aes'8*4 |
    r8*13 |
    c''8*13 |
    c''8*13 |
    ees''8*13 |
    ees''8*13 |
    c''8*13 |
    c''8*13 |
    ees''8*13 |
    ees''8*13 |
    \mark \markup { \bold "Full-ensemble reprise, bars 73-88" } f'8*13~ |
    f'8*13~ |
    f'8*13~ |
    f'8*13 |
    aes'8*13~ |
    aes'8*13~ |
    aes'8*13~ |
    aes'8*13 |
    c''8*13~ |
    c''8*13~ |
    c''8*13~ |
    c''8*13 |
    aes'8*13~ |
    aes'8*13~ |
    aes'8*13~ |
    aes'8*13 |
    \mark \markup { \bold "Stalemate close, bars 89-93" } c''8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    f'8*13 |
  }

rhMusic = { \clef treble \time 13/8 \tempo 4 = 144
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    r8*13 |
    aes8*3 c'8*3 aes8*3 f8*4 |
    r8*13 |
    aes8*3 c'8*3 aes8*3 f8*4 |
    r8*13 |
    aes8*3 c'8*3 aes8*3 f8*4 |
    r8*13 |
    aes8*3 c'8*3 aes8*3 f8*4 |
    r8*13 |
    aes8*3 c'8*3 aes8*3 f8*4 |
    r8*13 |
    aes8*3 c'8*3 aes8*3 f8*4 |
    r8*13 |
    aes8*3 c'8*3 aes8*3 f8*4 |
    r8*13 |
    aes8*3 c'8*3 aes8*3 f8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
    f8*3 aes8*3 c'8*3 aes8*4 |
  }

lhMusic = { \clef bass \time 13/8 \tempo 4 = 144
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    des,8*6 aes,8*7 |
    aes,8*6 ees8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    des,8*6 aes,8*7 |
    aes,8*6 ees8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    des,8*6 aes,8*7 |
    aes,8*6 ees8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    des,8*6 aes,8*7 |
    aes,8*6 ees8*7 |
    ees,8*6 bes,8*7 |
    ees,8*6 bes,8*7 |
    aes,8*6 ees8*7 |
    des,8*6 aes,8*7 |
    f,8*6 c8*7 |
    ees,8*6 bes,8*7 |
    aes,8*6 ees8*7 |
    des,8*6 aes,8*7 |
    f,8*6 c8*7 |
    ees,8*6 bes,8*7 |
    aes,8*6 ees8*7 |
    des,8*6 aes,8*7 |
    f,8*6 c8*7 |
    ees,8*6 bes,8*7 |
    aes,8*6 ees8*7 |
    des,8*6 aes,8*7 |
    f,8*6 c8*7 |
    f,8*13 |
    f,8*13 |
    f,8*13 |
    f,8*13 |
    f,8*13 |
    f,8*13 |
    f,8*13 |
    f,8*13 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    f,8*6 c8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    des,8*6 aes,8*7 |
    aes,8*6 ees8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    des,8*6 aes,8*7 |
    aes,8*6 ees8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    des,8*6 aes,8*7 |
    aes,8*6 ees8*7 |
    ees,8*6 bes,8*7 |
    f,8*6 c8*7 |
    des,8*6 aes,8*7 |
    aes,8*6 ees8*7 |
    ees,8*6 bes,8*7 |
    f,8*13 |
    f,8*13 |
    f,8*13 |
    f,8*13 |
    f,8*13 |
  }

bassMusic = { \clef bass \time 13/8 \tempo 4 = 144
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    des,,8*6 des,,8*7 |
    aes,,8*6 aes,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    des,,8*6 des,,8*7 |
    aes,,8*6 aes,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    des,,8*6 des,,8*7 |
    aes,,8*6 aes,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    des,,8*6 des,,8*7 |
    aes,,8*6 aes,,8*7 |
    ees,,8*6 ees,,8*7 |
    ees,,8*6 ees,,8*7 |
    aes,,8*6 aes,,8*7 |
    des,,8*6 des,,8*7 |
    f,,8*6 f,,8*7 |
    ees,,8*6 ees,,8*7 |
    aes,,8*6 aes,,8*7 |
    des,,8*6 des,,8*7 |
    f,,8*6 f,,8*7 |
    ees,,8*6 ees,,8*7 |
    aes,,8*6 aes,,8*7 |
    des,,8*6 des,,8*7 |
    f,,8*6 f,,8*7 |
    ees,,8*6 ees,,8*7 |
    aes,,8*6 aes,,8*7 |
    des,,8*6 des,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*13 |
    f,,8*13 |
    f,,8*13 |
    f,,8*13 |
    f,,8*13 |
    f,,8*13 |
    f,,8*13 |
    f,,8*13 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    f,,8*6 f,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    des,,8*6 des,,8*7 |
    aes,,8*6 aes,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    des,,8*6 des,,8*7 |
    aes,,8*6 aes,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    des,,8*6 des,,8*7 |
    aes,,8*6 aes,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*6 f,,8*7 |
    des,,8*6 des,,8*7 |
    aes,,8*6 aes,,8*7 |
    ees,,8*6 ees,,8*7 |
    f,,8*13 |
    f,,8*13 |
    f,,8*13 |
    f,,8*13 |
    f,,8*13 |
  }

kurMusic = { \clef treble \time 13/8 \tempo 4 = 144
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    aes8*2 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 c'8 f8 |
    aes8*2 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 c'8 f8 |
    aes8*2 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 c'8 f8 |
    aes8 f8*1/2 f8*1/2 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 c'8 f8 |
    aes8 f8*1/2 f8*1/2 f8 aes8 f8*1/2 f8*1/2 f8 aes8 f8 f8 f8 aes8 c'8 f8 |
    aes8*2 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 c'8 f8 |
    aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 c'8 f8 |
    aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 c'8 f8 |
    aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 c'8 f8 |
    aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 c'8 f8 |
    aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 c'8 f8 |
    aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 c'8 f8 |
    aes8*2 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 c'8 f8 |
    aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 c'8 f8 |
    aes8 f8*1/2 f8*1/2 f8 aes8 f8*1/2 f8*1/2 f8 aes8 f8 f8 f8 aes8 c'8 f8 |
    aes8 f8*1/2 f8*1/2 f8 aes8 f8*1/2 f8*1/2 f8 aes8 f8 f8 f8 aes8 c'8 f8 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    aes8*4 f8*3 f8 f8 aes8 f8 f8 f8~ |
    f8*2 aes8 f8 f8 f8 c'8*3 f8*4 |
    r8*13 |
    aes8*2 f8*3/2 f8*1/2 f8*1/2 aes8*1/2 f8*1/2 f8*1/2 f8*3/2 aes8*1/2 f8*1/2 f8*1/2 f8*1/2 c'8*3/2 f8*2 |
    aes8 f8*1/2 f8*1/2 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 c'8 f8 |
  }

mirMusic = { \clef treble \time 13/8 \tempo 4 = 144
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    f8 c'8 aes8 f8 f8 f8 aes8 f8 f8*1/2 f8*1/2 aes8 f8 f8*1/2 f8*1/2 aes8 |
    f8 c'8 aes8 f8 f8 f8 aes8 f8 f8*1/2 f8*1/2 aes8 f8 f8*1/2 f8*1/2 aes8 |
    f8 c'8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 |
    f8 c'8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8*2 |
    f8 c'8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 |
    f8 c'8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 |
    f8 c'8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 |
    f8 c'8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 |
    f8 c'8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 |
    f8 c'8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8 |
    f8 c'8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8*2 |
    f8 c'8 aes8 f8 f8 f8 aes8 f8 f8*1/2 f8*1/2 aes8 f8 f8*1/2 f8*1/2 aes8 |
    f8 c'8 f8 f8 f8 aes8 f8 f8 f8 aes8 f8 f8*1/2 f8*1/2 aes8 |
    f8 c'8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8*2 |
    f8 c'8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8*2 |
    f8 c'8 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 aes8*2 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    r8*13 |
    aes8*4 f8*3 f8 f8 aes8 f8 f8 f8~ |
    f8*2 aes8 f8 f8 f8 c'8*3 f8*4 |
    r8*13 |
    r8*13 |
    aes8 f8*1/2 f8*1/2 f8 aes8 f8 f8 f8 aes8 f8 f8 f8 c'8 f8 |
  }

shiMusic = { \clef treble \time 13/8 \tempo 4 = 144
    <<
    { \voiceOne 
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      f'8 aes'8*1/2 bes'8*1/2 c''8 bes'8 aes'8 f'8 aes'8 c''8 ees''8 c''8 f'8*3 |
      aes'8 bes'8*1/2 c''8*1/2 bes'8 aes'8 f'8*1/2 aes'8*1/2 c''8*2 ees''8 c''8*1/2 aes'8*1/2 bes'8 aes'8 f'8 f'8 |
      bes'8*2 c''8*1/2 bes'8*1/2 aes'8 f'8 aes'8 c''8*2 ees''8*2 c''8 aes'8*1/2 bes'8*1/2 aes'8~ |
      aes'8 bes'8*1/2 aes'8*1/2 f'8 aes'8 c''8 ees''8*2 c''8 aes'8*2 bes'8*2 aes'8 |
      f'8*2 aes'8 bes'8 aes'8*2 f'8 aes'8 c''8 ees''8*1/2 c''8*1/2 aes'8 f'8*2 |
      aes'8 bes'8*1/2 c''8*1/2 bes'8 aes'8 f'8 aes'8 c''8 ees''8 c''8 aes'8 f'8*3 |
      bes'8 c''8*2 bes'8 aes'8 f'8 aes'8*1/2 c''8*1/2 ees''8 c''8 aes'8*1/2 bes'8*1/2 aes'8 f'8*2 |
      c''8*2 bes'8 aes'8*2 f'8 aes'8 c''8*1/2 ees''8*1/2 c''8*2 aes'8 bes'8*1/2 aes'8*1/2 f'8 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      aes'8 f'8*1/2 f'8*1/2 f'8 aes'8 f'8*1/2 f'8*1/2 f'8 aes'8 f'8*1/2 f'8*1/2 f'8 c''8 f'8*3 |
      aes'8*2 f'8*3/2 f'8*1/2 f'8*1/2 aes'8*1/2 f'8*1/2 f'8*1/2 f'8*3/2 aes'8*1/2 f'8*1/2 f'8*1/2 f'8*1/2 c''8*3/2 f'8*2 |
      aes'8 f'8*1/2 f'8*1/2 f'8 aes'8 f'8 f'8 f'8 aes'8 f'8 f'8 f'8 c''8 f'8 |
    }
    \\ { \voiceTwo 
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      c''8 r8*12 |
      f'8 aes'8*1/2 bes'8*1/2 c''8 r8*10 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
      r8*13 |
    }
    >>
  }

kitMusic = \drummode { \time 13/8
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 hh8 r8 hh8 bd8 hh8 r8 hh8 r8 hh8 r8 |
    bd8 hh8 r8 hh8 r8 hh8 bd8 hh8 r8 hh8 r8 hh8 r8 |
    bd8 hh8 r8 hh8 r8 hh8 bd8 hh8 r8 hh8 r8 hh8 r8 |
    bd8 hh8 r8 hh8 r8 hh8 bd8 hh8 r8 hh8 r8 hh8 r8 |
    bd8 hh8 r8 hh8 r8 hh8 bd8 hh8 r8 hh8 r8 hh8 r8 |
    bd8 hh8 r8 hh8 r8 hh8 bd8 hh8 r8 hh8 r8 hh8 r8 |
    bd8 hh8 r8 hh8 r8 hh8 bd8 hh8 r8 hh8 r8 hh8 r8 |
    bd8 hh8 r8 hh8 r8 hh8 bd8 hh8 r8 hh8 r8 hh8 r8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 hh8 r8 <bd hh>8 sn8 hh8 bd8 hh8 r8 hh8 bd8 <sn hh>8 hho8 |
    bd8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 |
    bd8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 |
    bd8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 |
    bd8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 r8 |
    bd8 r8 r8 r8 sn8 r8 r8 r8 r8 r8 r8 sn8 r8 |
  }

\score {
  <<
    \new Staff \with { instrumentName = "Violin" } \vlnMusic
    \new PianoStaff \with { instrumentName = "Grand Piano" } <<
      \new Staff \rhMusic
      \new Staff \lhMusic
    >>
    \new Staff \with { instrumentName = "Super 808 Bass" } \bassMusic
    \new DrumStaff \with { instrumentName = "808 Kit" } \kitMusic
    \new Staff \with { instrumentName = "KUROGANE" } \kurMusic
    \new Staff \with { instrumentName = "THE MIRROR" } \mirMusic
    \new Staff \with { instrumentName = "SHION" } \shiMusic
  >>
  \layout { }
  \midi { }
}
