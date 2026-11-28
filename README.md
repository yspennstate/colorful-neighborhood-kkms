# Colorful neighborhood KKMS theorems on products of simplices

Yitzchak Shmalo, Einstein Institute of Mathematics, The Hebrew University of Jerusalem.

Let P be a product of d simplices, with the maximum norm on barycentric coordinates. The paper shows that every
Knaster-Kuratowski-Mazurkiewicz-Shapley (KKMS) cover of P has, for each integer k >= 1, a closed ball of radius 1/(2k)
meeting at least ceil((1+1/k)^d) of its sets with distinct face indices. This gives the constant c = 1 in the bound
(1+c eps)^d that McGinnis and Zerbib record for products of simplices, and 1 is best possible already on the cube. For
colorings of the cube with no color on two opposite facets, the number of colors that every ball of radius eps must meet
is determined up to a factor polynomial in d, for open and for closed balls; it is constant on the intervals between
consecutive points 1/(2n), which answers a question of Vander Woude, Dixon, Pavan, Radcliffe and Vinodchandran. For the
colorful version asked for by McGinnis and Zerbib, any ceil((2k/(2k-1))^d) KKMS covers of P have a closed ball of radius
1/(2k) meeting one set from each cover, with distinct face indices, and the rate 2k/(2k-1) is best possible on the cube.
That proof deletes vertex labels at random and uses Rado's theorem on independent transversals.

- `paper/main.tex`, `paper/main.pdf`: the paper (amsart, compiled with pdflatex).
- `code/check_tables.py`: checks the legal tables in `code/tables/` behind Table 2 of the paper (every grid point
  carries one legal label) and prints the largest number of labels on a cell next to the counting lower bound. For
  k = 2 these are 3, 4, 6, 8 for d = 2, 3, 4, 5, equal to the lower bound, and 13 for d = 6 against the lower bound 12,
  so A(6,2) is 12 or 13. It also runs through all 64 legal tables for d = 2, k = 2, and computes the numbers in the
  example with d = 8 and d = 9 in Section 5. Run `python code/check_tables.py`; it uses the standard library only.
- `SHA256SUMS`: checksums of the files above.
