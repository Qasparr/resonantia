\version "2.7.40"
\header {
	composer = "REBIS SINVSYSV (persona layer, resonance.studio.persona)"
	crossRefNumber = "1"
	footnotes = ""
	tagline = "Lily was here 2.24.3 -- automatically converted from ABC"
	title = "Sworn Phrase -- SINVSYSV Persona Proofs"
}
voiceB =  {
\set Score.measureBarType = ""

%  L1 aki no uta -- midis 69 72 71 74 72, quarters of 0.5 s at Q=120
   a'4    c'''4    b'4    d'''4    c'''4    \bar "|"   
%  L2 umi no koe -- midis 67 69 71 72 71
   g'4    a'4    b'4    c'''4    b'4    \bar "|"   
%  L3 ei -- one note, midi 69, held 1.4 s = 2.8 quarters (14/5)
   a'4..    r8..   \bar "|"   
}
voicedefault =  {
\set Score.measureBarType = ""

\time 4/4 \tempo  4=120
 \key c \major 
}

\score{
    <<

	\context Staff="1"
	{
	    \voicedefault
	    \voiceB 
	}

    >>
	\layout {
	}
	\midi {}
}
