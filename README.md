# Urbach energy: digitization, fitting and simulation (Witt et al., JPCC 2024, 128, 6336)

Quick start (uses the digitized values already in data.py):
    pip install numpy scipy matplotlib pillow
    python fits.py      # Eq. 10 fits + linear slopes -> out/fits.json
    python figs.py      # reconstructed Figs 1-5 and degeneracy plot -> out/fig*.png
    python sim.py       # synthetic absorption and PL round-trip tests -> out/figG, figH

Re-digitizing from the PDF (optional, needs poppler-utils, scipy, pillow):
    cd digitize
    python crop_figures.py ../paper.pdf
    python digitize1.py ; python digitize1b.py   # Fig. 1 (abs: rule, apparent, calculated alpha)
    python run2.py ; python run4.py              # Fig. 2d PL series, Fig. 4 single crystal
The pixel calibrations are hard-coded for the crops made by crop_figures.py at 300 dpi.
data.py holds the numbers I read off; marker precision is about +/-0.1 meV, and no error bars were digitized.
Note: Fig. 5c slopes are labelled meV/K in the paper but are micro-eV/K.
