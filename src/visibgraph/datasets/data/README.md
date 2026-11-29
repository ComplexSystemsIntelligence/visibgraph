# Bundled data sets of visibgraph

| File | Content | Source and licence |
|---|---|---|
| `nile.csv` | Annual flow of the river Nile at Aswan, 1871–1970, in 10^8 m^3 (100 values), with an apparent change point near 1898 | Cobb, G. W. (1978), *Biometrika* 65, 243–251; Durbin, J. and Koopman, S. J. (2001), *Time Series Analysis by State Space Methods*, Oxford University Press. Taken from the R `datasets` package (`Nile`) via the Rdatasets collection (github.com/vincentarelbundock/Rdatasets). |
| `lynx.csv` | Annual numbers of lynx trappings in Canada, 1821–1934 (114 values) | Brockwell, P. J. and Davis, R. A. (1991), *Time Series: Theory and Methods*, Springer, Series G; Campbell, M. J. and Walker, A. M. (1977), *J. R. Stat. Soc. A* 140, 411–431. R `datasets` package (`lynx`). |
| `sunspots.csv` | Yearly sunspot numbers, 1700–1988 (289 values) | Tong, H. (1996), *Non-Linear Time Series*, Clarendon Press, p. 471. R `datasets` package (`sunspot.year`). Updated series: WDC-SILSO, Royal Observatory of Belgium. |
| `tep_d00.csv.gz` | Tennessee Eastman process, normal operation, training set (500 samples × 52 variables, XMEAS1–41, XMV1–11, sampling interval 3 min) | Downs, J. J. and Vogel, E. F. (1993), *Comput. Chem. Eng.* 17, 245–255; data of Chiang, L. H., Russell, E. L. and Braatz, R. D. (2001), *Fault Detection and Diagnosis in Industrial Systems*, Springer. Copyright (c) 1998–2002 The Board of Trustees of the University of Illinois; redistributed under its permissive licence (see below). The original `d00.dat` is stored transposed; here it is one row per sample. |
| `tep_dXX_te.csv.gz` | Test sets (960 samples × 52 variables): normal operation (`d00_te`) and faults 1, 4, 5, 6 and 11; the fault is introduced after sample 160 (8 h) | same as above |

Licence notice of the Tennessee Eastman data (University of Illinois):

> Copyright (c) 1998-2002 The Board of Trustees of the University of Illinois. All rights reserved.
> Developed by: Large Scale Systems Research Laboratory, Professor Richard Braatz, Director,
> Department of Chemical Engineering, University of Illinois.
> Permission hereby granted, free of charge, to any person obtaining a copy of this software and
> associated documentation files (the "Software"), to deal with the Software without restriction,
> including without limitation the rights to use, copy, modify, merge, publish, distribute,
> sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is
> furnished to do so, subject to the following conditions: 1. Redistributions of source code must
> retain the above copyright notice, this list of conditions and the following disclaimers.
> 2. Redistributions in binary form must reproduce the above copyright notice, this list of
> conditions and the following disclaimers in the documentation and/or other materials provided
> with the distribution. 3. Neither the names of Large Scale Research Systems Laboratory,
> University of Illinois, nor the names of its contributors may be used to endorse or promote
> products derived from this Software without specific prior written permission.
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT
> NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
> NONINFRINGEMENT. IN NO EVENT SHALL THE CONTRIBUTORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
> DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
> OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

The six-sigma benchmark of Ferenczi, Kummer and Abonyi (2026) is not stored: it is regenerated
bit for bit by `visibgraph.datasets.load_six_sigma_benchmark()` from the published generator
(github.com/DataCentricSE/Six-sigma-approach-based-visibility-graph).
