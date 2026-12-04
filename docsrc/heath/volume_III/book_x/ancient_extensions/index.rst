:canonical_id: X.ancient_extensions
:volume: III
:book: X
:type: section
:title: Ancient Extensions of the Theory of Book X
:folios: 0259, 0260, 0261, 0262, 0263
:folio: 0259
:page: 255
:pages: 255, 256, 257, 258, 259
:dependencies: X.72, X.108
:excerpt: Heath's note on ancient extensions of Euclid's theory of irrationals by Apollonius (unordered irrationals) and Arabic commentators preserved through Woepcke's edition of Pappus.

.. _X.ancient_extensions:

.. folio:: 0259
   :page: 255

ANCIENT EXTENSIONS OF THE THEORY OF BOOK X.
===========================================

From the hints given by the author of the commentary found in Arabic by :person:`Woepcke <woepcke>` (cf. pp. 3—4 above) it would seem probable that :person:`Apollonius <apollonius>`' extensions of the theory of irrationals took two directions : (1) generalising the *medial* straight line of Euclid, and (2) forming compound irrationals by the addition and subtraction of more than two terms of the sort composing the binomials, apotomes, etc. The commentator writes (:person:`Woepcke <woepcke>`'s article, pp. 694 sqq.) :

“It is also necessary that we should know that, not only when we join together two straight lines rational and commensurable in square do we obtain the binomial straight line, but three or four lines produce in an analogous manner the same thing. In the first case, we obtain the trinomial straight line, since the whole line is irrational; and in the second case we obtain the quadrinomial, and so on :term:`*ad infinitum* <ad-infinitum>`. The proof of the (irrationality of the) line composed of three lines rational and commensurable in square is exactly the same as the proof relating to the combination of two lines.

“But we must start afresh and remark that not only can we take one sole medial line between two lines commensurable in square, but we can take three or four of them and so on :term:`*ad infinitum* <ad-infinitum>`, since we can take, between any two given straight lines, as many lines as we wish in continued proportion.

“Likewise, in the lines formed by addition not only can we construct the binomial straight line, but we can also construct the trinomial, as well as the first and second trimedial; and, further, the line composed of three straight lines incommensurable in square and such that the one of them gives with each of the two others a sum of squares (which is) rational, while the rectangle contained by the two lines is medial, so that there results a *major* (irrational) composed of three lines.

“And, in an analogous manner, we obtain the straight line which is the ‘side’ of a rational plus a medial area, composed of three straight lines, and, likewise, that which is the ‘side’ of (the sum of) two medials.”

The generalisation of the medial is apparently after the following manner. Let :math:`x`, :math:`y` be two straight lines rational and commensurable in square only and suppose :math:`m` means are interposed, so that

.. math::

   x : x_1 = x_1 : x_2 = x_2 : x_3 = \dots = x_{m-1} : x_m = x_m : y.

We easily derive herefrom

.. math::

   \frac{x}{x_r} = \left(\frac{x}{x_1}\right)^r,

.. math::

   \frac{x}{y} = \left(\frac{x}{x_1}\right)^{m+1},

.. _folio-iii-0260:

.. folio:: 0260
   :page: 256

and hence

.. math::

   x_1^r = x_r \cdot x^{r-1},

.. math::

   x_1^{m+1} = y \cdot x^m,

so that

.. math::

   (x_r \cdot x^{r-1})^{m+1} = (y \cdot x^m)^r,

and therefore

.. math::

   x_r^{m+1} = x^{m-r+1} \cdot y^r,

or

.. math::

   x_r = (x^{m-r+1} \cdot y^r)^{\frac{1}{m+1}},

which is the generalised medial.

We now pass to the trinomial etc., with the commentator's further remarks about them.

(1) *The trinomial.* “Suppose three rational straight lines commensurable in square only. The line composed of two of these lines, that is, the binomial straight line, is irrational, and, in consequence, the area contained by this line and the remaining line is irrational, and, likewise, the double of the area contained by these two lines will be irrational. Thus the square on the whole line composed of three lines is irrational and consequently the line is irrational, and it is called a trinomial straight line.”

It is easy to see that this “proof” is not conclusive as stated. Nor does :person:`Woepcke <woepcke>` seem to show how the proposition can be proved on Euclidean lines. But I think it would be somewhat as follows.

Suppose :math:`x`, :math:`y`, :math:`z` to be rational and :math:`\sim`. Then :math:`x^2`, :math:`y^2`, :math:`z^2` are rational, and :math:`2yz`, :math:`2zx`, :math:`2xy` are all medial. First, :math:`(2yz + 2zx + 2xy)` cannot be rational. For suppose this sum equal to a rational area, say :math:`\sigma^2`. Since

.. math::

   2yz + 2zx + 2xy = \sigma^2,

.. math::

   2zx + 2xy = \sigma^2 - 2yz,

or the sum of two medial areas incommensurable with one another is equal to the difference between a rational area and a medial area. But the “side” of the sum of the two medial areas must :just:`[X. 72] <X.72>` be one of two irrationals with a positive sign; and the “side” of the difference between a rational area and a medial area must :just:`[X. 108] <X.108>` be one of two irrationals with a negative sign. And the first “side” cannot be the same as the second :just:`[X. 111 and explanation following]`. Therefore

.. math::

   2zx + 2xy \ne \sigma^2 - 2yz,

and

.. math::

   2yz + 2zx + 2xy \text{ is consequently \emph{irrational}.}

Therefore

.. math::

   (x^2 + y^2 + z^2) \mathbin{\cup} (2yz + 2zx + 2xy),

whence

.. math::

   (x + y + z)^2 \mathbin{\cup} (x^2 + y^2 + z^2),

so that :math:`(x + y + z)^2`, and therefore also :math:`(x + y + z)`, is irrational.

The commentator goes on :

“And, if we have four lines commensurable in square, as we have said, the procedure will be exactly the same; and we shall treat the succeeding lines in an analogous manner.”

Without speculating further as to how the extension was made to the :term:`*quadrinomial* <quadrinomial>` etc., we may suppose with :person:`Woepcke <woepcke>` that :person:`Apollonius <apollonius>` probably investigated the multinomial

.. math::

   \rho + \sqrt{k}\cdot\rho + \sqrt{\lambda}\cdot\rho + \sqrt{\mu}\cdot\rho + \dots

.. _folio-iii-0261:

.. folio:: 0261
   :page: 257

(2) *The first trimedial straight line.*

The commentator here says : “Suppose we have three medial lines commensurable in square [only], one of which contains with each of the two others a rational rectangle; then the straight line composed of the two lines is irrational and is called the first bimedial; the remaining line is medial, and the area contained by these two lines is irrational. Consequently the square on the whole line is irrational.”

To begin with, the conditions here given are incompatible. If :math:`x`, :math:`y`, :math:`z` be medial straight lines such that :math:`xy`, :math:`xz` are both rational,

.. math::

   y : z = xy : xz = m : n,

and :math:`y`, :math:`z` are commensurable in length and not in square only.

Hence it seems that we must, with :person:`Woepcke <woepcke>`, understand “*three medial straight lines such that one is commensurable with each of the other two in square only and makes with it a rational rectangle.*”

If :math:`x`, :math:`y`, :math:`z` be the three medial straight lines,

.. math::

   (x^2 + y^2 + z^2) \mathbin{\cap} x^2,

so that :math:`(x^2 + y^2 + z^2)` is medial. Also we have :math:`2xy`, :math:`2xz` both rational and :math:`2yz` medial. Now :math:`(x^2 + y^2 + z^2) + 2yz + 2xy + 2xz` cannot be rational, for, if it were, the sum of two medial areas, :math:`(x^2 + y^2 + z^2)`, :math:`2yz`, would be rational : which is impossible. :just:`[Cf. X. 72]` Hence

.. math::

   (x + y + z) \text{ is irrational.}

(3) *The second trimedial straight line.*

Suppose :math:`x`, :math:`y`, :math:`z` to be medial straight lines commensurable in square only and containing with each other medial rectangles. Then

.. math::

   (x^2 + y^2 + z^2) \mathbin{\cap} x^2\text{, and is medial.}

Also

.. math::

   2yz\text{, } 2zx\text{, } 2xy \text{ are all medial areas.}

To prove the irrationality in this case I presume that the metnod would be like that of X. 38 about the :term:`*second bimedial* <second-bimedial>`. Suppose :math:`\sigma` to be a rational straight line and let

.. math::

   \left. \begin{aligned}
   (x^2 + y^2 + z^2) &= \sigma t \\
   2yz &= \sigma u \\
   2zx &= \sigma v \\
   2xy &= \sigma w
   \end{aligned} \right\}

Here, since, e.g.,

.. math::

   xz : xy = v : w,

or

.. math::

   z : y = v : w,

and similarly

.. math::

   x : z = w : u,

:math:`u`, :math:`v`, :math:`w` are commensurable in square only.

Also, since

.. math::

   \begin{aligned}
   (x^2 + y^2 + z^2) &\mathbin{\cap} x^2 \\
   &\mathbin{\cup} xy,
   \end{aligned}

:math:`t` is incommensurable with :math:`w`.

.. _folio-iii-0262:

.. folio:: 0262
   :page: 258

Similarly :math:`t` is incommensurable with :math:`u`, :math:`v`. But :math:`t`, :math:`u`, :math:`v`, :math:`w` are all rational and :math:`\sim \sigma`. Therefore :math:`(t + u + v + w)` is a quadrinomial and therefore irrational. Therefore :math:`\sigma(t + u + v + w)`, or :math:`(x + y + z)^2`, is irrational, whence :math:`(x + y + z)` is irrational.

(4) *The major made up of three straight lines.*

The commentator describes this as “the line composed of three straight lines incommensurable in square and such that one of them gives with each of the other two a sum of squares (which is) rational, while the rectangle contained by the two lines is medial.” If :math:`x`, :math:`y`, :math:`z` are the three straight lines, this would indicate

.. math::

   \begin{aligned}
   (x^2 + y^2) &\text{ rational,} \\
   (x^2 + z^2) &\text{ rational,} \\
   2yz &\text{ medial.}
   \end{aligned}

:person:`Woepcke <woepcke>` points out (pp. 696—8, note) the difficulties connected with this supposition or the supposition of

.. math::

   \begin{aligned}
   (x^2 + y^2) &\text{ rational,} \\
   (x^2 + z^2) &\text{ rational,} \\
   2xy \text{ (or } 2xz) &\text{ medial,}
   \end{aligned}

and concludes that what is meant is the supposition

.. math::

   \left. \begin{aligned}
   (x^2 + y^2) &\text{ rational} \\
   xy &\text{ medial} \\
   xz &\text{ medial}
   \end{aligned} \right\}

(though the text is against this). The assumption of :math:`(x^2 + y^2)` and :math:`(x^2 + z^2)` being concurrently rational is certainly further removed from Euclid, for X. 33 only enables us to find *one pair* of lines having the property, as :math:`x`, :math:`y`. But we will not pursue these speculations further.

As regards further irrationals formed by *subtraction* the commentator writes as follows. “Again, it is not necessary that, in the irrational straight lines formed by means of subtraction, we should confine ourselves to making one subtraction only, so as to obtain the apotome, or the first apotome of the medial, or the second apotome of the medial, or the minor, or the straight line which produces with a rational area a medial whole, or that which produces with a medial area a medial whole; but we shall be able here to make two or three or four subtractions.

“When we do that, we show in manner analogous to the foregoing that the lines which remain are irrational and that each of them is one of the lines formed by subtraction. That is to say that, if from a rational line we cut off another rational line commensurable with the whole line in square, we obtain, for remainder, an apotome; and, if we subtract from this line (which is) cut off and rational—that which Euclid calls the *annex* (:math:`\pi\rho\omicron\sigma\alpha\rho\mu\acute{o}\zeta\omicron\upsilon\sigma\alpha`)— another rational line which is commensurable with it in square, we obtain, as the remainder, an apotome; likewise, if we cut off from the rational line cut
off from this line (i.e. the annex of the apotome last arrived at) another line which is commensurable with it in square, the remainder is an apotome. The same thing occurs in the subtraction of the other lines.”

.. _folio-iii-0263:

.. folio:: 0263
   :page: 259

As :person:`Woepcke <woepcke>` remarks, the idea is the formation of the successive apotomes :math:`\sqrt{a} - \sqrt{b}`, :math:`\sqrt{b} - \sqrt{c}`, :math:`\sqrt{c} - \sqrt{d}`, etc. We should naturally have expected to see the writer form and discuss the following expressions

.. math::

   (\sqrt{a} - \sqrt{b}) - \sqrt{c},

.. math::

   \{(\sqrt{a} - \sqrt{b}) - \sqrt{c}\} - \sqrt{d}\text{, etc.}
